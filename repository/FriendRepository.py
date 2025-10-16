
from domain.Friend import Friend
from repository.Conexion import Conexion


class FriendRepository:
    def __init__(self):
        self.conexion = Conexion()

    def save(self, friend):
        """Guardar un nuevo amigo en la base de datos con validaciones"""
        # Validaciones
        if not self.conexion.validate_name(friend.name):
            print("Error: El nombre debe tener entre 2 y 100 caracteres y solo contener letras.")
            return False
        
        if not self.conexion.validate_email(friend.mail):
            print("Error: El formato del email no es válido.")
            return False
        
        if not self.conexion.validate_phone(friend.phone):
            print("Error: El formato del teléfono no es válido.")
            return False
        
        if not self.conexion.validate_text_length(friend._adress, 5, 200):
            print("Error: La dirección debe tener entre 5 y 200 caracteres.")
            return False
        
        if not self.conexion.validate_text_length(friend._rol, 2, 50):
            print("Error: El rol debe tener entre 2 y 50 caracteres.")
            return False
        
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            # Sanitizar datos antes de insertar
            name = self.conexion.sanitize_input(friend.name)
            email = self.conexion.sanitize_input(friend.mail)
            phone = self.conexion.sanitize_input(friend.phone)
            address = self.conexion.sanitize_input(friend._adress)
            rol = self.conexion.sanitize_input(friend._rol)
            
            # Verificar que no exista un amigo con el mismo email
            cursor.execute("SELECT COUNT(*) FROM friend WHERE email = %s", (email,))
            if cursor.fetchone()[0] > 0:
                print("Error: Ya existe un amigo con este email.")
                return False
            
            cursor.execute(
                "INSERT INTO friend (name, phone, email, address, rol) VALUES (%s, %s, %s, %s, %s)",
                (name, phone, email, address, rol)
            )
            conn.commit()
            print(f"Amigo '{name}' guardado exitosamente")
            return True
        except Exception as e:
            print(f"Error al guardar amigo: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def find_all(self):
        """Obtener todos los amigos"""
        conn = self.conexion.get_conexion()
        if not conn:
            return []
        
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id, name, phone, email, address, rol FROM friend")
            rows = cursor.fetchall()
            friends = []
            for row in rows:
                friend = Friend(row[0], row[1], row[2], row[3], row[4], row[5])
                friends.append(friend)
            return friends
        except Exception as e:
            print(f"Error al obtener amigos: {e}")
            return []
        finally:
            cursor.close()
            conn.close()

    def find_by_id(self, friend_id):
        """Buscar amigo por ID"""
        conn = self.conexion.get_conexion()
        if not conn:
            return None
        
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT id, name, phone, email, address, rol FROM friend WHERE id = %s", (friend_id,))
            row = cursor.fetchone()
            if row:
                return Friend(row[0], row[1], row[2], row[3], row[4], row[5])
            return None
        except Exception as e:
            print(f"Error al buscar amigo: {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    def update(self, friend):
        """Actualizar información de un amigo con validaciones"""
        # Validaciones
        if not self.conexion.validate_name(friend.name):
            print("Error: El nombre debe tener entre 2 y 100 caracteres y solo contener letras.")
            return False
        
        if not self.conexion.validate_email(friend.mail):
            print("Error: El formato del email no es válido.")
            return False
        
        if not self.conexion.validate_phone(friend.phone):
            print("Error: El formato del teléfono no es válido.")
            return False
        
        if not self.conexion.validate_text_length(friend._adress, 5, 200):
            print("Error: La dirección debe tener entre 5 y 200 caracteres.")
            return False
        
        if not self.conexion.validate_text_length(friend._rol, 2, 50):
            print("Error: El rol debe tener entre 2 y 50 caracteres.")
            return False
        
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            # Verificar que no exista otro amigo con el mismo email
            cursor.execute("SELECT COUNT(*) FROM friend WHERE email = %s AND id != %s", (friend.mail, friend.id))
            if cursor.fetchone()[0] > 0:
                print("Error: Ya existe otro amigo con este email.")
                return False
            
            # Sanitizar datos antes de actualizar
            name = self.conexion.sanitize_input(friend.name)
            email = self.conexion.sanitize_input(friend.mail)
            phone = self.conexion.sanitize_input(friend.phone)
            address = self.conexion.sanitize_input(friend._adress)
            rol = self.conexion.sanitize_input(friend._rol)
            
            cursor.execute(
                "UPDATE friend SET name=%s, phone=%s, email=%s, address=%s, rol=%s WHERE id=%s",
                (name, phone, email, address, rol, friend.id)
            )
            conn.commit()
            print(f"Amigo actualizado exitosamente")
            return True
        except Exception as e:
            print(f"Error al actualizar amigo: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def delete(self, friend_id):
        """Eliminar un amigo"""
        conn = self.conexion.get_conexion()
        if not conn:
            return False
        
        cursor = conn.cursor()
        try:
            # Primero verificar si hay préstamos activos
            cursor.execute("SELECT COUNT(*) FROM loan WHERE friend_id = %s AND is_returned = 0", (friend_id,))
            active_loans = cursor.fetchone()[0]
            
            if active_loans > 0:
                print(f"No se puede eliminar el amigo porque tiene {active_loans} préstamo(s) activo(s)")
                return False

            # Verificar si hay préstamos históricos
            cursor.execute("SELECT COUNT(*) FROM loan WHERE friend_id = %s", (friend_id,))
            total_loans = cursor.fetchone()[0]

            if total_loans > 0:
                confirmation = input(f"Este amigo tiene {total_loans} préstamo(s) en su historial. ¿Está seguro de eliminarlo? (SI/NO): ").strip().upper()
                if confirmation != "SI":
                    print("Operación cancelada")
                    return False
                # Si se confirma, eliminar primero los préstamos y luego el amigo
                cursor.execute("DELETE FROM loan WHERE friend_id = %s", (friend_id,))

            # Finalmente eliminar el amigo
            cursor.execute("DELETE FROM friend WHERE id = %s", (friend_id,))
            conn.commit()
            print(f"Amigo eliminado exitosamente")
            return True
        except Exception as e:
            conn.rollback()
            print(f"Error al eliminar amigo: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    # Métodos heredados del código original (mantenidos para compatibilidad)
    def createFriendDict(self, id_friend, friend):
        # Este método ahora guarda en BD en lugar de diccionario
        return self.save(friend)

    def printFriend(self):
        friends = self.find_all()
        for friend in friends:
            print(friend)

    def updateFriendDict(self, id_friend, friend):
        return self.update(friend)

    def removeFriendDict(self, id_friend):
        return self.delete(id_friend)
