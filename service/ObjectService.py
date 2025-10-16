from repository.ObjectRepository import ObjectRepository

class ObjectService:
    def __init__(self):
        self.object_repository = ObjectRepository()

    def save_object(self, obj):
        return self.object_repository.save(obj)

    def get_all_objects(self):
        return self.object_repository.find_all()

    def get_object_by_id(self, id):
        return self.object_repository.find_by_id(id)