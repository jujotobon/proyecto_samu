import os
import sys
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from domain.Friend import Friend
from repository.FriendRepository import FriendRepository
from service.FriendService import FriendService
from repository.FriendRepositoryDB import FriendRepositoryDB

from service.ObjectService import ObjectService
from service.LoanService import LoanService
from repository.ObjectRepository import ObjectRepository
from repository.LoanRepository import LoanRepository
from repository.Conexion import Conexion
from service.CSVExportService import CSVExportService


class App:
    def __init__(self):
        """Inicializar la aplicación con manejo de errores"""
        try:
            self.conexion = Conexion()
            print("Probando conexión a la base de datos...")
            if not self.conexion.test_connection():
                print("Error: No se pudo establecer conexión con la base de datos")
                return
            
            self.friendRepository = FriendRepository()
            self.objectRepository = ObjectRepository()
            self.loanRepository = LoanRepository()
            
            self.friendService = FriendService()
            self.objectService = ObjectService()
            self.loanService = LoanService()
            self.csvExportService = CSVExportService()
            
            print("Sistema inicializado correctamente.")
        except Exception as e:
            print(f"Error al inicializar el sistema: {e}")
            print("Nota: Algunas funcionalidades pueden no estar disponibles.")

    def clear_screen(self):
        """Limpia la pantalla para mejor visualización"""
        try:
            os.system('cls' if os.name == 'nt' else 'clear')
        except:
            print("\n" * 50)

    def get_valid_integer(self, prompt, min_val=None, max_val=None):
        """Obtiene un entero válido del usuario con validación"""
        while True:
            try:
                value = int(input(prompt))
                if min_val is not None and value < min_val:
                    print(f"El valor debe ser mayor o igual a {min_val}")
                    continue
                if max_val is not None and value > max_val:
                    print(f"El valor debe ser menor o igual a {max_val}")
                    continue
                return value
            except ValueError:
                print("Por favor, ingrese un número válido.")
            except KeyboardInterrupt:
                print("\n\nOperación cancelada por el usuario.")
                return None

    def get_valid_string(self, prompt, min_length=1):
        """Obtiene una cadena válida del usuario"""
        while True:
            try:
                value = input(prompt).strip()
                if len(value) >= min_length:
                    return value
                print(f"Debe ingresar al menos {min_length} caracter(es).")
            except KeyboardInterrupt:
                print("\n\nOperación cancelada por el usuario.")
                return None

    def get_valid_email(self, prompt):
        """Obtiene un email válido del usuario"""
        while True:
            try:
                email = input(prompt).strip()
                if self.conexion.validate_email(email):
                    return email
                print("Error: Formato de email inválido. Ejemplo: usuario@dominio.com")
            except KeyboardInterrupt:
                print("\n\nOperación cancelada por el usuario.")
                return None

    def get_valid_phone(self, prompt):
        """Obtiene un teléfono válido del usuario"""
        while True:
            try:
                phone = input(prompt).strip()
                if self.conexion.validate_phone(phone):
                    return phone
                print("Error: Formato de teléfono inválido. Debe tener entre 7-20 dígitos.")
            except KeyboardInterrupt:
                print("\n\nOperación cancelada por el usuario.")
                return None

    def get_valid_name(self, prompt):
        """Obtiene un nombre válido del usuario"""
        while True:
            try:
                name = input(prompt).strip()
                if self.conexion.validate_name(name):
                    return name
                print("Error: El nombre debe tener entre 2-100 caracteres y solo letras.")
            except KeyboardInterrupt:
                print("\n\nOperación cancelada por el usuario.")
                return None


    def run_app(self):
        """Método principal que ejecuta la aplicación"""
        print("Presione Enter para continuar...")
        input()
        
        while True:
            self.clear_screen()
            print("=" * 40)
            print("           MENÚ PRINCIPAL")
            print("=" * 40)
            print("1. Gestionar Amigos")
            print("2. Gestionar Mis Objetos")
            print("3. Gestionar Mis Préstamos")
            print("4. Exportar Datos a CSV")
            print("5. Salir")
            print("=" * 40)
            
            option = self.get_valid_integer("Seleccione una opción (1-5): ", 1, 5)
            
            match option:
                case 1:
                    self.menu_friend()
                case 2:
                    self.menu_objects()
                case 3:
                    self.menu_loans()
                case 4:
                    self.menu_export()
                case 5:
                    print("\n¡Gracias por usar el sistema!")
                    print("¡Hasta luego!")
                    break

    def menu_friend(self):
        """Menú para gestionar amigos"""
        while True:
            self.clear_screen()
            print("=" * 40)
            print("        GESTIÓN DE AMIGOS")
            print("=" * 40)
            print("1. Agregar nuevo amigo")
            print("2. Ver todos los amigos")
            print("3. Buscar amigo por ID")
            print("4. Editar amigo")
            print("5. Eliminar amigo")
            print("6. Volver al menú principal")
            print("=" * 40)
            
            option = self.get_valid_integer("Seleccione una opción (1-6): ", 1, 6)
            
            match option:
                case 1:
                    self.add_friend()
                case 2:
                    self.list_friends()
                case 3:
                    self.search_friend()
                case 4:
                    self.edit_friend()
                case 5:
                    self.delete_friend()
                case 6:
                    break

    def add_friend(self):
        """Agregar un nuevo amigo"""
        print("\n--- AGREGAR NUEVO AMIGO ---")
        try:
            name = self.get_valid_name("Nombre del amigo: ")
            if name is None:
                return
                
            phone = self.get_valid_phone("Teléfono: ")
            if phone is None:
                return
                
            email = self.get_valid_email("Email: ")
            if email is None:
                return
                
            print("La dirección debe tener al menos 5 caracteres.")
            address = self.get_valid_string("Dirección: ", 5)
            if address is None:
                return
                
            print("El rol debe tener al menos 2 caracteres (ej: Amigo, Familiar, Compañero).")
            rol = self.get_valid_string("Rol: ", 2)
            if rol is None:
                return
            
            new_friend = Friend(0, name, phone, email, address, rol)
            
            if self.friendService.save_friend(new_friend):
                print(f"\n✓ Amigo '{name}' agregado exitosamente!")
            else:
                print(f"\n✗ No se pudo agregar el amigo. Revise los errores mostrados.")
            
        except Exception as e:
            print(f"Error al agregar amigo: {e}")
        
        input("\nPresione Enter para continuar...")

    def list_friends(self):
        """Listar todos los amigos"""
        print("\n--- LISTA DE AMIGOS ---")
        try:
            friends = self.friendService.get_all_friends()
            if not friends:
                print("No hay amigos registrados.")
            else:
                print(f"\n{'ID':<3} {'Nombre':<20} {'Teléfono':<15} {'Email':<25} {'Dirección':<20} {'Rol':<15}")
                print("-" * 100)
                for friend in friends:
                    print(f"{friend.id:<3} {friend.name:<20} {friend.phone:<15} {friend.mail:<25} {friend._adress:<20} {friend._rol:<15}")
                print(f"\nTotal de amigos: {len(friends)}")
            
        except Exception as e:
            print(f"Error al listar amigos: {e}")
        
        input("\nPresione Enter para continuar...")

    def search_friend(self):
        """Buscar amigo por ID"""
        print("\n--- BUSCAR AMIGO ---")
        try:
            friend_id = self.get_valid_integer("Ingrese el ID del amigo: ", 1)
            if friend_id is None:
                return
            
            friend = self.friendService.get_friend_by_id(friend_id)
            if friend:
                print(f"\n✓ Amigo encontrado:")
                print(f"ID: {friend.id}")
                print(f"Nombre: {friend.name}")
                print(f"Teléfono: {friend.phone}")
                print(f"Email: {friend.mail}")
                print(f"Dirección: {friend._adress}")
                print(f"Rol: {friend._rol}")
            else:
                print(f"✗ No se encontró un amigo con ID {friend_id}")
            
        except Exception as e:
            print(f"Error al buscar amigo: {e}")
        
        input("\nPresione Enter para continuar...")

    def edit_friend(self):
        """Editar información de un amigo"""
        print("\n--- EDITAR AMIGO ---")
        try:
            friend_id = self.get_valid_integer("Ingrese el ID del amigo a editar: ", 1)
            if friend_id is None:
                return
            
            friend = self.friendService.get_friend_by_id(friend_id)
            if not friend:
                print(f"✗ No se encontró un amigo con ID {friend_id}")
                input("\nPresione Enter para continuar...")
                return
            
            print(f"\nEditando amigo: {friend.name}")
            print("(Presione Enter para mantener el valor actual)")
            
            # Editar campos
            new_name = input(f"Nombre [{friend.name}]: ").strip()
            if new_name:
                friend.name = new_name
                
            new_phone = input(f"Teléfono [{friend.phone}]: ").strip()
            if new_phone:
                friend.phone = new_phone
                
            new_email = input(f"Email [{friend.mail}]: ").strip()
            if new_email:
                friend.mail = new_email
                
            new_address = input(f"Dirección [{friend._adress}]: ").strip()
            if new_address:
                friend._adress = new_address
                
            new_rol = input(f"Rol [{friend._rol}]: ").strip()
            if new_rol:
                friend._rol = new_rol
            
            # Actualizar en la base de datos
            if self.friendRepository.update(friend):
                print(f"\n✓ Amigo actualizado exitosamente!")
            else:
                print(f"\n✗ Error al actualizar el amigo")
            
        except Exception as e:
            print(f"Error al editar amigo: {e}")
        
        input("\nPresione Enter para continuar...")

    def delete_friend(self):
        """Eliminar un amigo"""
        print("\n--- ELIMINAR AMIGO ---")
        try:
            friend_id = self.get_valid_integer("Ingrese el ID del amigo a eliminar: ", 1)
            if friend_id is None:
                return
            
            friend = self.friendService.get_friend_by_id(friend_id)
            if not friend:
                print(f"✗ No se encontró un amigo con ID {friend_id}")
                input("\nPresione Enter para continuar...")
                return
            
            print(f"\n¿Está seguro de que desea eliminar a '{friend.name}'?")
            confirm = input("Escriba 'CONFIRMAR' para eliminar: ").strip()
            
            if confirm == "CONFIRMAR":
                if self.friendRepository.delete(friend_id):
                    print(f"\n✓ Amigo '{friend.name}' eliminado exitosamente!")
                else:
                    print(f"\n✗ Error al eliminar el amigo")
            else:
                print("\nOperación cancelada.")
            
        except Exception as e:
            print(f"Error al eliminar amigo: {e}")
        
        input("\nPresione Enter para continuar...")

    def menu_objects(self):
        """Menú para gestionar objetos"""
        while True:
            self.clear_screen()
            print("=" * 40)
            print("       GESTIÓN DE OBJETOS")
            print("=" * 40)
            print("1. Agregar nuevo objeto")
            print("2. Ver todos los objetos")
            print("3. Buscar objeto por ID")
            print("4. Editar objeto")
            print("5. Eliminar objeto")
            print("6. Ver objetos por categoría")
            print("7. Volver al menú principal")
            print("=" * 40)
            
            option = self.get_valid_integer("Seleccione una opción (1-7): ", 1, 7)
            
            match option:
                case 1:
                    self.add_object()
                case 2:
                    self.list_objects()
                case 3:
                    self.search_object()
                case 4:
                    self.edit_object()
                case 5:
                    self.delete_object()
                case 6:
                    self.list_objects_by_category()
                case 7:
                    break

    def add_object(self):
        """Agregar un nuevo objeto"""
        print("\n--- AGREGAR NUEVO OBJETO ---")
        try:
            name = self.get_valid_name("Nombre del objeto: ")
            if name is None:
                return
                
            print("La descripción debe tener entre 5 y 500 caracteres.")
            description = self.get_valid_string("Descripción: ", 5)
            if description is None:
                return
            
            # Mostrar categorías disponibles
            categories = self.objectRepository.get_categories()
            if not categories:
                print("Error: No hay categorías disponibles.")
                input("\nPresione Enter para continuar...")
                return
                
            print("\nCategorías disponibles:")
            for cat in categories:
                print(f"{cat[0]}. {cat[1]} - {cat[2]}")
            
            category_id = self.get_valid_integer("Seleccione el ID de la categoría: ", 1, len(categories))
            if category_id is None:
                return
            
            # Verificar que el category_id existe en la lista
            valid_ids = [cat[0] for cat in categories]
            if category_id not in valid_ids:
                print("Error: ID de categoría inválido.")
                input("\nPresione Enter para continuar...")
                return
            
            # Crear nuevo objeto
            from domain.object import Object
            new_object = Object()
            new_object.name = name
            new_object.description = description
            new_object.category_id = category_id
            
            # Guardar en la base de datos
            if self.objectService.save_object(new_object):
                print(f"\n✓ Objeto '{name}' agregado exitosamente!")
            else:
                print(f"\n✗ No se pudo agregar el objeto. Revise los errores mostrados.")
            
        except Exception as e:
            print(f"Error al agregar objeto: {e}")
        
        input("\nPresione Enter para continuar...")

    def list_objects(self):
        """Listar todos los objetos"""
        print("\n--- LISTA DE OBJETOS ---")
        try:
            objects = self.objectService.get_all_objects()
            if not objects:
                print("No hay objetos registrados.")
            else:
                print(f"\n{'ID':<3} {'Nombre':<25} {'Descripción':<35} {'Categoría':<15}")
                print("-" * 80)
                for obj in objects:
                    desc = obj.description[:32] + "..." if len(obj.description) > 35 else obj.description
                    category = getattr(obj, 'category_name', 'Sin categoría')
                    print(f"{obj.id:<3} {obj.name:<25} {desc:<35} {category:<15}")
                print(f"\nTotal de objetos: {len(objects)}")
            
        except Exception as e:
            print(f"Error al listar objetos: {e}")
        
        input("\nPresione Enter para continuar...")

    def search_object(self):
        """Buscar objeto por ID"""
        print("\n--- BUSCAR OBJETO ---")
        try:
            object_id = self.get_valid_integer("Ingrese el ID del objeto: ", 1)
            if object_id is None:
                return
            
            obj = self.objectService.get_object_by_id(object_id)
            if obj:
                print(f"\n✓ Objeto encontrado:")
                print(f"ID: {obj.id}")
                print(f"Nombre: {obj.name}")
                print(f"Descripción: {obj.description}")
                print(f"Categoría: {getattr(obj, 'category_name', 'Sin categoría')}")
            else:
                print(f"✗ No se encontró un objeto con ID {object_id}")
            
        except Exception as e:
            print(f"Error al buscar objeto: {e}")
        
        input("\nPresione Enter para continuar...")

    def edit_object(self):
        """Editar información de un objeto"""
        print("\n--- EDITAR OBJETO ---")
        try:
            object_id = self.get_valid_integer("Ingrese el ID del objeto a editar: ", 1)
            if object_id is None:
                return
            
            obj = self.objectService.get_object_by_id(object_id)
            if not obj:
                print(f"✗ No se encontró un objeto con ID {object_id}")
                input("\nPresione Enter para continuar...")
                return
            
            print(f"\nEditando objeto: {obj.name}")
            print("(Presione Enter para mantener el valor actual)")
            
            # Editar campos
            new_name = input(f"Nombre [{obj.name}]: ").strip()
            if new_name:
                obj.name = new_name
                
            new_description = input(f"Descripción [{obj.description}]: ").strip()
            if new_description:
                obj.description = new_description
            
            # Mostrar categorías
            categories = self.objectRepository.get_categories()
            print("\nCategorías disponibles:")
            for cat in categories:
                print(f"{cat[0]}. {cat[1]}")
            
            new_category = input(f"ID de categoría [{obj.category_id}]: ").strip()
            if new_category and new_category.isdigit():
                obj.category_id = int(new_category)
            
            # Actualizar en la base de datos
            if self.objectRepository.update(obj):
                print(f"\n✓ Objeto actualizado exitosamente!")
            else:
                print(f"\n✗ Error al actualizar el objeto")
            
        except Exception as e:
            print(f"Error al editar objeto: {e}")
        
        input("\nPresione Enter para continuar...")

    def delete_object(self):
        """Eliminar un objeto"""
        print("\n--- ELIMINAR OBJETO ---")
        try:
            object_id = self.get_valid_integer("Ingrese el ID del objeto a eliminar: ", 1)
            if object_id is None:
                return
            
            obj = self.objectService.get_object_by_id(object_id)
            if not obj:
                print(f"✗ No se encontró un objeto con ID {object_id}")
                input("\nPresione Enter para continuar...")
                return
            
            print(f"\n¿Está seguro de que desea eliminar '{obj.name}'?")
            confirm = input("Escriba 'CONFIRMAR' para eliminar: ").strip()
            
            if confirm == "CONFIRMAR":
                if self.objectRepository.delete(object_id):
                    print(f"\n✓ Objeto '{obj.name}' eliminado exitosamente!")
                else:
                    print(f"\n✗ Error al eliminar el objeto")
            else:
                print("\nOperación cancelada.")
            
        except Exception as e:
            print(f"Error al eliminar objeto: {e}")
        
        input("\nPresione Enter para continuar...")

    def list_objects_by_category(self):
        """Listar objetos por categoría"""
        print("\n--- OBJETOS POR CATEGORÍA ---")
        try:
            # Mostrar categorías disponibles
            categories = self.objectRepository.get_categories()
            print("Categorías disponibles:")
            for cat in categories:
                print(f"{cat[0]}. {cat[1]} - {cat[2]}")
            
            category_id = self.get_valid_integer("Seleccione el ID de la categoría: ", 1)
            if category_id is None:
                return
            
            objects = self.objectRepository.find_by_category(category_id)
            if not objects:
                print(f"No hay objetos en esta categoría.")
            else:
                print(f"\n{'ID':<3} {'Nombre':<25} {'Descripción':<35}")
                print("-" * 65)
                for obj in objects:
                    desc = obj.description[:32] + "..." if len(obj.description) > 35 else obj.description
                    print(f"{obj.id:<3} {obj.name:<25} {desc:<35}")
                print(f"\nTotal de objetos en esta categoría: {len(objects)}")
            
        except Exception as e:
            print(f"Error al listar objetos por categoría: {e}")
        
        input("\nPresione Enter para continuar...")

    def menu_loans(self):
        """Menú para gestionar préstamos"""
        while True:
            self.clear_screen()
            print("=" * 40)
            print("      GESTIÓN DE PRÉSTAMOS")
            print("=" * 40)
            print("1. Crear nuevo préstamo")
            print("2. Ver todos los préstamos")
            print("3. Ver préstamos activos")
            print("4. Devolver objeto prestado")
            print("5. Buscar préstamo por ID")
            print("6. Ver historial de préstamos")
            print("7. Volver al menú principal")
            print("=" * 40)
            
            option = self.get_valid_integer("Seleccione una opción (1-7): ", 1, 7)
            
            match option:
                case 1:
                    self.create_loan()
                case 2:
                    self.list_all_loans()
                case 3:
                    self.list_active_loans()
                case 4:
                    self.return_loan()
                case 5:
                    self.search_loan()
                case 6:
                    self.loan_history()
                case 7:
                    break

    def create_loan(self):
        """Crear un nuevo préstamo"""
        print("\n--- CREAR NUEVO PRÉSTAMO ---")
        try:
            # Mostrar amigos disponibles
            friends = self.friendService.get_all_friends()
            if not friends:
                print("No hay amigos registrados. Debe agregar amigos primero.")
                input("\nPresione Enter para continuar...")
                return
            
            print("\nAmigos disponibles:")
            for friend in friends:
                print(f"{friend.id}. {friend.name}")
            
            friend_id = self.get_valid_integer("Seleccione el ID del amigo: ", 1)
            if friend_id is None:
                return
            
            # Verificar que el amigo existe
            friend = self.friendService.get_friend_by_id(friend_id)
            if not friend:
                print(f"✗ No se encontró un amigo con ID {friend_id}")
                input("\nPresione Enter para continuar...")
                return
            
            # Mostrar objetos disponibles
            objects = self.objectService.get_all_objects()
            if not objects:
                print("No hay objetos registrados. Debe agregar objetos primero.")
                input("\nPresione Enter para continuar...")
                return
            
            print(f"\nObjetos disponibles:")
            for obj in objects:
                print(f"{obj.id}. {obj.name} - {obj.description}")
            
            object_id = self.get_valid_integer("Seleccione el ID del objeto: ", 1)
            if object_id is None:
                return
            
            # Verificar que el objeto existe
            obj = self.objectService.get_object_by_id(object_id)
            if not obj:
                print(f"✗ No se encontró un objeto con ID {object_id}")
                input("\nPresione Enter para continuar...")
                return
            
            # Crear el préstamo
            from domain.loan import Loan
            new_loan = Loan()
            new_loan.object_id = object_id
            new_loan.user_id = friend_id  # En este contexto, user_id es friend_id
            new_loan.loan_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            new_loan.return_date = None
            
            # Guardar en la base de datos
            if self.loanService.save_loan(new_loan):
                print(f"\n✓ Préstamo creado exitosamente!")
                print(f"Objeto: {obj.name}")
                print(f"Prestado a: {friend.name}")
                print(f"Fecha de préstamo: {new_loan.loan_date}")
            else:
                print(f"\n✗ Error al crear el préstamo")
            
        except Exception as e:
            print(f"Error al crear préstamo: {e}")
        
        input("\nPresione Enter para continuar...")

    def list_all_loans(self):
        """Listar todos los préstamos"""
        print("\n--- TODOS LOS PRÉSTAMOS ---")
        try:
            loans = self.loanService.get_all_loans()
            if not loans:
                print("No hay préstamos registrados.")
            else:
                print(f"\n{'ID':<3} {'Objeto':<20} {'Amigo':<20} {'F. Préstamo':<15} {'F. Devolución':<15} {'Estado':<10}")
                print("-" * 90)
                for loan in loans:
                    object_name = getattr(loan, 'object_name', 'Desconocido')
                    friend_name = getattr(loan, 'friend_name', 'Desconocido')
                    return_date = loan.return_date if loan.return_date else "Pendiente"
                    status = "Devuelto" if loan.is_returned else "Activo"
                    loan_date = loan.loan_date[:10] if loan.loan_date else "N/A"
                    return_date_short = return_date[:10] if return_date != "Pendiente" else return_date
                    
                    print(f"{loan.id:<3} {object_name:<20} {friend_name:<20} {loan_date:<15} {return_date_short:<15} {status:<10}")
                print(f"\nTotal de préstamos: {len(loans)}")
            
        except Exception as e:
            print(f"Error al listar préstamos: {e}")
        
        input("\nPresione Enter para continuar...")

    def list_active_loans(self):
        """Listar préstamos activos (no devueltos)"""
        print("\n--- PRÉSTAMOS ACTIVOS ---")
        try:
            loans = self.loanRepository.find_active_loans()
            if not loans:
                print("No hay préstamos activos.")
            else:
                print(f"\n{'ID':<3} {'Objeto':<20} {'Amigo':<20} {'F. Préstamo':<15}")
                print("-" * 60)
                for loan in loans:
                    object_name = getattr(loan, 'object_name', 'Desconocido')
                    friend_name = getattr(loan, 'friend_name', 'Desconocido')
                    loan_date = loan.loan_date[:10] if loan.loan_date else "N/A"
                    
                    print(f"{loan.id:<3} {object_name:<20} {friend_name:<20} {loan_date:<15}")
                print(f"\nTotal de préstamos activos: {len(loans)}")
            
        except Exception as e:
            print(f"Error al listar préstamos activos: {e}")
        
        input("\nPresione Enter para continuar...")

    def return_loan(self):
        """Marcar un préstamo como devuelto"""
        print("\n--- DEVOLVER OBJETO ---")
        try:
            # Mostrar préstamos activos
            active_loans = self.loanRepository.find_active_loans()
            if not active_loans:
                print("No hay préstamos activos para devolver.")
                input("\nPresione Enter para continuar...")
                return
            
            print("\nPréstamos activos:")
            for loan in active_loans:
                object_name = getattr(loan, 'object_name', 'Desconocido')
                friend_name = getattr(loan, 'friend_name', 'Desconocido')
                print(f"{loan.id}. {object_name} (prestado a {friend_name})")
            
            loan_id = self.get_valid_integer("Seleccione el ID del préstamo a devolver: ", 1)
            if loan_id is None:
                return
            
            # Verificar que el préstamo existe y está activo
            loan = self.loanService.get_loan_by_id(loan_id)
            if not loan:
                print(f"✗ No se encontró un préstamo con ID {loan_id}")
                input("\nPresione Enter para continuar...")
                return
            
            if loan.is_returned:
                print(f"✗ Este préstamo ya fue devuelto")
                input("\nPresione Enter para continuar...")
                return
            
            # Marcar como devuelto
            if self.loanRepository.mark_as_returned(loan_id):
                object_name = getattr(loan, 'object_name', 'Objeto')
                friend_name = getattr(loan, 'friend_name', 'Amigo')
                print(f"\n✓ Objeto '{object_name}' devuelto exitosamente!")
                print(f"Devuelto por: {friend_name}")
                print(f"Fecha de devolución: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print(f"\n✗ Error al procesar la devolución")
            
        except Exception as e:
            print(f"Error al procesar devolución: {e}")
        
        input("\nPresione Enter para continuar...")

    def search_loan(self):
        """Buscar préstamo por ID"""
        print("\n--- BUSCAR PRÉSTAMO ---")
        try:
            loan_id = self.get_valid_integer("Ingrese el ID del préstamo: ", 1)
            if loan_id is None:
                return
            
            loan = self.loanService.get_loan_by_id(loan_id)
            if loan:
                print(f"\n✓ Préstamo encontrado:")
                print(f"ID: {loan.id}")
                print(f"Objeto: {getattr(loan, 'object_name', 'Desconocido')}")
                print(f"Amigo: {getattr(loan, 'friend_name', 'Desconocido')}")
                print(f"Fecha de préstamo: {loan.loan_date}")
                print(f"Fecha de devolución: {loan.return_date if loan.return_date else 'Pendiente'}")
                print(f"Estado: {'Devuelto' if loan.is_returned else 'Activo'}")
            else:
                print(f"✗ No se encontró un préstamo con ID {loan_id}")
            
        except Exception as e:
            print(f"Error al buscar préstamo: {e}")
        
        input("\nPresione Enter para continuar...")

    def loan_history(self):
        """Ver historial completo de préstamos"""
        print("\n--- HISTORIAL DE PRÉSTAMOS ---")
        try:
            loans = self.loanService.get_all_loans()
            if not loans:
                print("No hay préstamos en el historial.")
            else:
                # Estadísticas
                total_loans = len(loans)
                active_loans = len([loan for loan in loans if not loan.is_returned])
                returned_loans = total_loans - active_loans
                
                print(f"\n=== ESTADÍSTICAS ===")
                print(f"Total de préstamos: {total_loans}")
                print(f"Préstamos activos: {active_loans}")
                print(f"Préstamos devueltos: {returned_loans}")
                
                print(f"\n=== HISTORIAL COMPLETO ===")
                print(f"{'ID':<3} {'Objeto':<20} {'Amigo':<20} {'F. Préstamo':<12} {'Estado':<10}")
                print("-" * 70)
                
                # Ordenar por fecha de préstamo (más reciente primero)
                loans_sorted = sorted(loans, key=lambda x: x.loan_date or "", reverse=True)
                
                for loan in loans_sorted:
                    object_name = getattr(loan, 'object_name', 'Desconocido')[:19]
                    friend_name = getattr(loan, 'friend_name', 'Desconocido')[:19]
                    loan_date = loan.loan_date[:10] if loan.loan_date else "N/A"
                    status = "Devuelto" if loan.is_returned else "Activo"
                    
                    print(f"{loan.id:<3} {object_name:<20} {friend_name:<20} {loan_date:<12} {status:<10}")
            
        except Exception as e:
            print(f"Error al mostrar historial: {e}")
        
        input("\nPresione Enter para continuar...")

    def menu_export(self):
        """Menú para exportar datos a CSV"""
        while True:
            self.clear_screen()
            print("=" * 40)
            print("       EXPORTAR DATOS A CSV")
            print("=" * 40)
            print("1. Exportar todos los datos")
            print("2. Exportar solo amigos")
            print("3. Exportar solo objetos")
            print("4. Exportar solo préstamos")
            print("5. Exportar solo categorías")
            print("6. Volver al menú principal")
            print("=" * 40)
            
            option = self.get_valid_integer("Seleccione una opción (1-6): ", 1, 6)
            
            match option:
                case 1:
                    self.export_all_data()
                case 2:
                    self.export_friends_only()
                case 3:
                    self.export_objects_only()
                case 4:
                    self.export_loans_only()
                case 5:
                    self.export_categories_only()
                case 6:
                    break

    def export_all_data(self):
        """Exportar todos los datos del sistema"""
        print("\n--- EXPORTAR TODOS LOS DATOS ---")
        try:
            print("Iniciando exportación completa...")
            print("Esta operación puede tomar unos minutos dependiendo de la cantidad de datos.")
            
            confirm = input("\n¿Desea continuar? (s/n): ").strip().lower()
            if confirm != 's':
                print("Exportación cancelada.")
                input("\nPresione Enter para continuar...")
                return
            
            results = self.csvExportService.export_all_data_to_csv()
            
            print("\n" + "=" * 50)
            print("EXPORTACIÓN COMPLETADA")
            print("=" * 50)
            
            total_records = 0
            for data_type, info in results.items():
                if info['file']:
                    print(f"\n{data_type.capitalize()}:")
                    print(f"  ✓ Archivo: {os.path.basename(info['file'])}")
                    print(f"  ✓ Registros exportados: {info['count']}")
                    total_records += info['count']
                else:
                    print(f"\n{data_type.capitalize()}:")
                    print(f"  ✗ Error en la exportación")
            
            print(f"\nTOTAL DE REGISTROS EXPORTADOS: {total_records}")
            
            # Crear archivo de resumen
            summary_file = self.csvExportService.create_summary_report(results)
            if summary_file:
                print(f"\nResumen guardado en: {os.path.basename(summary_file)}")
            
            if any(info['file'] for info in results.values()):
                print(f"\nArchivos guardados en la carpeta: exports/")
                print("Puede encontrar todos los archivos CSV en esa ubicación.")
            
        except Exception as e:
            print(f"Error durante la exportación: {e}")
        
        input("\nPresione Enter para continuar...")

    def export_friends_only(self):
        """Exportar solo los datos de amigos"""
        print("\n--- EXPORTAR AMIGOS ---")
        try:
            print("Exportando datos de amigos...")
            filepath, count = self.csvExportService.export_friends_to_csv()
            
            if filepath:
                print(f"\n✓ Exportación exitosa!")
                print(f"  Archivo: {os.path.basename(filepath)}")
                print(f"  Amigos exportados: {count}")
                print(f"  Ubicación: {filepath}")
            else:
                print("✗ Error en la exportación de amigos.")
                
        except Exception as e:
            print(f"Error al exportar amigos: {e}")
        
        input("\nPresione Enter para continuar...")

    def export_objects_only(self):
        """Exportar solo los datos de objetos"""
        print("\n--- EXPORTAR OBJETOS ---")
        try:
            print("Exportando datos de objetos...")
            filepath, count = self.csvExportService.export_objects_to_csv()
            
            if filepath:
                print(f"\n✓ Exportación exitosa!")
                print(f"  Archivo: {os.path.basename(filepath)}")
                print(f"  Objetos exportados: {count}")
                print(f"  Ubicación: {filepath}")
            else:
                print("✗ Error en la exportación de objetos.")
                
        except Exception as e:
            print(f"Error al exportar objetos: {e}")
        
        input("\nPresione Enter para continuar...")

    def export_loans_only(self):
        """Exportar solo los datos de préstamos"""
        print("\n--- EXPORTAR PRÉSTAMOS ---")
        try:
            print("Exportando datos de préstamos...")
            filepath, count = self.csvExportService.export_loans_to_csv()
            
            if filepath:
                print(f"\n✓ Exportación exitosa!")
                print(f"  Archivo: {os.path.basename(filepath)}")
                print(f"  Préstamos exportados: {count}")
                print(f"  Ubicación: {filepath}")
            else:
                print("✗ Error en la exportación de préstamos.")
                
        except Exception as e:
            print(f"Error al exportar préstamos: {e}")
        
        input("\nPresione Enter para continuar...")

    def export_categories_only(self):
        """Exportar solo los datos de categorías"""
        print("\n--- EXPORTAR CATEGORÍAS ---")
        try:
            print("Exportando datos de categorías...")
            filepath, count = self.csvExportService.export_categories_to_csv()
            
            if filepath:
                print(f"\n✓ Exportación exitosa!")
                print(f"  Archivo: {os.path.basename(filepath)}")
                print(f"  Categorías exportadas: {count}")
                print(f"  Ubicación: {filepath}")
            else:
                print("✗ Error en la exportación de categorías.")
                
        except Exception as e:
            print(f"Error al exportar categorías: {e}")
        
        input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    app = App()
    app.run_app()