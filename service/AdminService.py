from repository.AdminRepository import AdminRepository

class AdminService:
    def __init__(self):
        self.admin_repository = AdminRepository()

    def save_admin(self, admin):
        return self.admin_repository.save(admin)

    def get_all_admins(self):
        return self.admin_repository.find_all()

    def get_admin_by_id(self, id):
        return self.admin_repository.find_by_id(id)