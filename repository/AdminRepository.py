from domain.admin import Admin
from repository.Conexion import Conexion

class AdminRepository:
    def __init__(self):
        self.conexion = Conexion()

    def save(self, admin):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO admin (name, email) VALUES (?, ?)", 
                      (admin.name, admin.email))
        conn.commit()
        cursor.close()
        conn.close()

    def find_all(self):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM admin")
        rows = cursor.fetchall()
        admins = []
        for row in rows:
            admin = Admin()
            admin.id = row[0]
            admin.name = row[1]
            admin.email = row[2]
            admins.append(admin)
        cursor.close()
        conn.close()
        return admins

    def find_by_id(self, id):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM admin WHERE id = ?", (id,))
        row = cursor.fetchone()
        admin = None
        if row:
            admin = Admin()
            admin.id = row[0]
            admin.name = row[1]
            admin.email = row[2]
        cursor.close()
        conn.close()
        return admin