from domain.Rol import Rol
from repository.Conexion import Conexion

class RolRepository:
    def __init__(self):
        self.conexion = Conexion()

    def save(self, rol):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO rol (name, description) VALUES (?, ?)", 
                      (rol.name, rol.description))
        conn.commit()
        cursor.close()
        conn.close()

    def find_all(self):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM rol")
        rows = cursor.fetchall()
        roles = []
        for row in rows:
            rol = Rol()
            rol.id = row[0]
            rol.name = row[1]
            rol.description = row[2]
            roles.append(rol)
        cursor.close()
        conn.close()
        return roles

    def find_by_id(self, id):
        conn = self.conexion.get_conexion()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM rol WHERE id = ?", (id,))
        row = cursor.fetchone()
        rol = None
        if row:
            rol = Rol()
            rol.id = row[0]
            rol.name = row[1]
            rol.description = row[2]
        cursor.close()
        conn.close()
        return rol