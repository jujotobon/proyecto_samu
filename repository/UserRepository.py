from domain.User import User
from repository.Conexion import Conexion

class UserRepository:
    def __init__(self):
        self.conexion = Conexion()

    def save(self, user):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO user (name, email, rol_id) VALUES (?, ?, ?)", 
                      (user.name, user.email, user.rol_id))
        conn.commit()
        cursor.close()
        conn.close()

    def find_all(self):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM user")
        rows = cursor.fetchall()
        users = []
        for row in rows:
            user = User()
            user.id = row[0]
            user.name = row[1]
            user.email = row[2]
            user.rol_id = row[3]
            users.append(user)
        cursor.close()
        conn.close()
        return users

    def find_by_id(self, id):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM user WHERE id = ?", (id,))
        row = cursor.fetchone()
        user = None
        if row:
            user = User()
            user.id = row[0]
            user.name = row[1]
            user.email = row[2]
            user.rol_id = row[3]
        cursor.close()
        conn.close()
        return user