import csv
import os
from datetime import datetime
from service.FriendService import FriendService
from service.ObjectService import ObjectService
from service.LoanService import LoanService
from repository.ObjectRepository import ObjectRepository


class CSVExportService:
    def __init__(self):
        """Inicializar el servicio de exportación CSV"""
        self.friend_service = FriendService()
        self.object_service = ObjectService()
        self.loan_service = LoanService()
        self.object_repository = ObjectRepository()

    def create_export_directory(self):
        """Crear directorio para las exportaciones"""
        export_dir = "exports"
        if not os.path.exists(export_dir):
            os.makedirs(export_dir)
        return export_dir

    def export_friends_to_csv(self, filename=None):
        """Exportar todos los amigos a un archivo CSV"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"friends_export_{timestamp}.csv"
            
            export_dir = self.create_export_directory()
            filepath = os.path.join(export_dir, filename)
            
            friends = self.friend_service.get_all_friends()
            
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['ID', 'Nombre', 'Teléfono', 'Email', 'Dirección', 'Rol']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for friend in friends:
                    writer.writerow({
                        'ID': friend.id,
                        'Nombre': friend.name,
                        'Teléfono': friend.phone,
                        'Email': friend.mail,
                        'Dirección': friend._adress,
                        'Rol': friend._rol
                    })
            
            return filepath, len(friends)
        except Exception as e:
            print(f"Error al exportar amigos: {e}")
            return None, 0

    def export_objects_to_csv(self, filename=None):
        """Exportar todos los objetos a un archivo CSV"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"objects_export_{timestamp}.csv"
            
            export_dir = self.create_export_directory()
            filepath = os.path.join(export_dir, filename)
            
            objects = self.object_service.get_all_objects()
            
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['ID', 'Nombre', 'Descripción', 'Estado', 'Categoría ID', 'Categoría']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for obj in objects:
                    writer.writerow({
                        'ID': obj.id,
                        'Nombre': obj.name,
                        'Descripción': obj._description,
                        'Estado': obj._state,
                        'Categoría ID': obj.category_id,
                        'Categoría': obj.category_name
                    })
            
            return filepath, len(objects)
        except Exception as e:
            print(f"Error al exportar objetos: {e}")
            return None, 0

    def export_loans_to_csv(self, filename=None):
        """Exportar todos los préstamos a un archivo CSV"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"loans_export_{timestamp}.csv"
            
            export_dir = self.create_export_directory()
            filepath = os.path.join(export_dir, filename)
            
            loans = self.loan_service.get_all_loans()
            
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['ID', 'Fecha Préstamo', 'Fecha Devolución', 'Devuelto', 
                             'Objeto ID', 'Objeto', 'Amigo ID', 'Amigo']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for loan in loans:
                    writer.writerow({
                        'ID': loan.id,
                        'Fecha Préstamo': loan.loan_date,
                        'Fecha Devolución': loan.return_date,
                        'Devuelto': 'Sí' if loan.is_returned else 'No',
                        'Objeto ID': loan.object_id,
                        'Objeto': loan.object_name,
                        'Amigo ID': loan.user_id,
                        'Amigo': loan.friend_name
                    })
            
            return filepath, len(loans)
        except Exception as e:
            print(f"Error al exportar préstamos: {e}")
            return None, 0

    def export_categories_to_csv(self, filename=None):
        """Exportar todas las categorías a un archivo CSV"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"categories_export_{timestamp}.csv"
            
            export_dir = self.create_export_directory()
            filepath = os.path.join(export_dir, filename)
            
            categories = self.object_repository.get_categories()
            
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['ID', 'Nombre', 'Descripción']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for category in categories:
                    writer.writerow({
                        'ID': category[0],
                        'Nombre': category[1] if len(category) > 1 else '',
                        'Descripción': category[2] if len(category) > 2 else category[1]
                    })
            
            return filepath, len(categories)
        except Exception as e:
            print(f"Error al exportar categorías: {e}")
            return None, 0

    def export_all_data_to_csv(self):
        """Exportar todos los datos a archivos CSV separados"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        results = {}
        
        print("Iniciando exportación completa de datos...")
        
        # Exportar amigos
        print("Exportando amigos...")
        friends_file, friends_count = self.export_friends_to_csv(f"friends_{timestamp}.csv")
        results['friends'] = {'file': friends_file, 'count': friends_count}
        
        # Exportar objetos
        print("Exportando objetos...")
        objects_file, objects_count = self.export_objects_to_csv(f"objects_{timestamp}.csv")
        results['objects'] = {'file': objects_file, 'count': objects_count}
        
        # Exportar préstamos
        print("Exportando préstamos...")
        loans_file, loans_count = self.export_loans_to_csv(f"loans_{timestamp}.csv")
        results['loans'] = {'file': loans_file, 'count': loans_count}
        
        # Exportar categorías
        print("Exportando categorías...")
        categories_file, categories_count = self.export_categories_to_csv(f"categories_{timestamp}.csv")
        results['categories'] = {'file': categories_file, 'count': categories_count}
        
        return results

    def create_summary_report(self, export_results):
        """Crear un archivo de resumen de la exportación"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = self.create_export_directory()
            summary_file = os.path.join(export_dir, f"export_summary_{timestamp}.txt")
            
            with open(summary_file, 'w', encoding='utf-8') as f:
                f.write("RESUMEN DE EXPORTACIÓN DE DATOS\n")
                f.write("=" * 40 + "\n")
                f.write(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                total_records = 0
                for data_type, info in export_results.items():
                    if info['file']:
                        f.write(f"{data_type.capitalize()}:\n")
                        f.write(f"  - Archivo: {os.path.basename(info['file'])}\n")
                        f.write(f"  - Registros exportados: {info['count']}\n")
                        f.write(f"  - Ruta completa: {info['file']}\n\n")
                        total_records += info['count']
                    else:
                        f.write(f"{data_type.capitalize()}: ERROR EN EXPORTACIÓN\n\n")
                
                f.write(f"TOTAL DE REGISTROS EXPORTADOS: {total_records}\n")
                f.write("=" * 40 + "\n")
            
            return summary_file
        except Exception as e:
            print(f"Error al crear el resumen: {e}")
            return None