from domain.loan import Loan
from repository.Conexion import Conexion
from datetime import datetime


class LoanRepository:
    def __init__(self):
        self.conexion = Conexion()

    def save(self, loan):
        """Guardar un nuevo préstamo en la base de datos con validaciones"""
        # Validaciones
        if not self.conexion.validate_positive_integer(loan.object_id):
            print("Error: El ID del objeto debe ser un número positivo.")
            return False
        
        if not self.conexion.validate_positive_integer(loan.user_id):
            print("Error: El ID del amigo debe ser un número positivo.")
            return False
        
        if not loan.loan_date:
            print("Error: La fecha de préstamo es requerida.")
            return False
        
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            # Verificar que el objeto existe
            cursor.execute("SELECT COUNT(*) FROM object WHERE id = %s", (loan.object_id,))
            if cursor.fetchone()[0] == 0:
                print("Error: El objeto especificado no existe.")
                return False
            
            # Verificar que el amigo existe
            cursor.execute("SELECT COUNT(*) FROM friend WHERE id = %s", (loan.user_id,))
            if cursor.fetchone()[0] == 0:
                print("Error: El amigo especificado no existe.")
                return False
            
            # Verificar que el objeto no esté actualmente prestado
            cursor.execute("SELECT COUNT(*) FROM loan WHERE object_id = %s AND is_returned = 0", (loan.object_id,))
            if cursor.fetchone()[0] > 0:
                print("Error: Este objeto ya está prestado y no ha sido devuelto.")
                return False
            
            cursor.execute(
                "INSERT INTO loan (object_id, friend_id, loan_date, return_date, is_returned) VALUES (%s, %s, %s, %s, %s)",
                (loan.object_id, loan.user_id, loan.loan_date, loan.return_date, 0)
            )
            conn.commit()
            print(f"Préstamo creado exitosamente")
            return True
        except Exception as e:
            print(f"Error al crear préstamo: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def find_all(self):
        """Obtener todos los préstamos"""
        conn = self.conexion.get_conexion()
        if not conn:
            return []
        
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT l.id, l.object_id, l.friend_id, l.loan_date, l.return_date, l.is_returned,
                       o.name as object_name, f.name as friend_name
                FROM loan l
                LEFT JOIN object o ON l.object_id = o.id
                LEFT JOIN friend f ON l.friend_id = f.id
                ORDER BY l.loan_date DESC
            """)
            rows = cursor.fetchall()
            loans = []
            for row in rows:
                loan = Loan()
                loan.id = row[0]
                loan.object_id = row[1]
                loan.user_id = row[2]  # friend_id se mapea a user_id
                loan.loan_date = str(row[3]) if row[3] else None
                loan.return_date = str(row[4]) if row[4] else None
                loan.is_returned = row[5]
                loan.object_name = row[6] if row[6] else "Objeto desconocido"
                loan.friend_name = row[7] if row[7] else "Amigo desconocido"
                loans.append(loan)
            return loans
        except Exception as e:
            print(f"Error al obtener préstamos: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def find_by_id(self, loan_id):
        """Buscar préstamo por ID"""
        conn = self.conexion.get_conexion()
        if not conn:
            return None
        
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT l.id, l.object_id, l.friend_id, l.loan_date, l.return_date, l.is_returned,
                       o.name as object_name, f.name as friend_name
                FROM loan l
                LEFT JOIN object o ON l.object_id = o.id
                LEFT JOIN friend f ON l.friend_id = f.id
                WHERE l.id = %s
            """, (loan_id,))
            row = cursor.fetchone()
            if row:
                loan = Loan()
                loan.id = row[0]
                loan.object_id = row[1]
                loan.user_id = row[2]
                loan.loan_date = str(row[3]) if row[3] else None
                loan.return_date = str(row[4]) if row[4] else None
                loan.is_returned = row[5]
                loan.object_name = row[6] if row[6] else "Objeto desconocido"
                loan.friend_name = row[7] if row[7] else "Amigo desconocido"
                return loan
            return None
        except Exception as e:
            print(f"Error al buscar préstamo: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    def find_active_loans(self):
        """Obtener préstamos activos (no devueltos)"""
        conn = self.conexion.get_conexion()
        if not conn:
            return []
        
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT l.id, l.object_id, l.friend_id, l.loan_date, l.return_date, l.is_returned,
                       o.name as object_name, f.name as friend_name
                FROM loan l
                LEFT JOIN object o ON l.object_id = o.id
                LEFT JOIN friend f ON l.friend_id = f.id
                WHERE l.is_returned = 0
                ORDER BY l.loan_date DESC
            """)
            rows = cursor.fetchall()
            loans = []
            for row in rows:
                loan = Loan()
                loan.id = row[0]
                loan.object_id = row[1]
                loan.user_id = row[2]
                loan.loan_date = str(row[3]) if row[3] else None
                loan.return_date = str(row[4]) if row[4] else None
                loan.is_returned = row[5]
                loan.object_name = row[6] if row[6] else "Objeto desconocido"
                loan.friend_name = row[7] if row[7] else "Amigo desconocido"
                loans.append(loan)
            return loans
        except Exception as e:
            print(f"Error al obtener préstamos activos: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def mark_as_returned(self, loan_id):
        """Marcar un préstamo como devuelto con validaciones"""
        if not self.conexion.validate_positive_integer(loan_id):
            print("Error: El ID del préstamo debe ser un número positivo.")
            return False
        
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            # Verificar que el préstamo existe y no está ya devuelto
            cursor.execute("SELECT is_returned FROM loan WHERE id = %s", (loan_id,))
            result = cursor.fetchone()
            
            if not result:
                print("Error: El préstamo especificado no existe.")
                return False
            
            if result[0] == 1:
                print("Error: Este préstamo ya fue devuelto anteriormente.")
                return False
            
            return_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute(
                "UPDATE loan SET is_returned = 1, return_date = %s WHERE id = %s",
                (return_date, loan_id)
            )
            conn.commit()
            print(f"Préstamo marcado como devuelto")
            return True
        except Exception as e:
            print(f"Error al marcar préstamo como devuelto: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def delete(self, loan_id):
        """Eliminar un préstamo"""
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM loan WHERE id = %s", (loan_id,))
            conn.commit()
            print(f"Préstamo eliminado exitosamente")
            return True
        except Exception as e:
            print(f"Error al eliminar préstamo: {e}")
            return False
        finally:
            cursor.close()
            conn.close()