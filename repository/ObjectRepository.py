from domain.object import Object
from repository.Conexion import Conexion


class ObjectRepository:
    def __init__(self):
        self.conexion = Conexion()

    def save(self, obj):
        """Guardar un nuevo objeto en la base de datos con validaciones"""
        # Validaciones
        if not self.conexion.validate_name(obj.name):
            print("Error: El nombre del objeto debe tener entre 2 y 100 caracteres y solo contener letras.")
            return False
        
        if not self.conexion.validate_text_length(obj.description, 5, 500):
            print("Error: La descripción debe tener entre 5 y 500 caracteres.")
            return False
        
        category_id = getattr(obj, 'category_id', 5)
        if not self.conexion.validate_positive_integer(category_id):
            print("Error: El ID de categoría debe ser un número positivo.")
            return False
        
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            # Verificar que la categoría existe
            cursor.execute("SELECT COUNT(*) FROM category WHERE id = %s", (category_id,))
            if cursor.fetchone()[0] == 0:
                print("Error: La categoría especificada no existe.")
                return False
            
            # Verificar que no exista un objeto con el mismo nombre
            name = self.conexion.sanitize_input(obj.name)
            cursor.execute("SELECT COUNT(*) FROM object WHERE name = %s", (name,))
            if cursor.fetchone()[0] > 0:
                print("Error: Ya existe un objeto con este nombre.")
                return False
            
            # Sanitizar datos antes de insertar
            description = self.conexion.sanitize_input(obj.description)
            
            cursor.execute(
                "INSERT INTO object (name, description, category_id) VALUES (%s, %s, %s)",
                (name, description, category_id)
            )
            conn.commit()
            print(f"Objeto '{name}' guardado exitosamente")
            return True
        except Exception as e:
            print(f"Error al guardar objeto: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def find_all(self):
        """Obtener todos los objetos"""
        conn = self.conexion.get_conexion()
        if not conn:
            return []
        
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT o.id, o.name, o.description, o.category_id, c.name as category_name
                FROM object o
                LEFT JOIN category c ON o.category_id = c.id
            """)
            rows = cursor.fetchall()
            objects = []
            for row in rows:
                obj = Object()
                obj.id = row[0]
                obj.name = row[1]
                obj.description = row[2]
                obj.category_id = row[3]
                obj.category_name = row[4] if row[4] else "Sin categoría"
                objects.append(obj)
            return objects
        except Exception as e:
            print(f"Error al obtener objetos: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def find_by_id(self, object_id):
        """Buscar objeto por ID"""
        conn = self.conexion.get_conexion()
        if not conn:
            return None
        
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT o.id, o.name, o.description, o.category_id, c.name as category_name
                FROM object o
                LEFT JOIN category c ON o.category_id = c.id
                WHERE o.id = %s
            """, (object_id,))
            row = cursor.fetchone()
            if row:
                obj = Object()
                obj.id = row[0]
                obj.name = row[1]
                obj.description = row[2]
                obj.category_id = row[3]
                obj.category_name = row[4] if row[4] else "Sin categoría"
                return obj
            return None
        except Exception as e:
            print(f"Error al buscar objeto: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    def find_by_category(self, category_id):
        """Buscar objetos por categoría"""
        conn = self.conexion.get_conexion()
        if not conn:
            return []
        
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT o.id, o.name, o.description, o.category_id, c.name as category_name
                FROM object o
                LEFT JOIN category c ON o.category_id = c.id
                WHERE o.category_id = %s
            """, (category_id,))
            rows = cursor.fetchall()
            objects = []
            for row in rows:
                obj = Object()
                obj.id = row[0]
                obj.name = row[1]
                obj.description = row[2]
                obj.category_id = row[3]
                obj.category_name = row[4] if row[4] else "Sin categoría"
                objects.append(obj)
            return objects
        except Exception as e:
            print(f"Error al buscar objetos por categoría: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def update(self, obj):
        """Actualizar información de un objeto con validaciones"""
        # Validaciones
        if not self.conexion.validate_name(obj.name):
            print("Error: El nombre del objeto debe tener entre 2 y 100 caracteres y solo contener letras.")
            return False
        
        if not self.conexion.validate_text_length(obj.description, 5, 500):
            print("Error: La descripción debe tener entre 5 y 500 caracteres.")
            return False
        
        if not self.conexion.validate_positive_integer(obj.category_id):
            print("Error: El ID de categoría debe ser un número positivo.")
            return False
        
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            # Verificar que la categoría existe
            cursor.execute("SELECT COUNT(*) FROM category WHERE id = %s", (obj.category_id,))
            if cursor.fetchone()[0] == 0:
                print("Error: La categoría especificada no existe.")
                return False
            
            # Verificar que no exista otro objeto con el mismo nombre
            name = self.conexion.sanitize_input(obj.name)
            cursor.execute("SELECT COUNT(*) FROM object WHERE name = %s AND id != %s", (name, obj.id))
            if cursor.fetchone()[0] > 0:
                print("Error: Ya existe otro objeto con este nombre.")
                return False
            
            # Sanitizar datos antes de actualizar
            description = self.conexion.sanitize_input(obj.description)
            
            cursor.execute(
                "UPDATE object SET name=%s, description=%s, category_id=%s WHERE id=%s",
                (name, description, obj.category_id, obj.id)
            )
            conn.commit()
            print(f"Objeto actualizado exitosamente")
            return True
        except Exception as e:
            print(f"Error al actualizar objeto: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def delete(self, object_id):
        """Eliminar un objeto"""
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM object WHERE id = %s", (object_id,))
            conn.commit()
            print(f"Objeto eliminado exitosamente")
            return True
        except Exception as e:
            print(f"Error al eliminar objeto: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def get_categories(self):
        """Obtener todas las categorías disponibles"""
        conn = self.conexion.get_conexion()
        if not conn:
            return []
        
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id, name, description FROM category")
            return cursor.fetchall()
        except Exception as e:
            print(f"Error al obtener categorías: {e}")
            return []
        finally:
            cursor.close()
            conn.close()