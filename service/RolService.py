from repository.RolRepository import RolRepository

class RolService:
    def __init__(self):
        self.rol_repository = RolRepository()

    def save_rol(self, rol):
        return self.rol_repository.save(rol)

    def get_all_roles(self):
        return self.rol_repository.find_all()

    def get_rol_by_id(self, id):
        return self.rol_repository.find_by_id(id)