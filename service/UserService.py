from repository.UserRepository import UserRepository

class UserService:
    def __init__(self):
        self.user_repository = UserRepository()

    def save_user(self, user):
        return self.user_repository.save(user)

    def get_all_users(self):
        return self.user_repository.find_all()

    def get_user_by_id(self, id):
        return self.user_repository.find_by_id(id)