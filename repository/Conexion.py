
import mysql.connector
from mysql.connector import Error
import sqlite3
import os
import re


class Conexion:
    """Clase para manejar la conexión a la base de datos"""
    
    def __init__(self):
        # Configuración para usar MySQL con XAMPP
        self.use_sqlite = False  # Cambiar a True para usar SQLite
        
        # Configuración SQLite
        self.db_path = "loan_system.db"
        
        # Configuración MySQL (para XAMPP)
        self.mysql_config = {
            'host': 'localhost',
            'port': 3306,
            'user': 'root',
            'password': '',  # XAMPP por defecto no tiene contraseña
            'database': 'book_app'
        }

    def get_conexion(self):
        """Obtiene una conexión a la base de datos"""
        if self.use_sqlite:
            return self._get_sqlite_connection()
        else:
            return self._get_mysql_connection()

    def _get_sqlite_connection(self):
        """Conexión SQLite"""
        try:
            conn = sqlite3.connect(self.db_path)
            self._create_tables_sqlite(conn)
            return conn
        except sqlite3.Error as e:
            print(f"Error conectando a SQLite: {e}")
            return None

    def _get_mysql_connection(self):
        """Conexión MySQL"""
        try:
            conn = mysql.connector.connect(**self.mysql_config)
            print("Conectado a MySQL exitosamente")
            self._create_tables_mysql(conn)
            return conn
        except Error as e:
            print(f"No se pudo establecer conexión con MySQL: {e}")
            return None

    def _create_tables_mysql(self, conn):
        """Crear tablas en MySQL si no existen"""
        cursor = conn.cursor()
        
        try:
            # Tabla roles
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS rol (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT
                )
            ''')
            
            # Tabla categorías
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS category (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT
                )
            ''')
            
            # Tabla usuarios
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS user (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    email VARCHAR(255),
                    rol_id INT,
                    FOREIGN KEY (rol_id) REFERENCES rol (id)
                )
            ''')
            
            # Tabla amigos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS friend (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    phone VARCHAR(50),
                    email VARCHAR(255),
                    address TEXT,
                    rol VARCHAR(100)
                )
            ''')
            
            # Tabla objetos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS object (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT,
                    category_id INT,
                    FOREIGN KEY (category_id) REFERENCES category (id)
                )
            ''')
            
            # Tabla préstamos
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS loan (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    object_id INT,
                    friend_id INT,
                    loan_date DATETIME,
                    return_date DATETIME,
                    is_returned INT DEFAULT 0,
                    FOREIGN KEY (object_id) REFERENCES object (id),
                    FOREIGN KEY (friend_id) REFERENCES friend (id)
                )
            ''')
            
            # Verificar si existen categorías, si no, insertar datos iniciales
            cursor.execute("SELECT COUNT(*) FROM category")
            result = cursor.fetchone()
            if result[0] == 0:
                initial_categories = [
                    ('Libros', 'Libros y material de lectura'),
                    ('Herramientas', 'Herramientas de trabajo'),
                    ('Electrónicos', 'Dispositivos electrónicos'),
                    ('Juegos', 'Juegos de mesa y videojuegos'),
                    ('Otros', 'Otros objetos')
                ]
                cursor.executemany("INSERT INTO category (name, description) VALUES (%s, %s)", initial_categories)
            
            conn.commit()
            print("✓ Tablas de MySQL creadas/verificadas exitosamente")
            
        except Error as e:
            print(f"Error al crear tablas en MySQL: {e}")
        finally:
            cursor.close()

    def _create_tables_sqlite(self, conn):
        """Crear tablas en SQLite si no existen"""
        cursor = conn.cursor()
        
        # Tabla roles
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS rol (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT
            )
        ''')
        
        # Tabla categorías
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS category (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT
            )
        ''')
        
        # Tabla usuarios
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT,
                rol_id INTEGER,
                FOREIGN KEY (rol_id) REFERENCES rol (id)
            )
        ''')
        
        # Tabla amigos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS friend (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT,
                email TEXT,
                address TEXT,
                rol TEXT
            )
        ''')
        
        # Tabla objetos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS object (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                category_id INTEGER,
                FOREIGN KEY (category_id) REFERENCES category (id)
            )
        ''')
        
        # Tabla préstamos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS loan (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                object_id INTEGER,
                friend_id INTEGER,
                loan_date TEXT,
                return_date TEXT,
                is_returned INTEGER DEFAULT 0,
                FOREIGN KEY (object_id) REFERENCES object (id),
                FOREIGN KEY (friend_id) REFERENCES friend (id)
            )
        ''')
        
        # Insertar datos iniciales si no existen
        cursor.execute("SELECT COUNT(*) FROM category")
        if cursor.fetchone()[0] == 0:
            initial_categories = [
                ('Libros', 'Libros y material de lectura'),
                ('Herramientas', 'Herramientas de trabajo'),
                ('Electrónicos', 'Dispositivos electrónicos'),
                ('Juegos', 'Juegos de mesa y videojuegos'),
                ('Otros', 'Otros objetos')
            ]
            cursor.executemany("INSERT INTO category (name, description) VALUES (?, ?)", initial_categories)
        
        conn.commit()

    def test_connection(self):
        """Prueba la conexión a la base de datos"""
        conn = self.get_conexion()
        if conn:
            print("✓ Conexión a la base de datos exitosa")
            if self.use_sqlite:
                print(f"✓ Usando SQLite: {self.db_path}")
            else:
                print("✓ Usando MySQL")
            conn.close()
            return True
        else:
            print("✗ Error en la conexión a la base de datos")
            return False

    @staticmethod
    def validate_email(email):
        """Validar formato de email"""
        if not email or email.strip() == "":
            return False
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    @staticmethod
    def validate_phone(phone):
        """Validar formato de teléfono"""
        if not phone or phone.strip() == "":
            return False
        # Permitir números, espacios, guiones y paréntesis
        pattern = r'^[\d\s\-\(\)\+]{7,20}$'
        return re.match(pattern, phone.strip()) is not None

    @staticmethod
    def validate_name(name):
        """Validar que el nombre no esté vacío y tenga formato válido"""
        if not name or name.strip() == "":
            return False
        # Solo letras, espacios y algunos caracteres especiales
        pattern = r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\-\.]{2,100}$'
        return re.match(pattern, name.strip()) is not None

    @staticmethod
    def validate_text_length(text, min_length=1, max_length=1000):
        """Validar longitud de texto"""
        if not text:
            return min_length == 0
        return min_length <= len(text.strip()) <= max_length

    @staticmethod
    def sanitize_input(text):
        """Limpiar entrada de texto"""
        if not text:
            return ""
        # Remover caracteres potencialmente peligrosos
        sanitized = re.sub(r'[<>"\';]', '', str(text))
        return sanitized.strip()

    @staticmethod
    def validate_positive_integer(value):
        """Validar que sea un entero positivo"""
        try:
            num = int(value)
            return num > 0
        except (ValueError, TypeError):
            return False




