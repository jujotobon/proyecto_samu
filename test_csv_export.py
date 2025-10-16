#!/usr/bin/env python3
"""
Test script para demostrar la funcionalidad de exportación CSV
"""
import sys
import os

# Agregar el directorio raíz al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from service.CSVExportService import CSVExportService

def test_csv_export():
    """Función de prueba para la exportación CSV"""
    print("=" * 50)
    print("PRUEBA DE EXPORTACIÓN CSV")
    print("=" * 50)
    
    try:
        # Crear instancia del servicio de exportación
        csv_service = CSVExportService()
        print("✓ Servicio de exportación CSV inicializado correctamente")
        
        # Probar exportación completa
        print("\nIniciando exportación completa de datos...")
        results = csv_service.export_all_data_to_csv()
        
        print("\nResultados de la exportación:")
        print("-" * 30)
        
        total_records = 0
        for data_type, info in results.items():
            if info['file']:
                print(f"✓ {data_type.capitalize()}: {info['count']} registros -> {os.path.basename(info['file'])}")
                total_records += info['count']
            else:
                print(f"✗ {data_type.capitalize()}: Error en exportación")
        
        print(f"\nTotal de registros exportados: {total_records}")
        
        # Crear resumen
        summary_file = csv_service.create_summary_report(results)
        if summary_file:
            print(f"✓ Resumen creado: {os.path.basename(summary_file)}")
        
        print(f"\nTodos los archivos se han guardado en la carpeta: exports/")
        print("=" * 50)
        print("PRUEBA COMPLETADA EXITOSAMENTE")
        print("=" * 50)
        
    except Exception as e:
        print(f"Error durante la prueba: {e}")
        print("Verifique que:")
        print("1. La base de datos esté configurada correctamente")
        print("2. Los servicios estén funcionando")
        print("3. Tenga permisos para crear archivos")

if __name__ == "__main__":
    test_csv_export()