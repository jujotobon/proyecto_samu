# 📚 Sistema de Gestión de Préstamos de Objetos

Un sistema completo desarrollado en Python para gestionar préstamos de objetos entre amigos, con arquitectura limpia y validaciones robustas.

## 🚀 Características Principales

- **Gestión de Amigos**: CRUD completo para administrar contactos
- **Gestión de Objetos**: Organización por categorías con descripciones detalladas
- **Sistema de Préstamos**: Control completo del flujo de préstamos y devoluciones
- **Base de Datos**: Compatible con MySQL y SQLite
- **Validaciones**: Sistema robusto de validación de datos
- **Interfaz Intuitiva**: Menús navegables con validación de entrada

## 🏗️ Arquitectura del Sistema

El proyecto sigue una arquitectura limpia con separación de responsabilidades:

```
book_app_python-main/
├── domain/           # Entidades del negocio
├── repository/       # Acceso a datos
├── service/         # Lógica de negocio
├── view/           # Interfaz de usuario
└── test/          # Pruebas del sistema
```

### 📁 Estructura de Carpetas

#### **domain/** - Entidades del Dominio
- `Friend.py` - Modelo de amigo
- `object.py` - Modelo de objeto prestable
- `loan.py` - Modelo de préstamo
- `Category.py` - Modelo de categoría
- `User.py` - Modelo de usuario
- `Rol.py` - Modelo de rol
- `admin.py` - Modelo de administrador

#### **repository/** - Capa de Acceso a Datos
- `Conexion.py` - Gestión de conexiones a BD y validaciones
- `FriendRepository.py` - CRUD de amigos
- `ObjectRepository.py` - CRUD de objetos
- `LoanRepository.py` - CRUD de préstamos
- `Category_Repository.py` - CRUD de categorías
- `UserRepository.py` - CRUD de usuarios
- `RolRepository.py` - CRUD de roles
- `AdminRepository.py` - CRUD de administradores
- `FriendRepositoryDB.py` - Implementación específica de BD

#### **service/** - Lógica de Negocio
- `FriendService.py` - Servicios de amigos
- `ObjectService.py` - Servicios de objetos
- `LoanService.py` - Servicios de préstamos
- `Category_Service.py` - Servicios de categorías
- `UserService.py` - Servicios de usuarios
- `RolService.py` - Servicios de roles
- `AdminService.py` - Servicios de administradores

#### **view/** - Interfaz de Usuario
- `App.py` - Aplicación principal con menús interactivos

## 🗄️ Base de Datos

### Configuración Automática
El sistema crea automáticamente las siguientes tablas:

#### **friend** - Tabla de Amigos
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | INT/INTEGER | Clave primaria |
| name | VARCHAR(255) | Nombre del amigo |
| phone | VARCHAR(50) | Teléfono |
| email | VARCHAR(255) | Email único |
| address | TEXT | Dirección |
| rol | VARCHAR(100) | Rol (Amigo, Familiar, etc.) |

#### **object** - Tabla de Objetos
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | INT/INTEGER | Clave primaria |
| name | VARCHAR(255) | Nombre del objeto |
| description | TEXT | Descripción detallada |
| category_id | INT/INTEGER | Referencia a categoría |

#### **loan** - Tabla de Préstamos
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | INT/INTEGER | Clave primaria |
| object_id | INT/INTEGER | Referencia a objeto |
| friend_id | INT/INTEGER | Referencia a amigo |
| loan_date | DATETIME/TEXT | Fecha de préstamo |
| return_date | DATETIME/TEXT | Fecha de devolución |
| is_returned | INT/INTEGER | Estado (0=activo, 1=devuelto) |

#### **category** - Tabla de Categorías
| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | INT/INTEGER | Clave primaria |
| name | VARCHAR(255) | Nombre de categoría |
| description | TEXT | Descripción |

Categorías predeterminadas:
1. **Libros** - Libros y material de lectura
2. **Herramientas** - Herramientas de trabajo
3. **Electrónicos** - Dispositivos electrónicos
4. **Juegos** - Juegos de mesa y videojuegos
5. **Otros** - Otros objetos

### Configuración de Base de Datos

#### MySQL (XAMPP)
```python
# En repository/Conexion.py
self.use_sqlite = False
self.mysql_config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '',
    'database': 'book_app'
}
```

#### SQLite
```python
# En repository/Conexion.py
self.use_sqlite = True
self.db_path = "loan_system.db"
```

## 🛡️ Sistema de Validaciones

### Validaciones Implementadas

#### **Nombres**
- Longitud: 2-100 caracteres
- Caracteres permitidos: letras, espacios, guiones, puntos
- Patrón regex: `^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s\-\.]{2,100}$`

#### **Emails**
- Formato estándar requerido
- Patrón regex: `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`
- Unicidad en la base de datos

#### **Teléfonos**
- Longitud: 7-20 caracteres
- Caracteres permitidos: dígitos, espacios, guiones, paréntesis, +
- Patrón regex: `^[\d\s\-\(\)\+]{7,20}$`

#### **Direcciones**
- Longitud mínima: 5 caracteres
- Longitud máxima: 200 caracteres

#### **Descripciones**
- Longitud: 5-500 caracteres
- Requeridas para objetos

#### **Integridad Referencial**
- Verificación de existencia de categorías
- Verificación de existencia de amigos
- Verificación de existencia de objetos
- Prevención de préstamos duplicados (mismo objeto)

#### **Sanitización**
- Remoción de caracteres peligrosos: `<>"\';`
- Limpieza automática de espacios en blanco

## 🎯 Funcionalidades del Sistema

### 1. **Gestión de Amigos**

#### ➕ Agregar Amigo
- Solicita: nombre, teléfono, email, dirección, rol
- Validaciones: formato de datos, email único
- Sanitización automática de datos

#### 📋 Listar Amigos
- Muestra todos los amigos registrados
- Formato tabular con ID, nombre, teléfono, email, dirección, rol
- Contador total de amigos

#### 🔍 Buscar Amigo
- Búsqueda por ID
- Muestra información completa del amigo
- Manejo de casos no encontrados

#### ✏️ Editar Amigo
- Modificación de cualquier campo
- Validaciones completas
- Verificación de email único (excluyendo el actual)
- Opción de mantener valores actuales (Enter vacío)

#### 🗑️ Eliminar Amigo
- Confirmación requerida ("CONFIRMAR")
- Verificación de existencia
- Eliminación segura de la base de datos

### 2. **Gestión de Objetos**

#### ➕ Agregar Objeto
- Solicita: nombre, descripción, categoría
- Validaciones: formato, longitud, categoría válida
- Verificación de nombre único
- Selección de categoría desde lista

#### 📋 Listar Objetos
- Muestra todos los objetos con categorías
- Formato tabular: ID, nombre, descripción, categoría
- Contador total de objetos

#### 🔍 Buscar Objeto
- Búsqueda por ID
- Información completa con categoría
- Manejo de casos no encontrados

#### ✏️ Editar Objeto
- Modificación de todos los campos
- Validaciones completas
- Verificación de nombre único (excluyendo actual)
- Selección de nueva categoría

#### 🗑️ Eliminar Objeto
- Confirmación requerida
- Verificación de existencia
- Eliminación segura

#### 📂 Listar por Categoría
- Filtrado por categoría específica
- Selección de categoría desde lista
- Contador por categoría

### 3. **Gestión de Préstamos**

#### ➕ Crear Préstamo
- Selección de amigo desde lista disponible
- Selección de objeto desde lista disponible
- Validaciones:
  - Amigo debe existir
  - Objeto debe existir
  - Objeto no debe estar prestado actualmente
- Fecha automática de préstamo
- Estado inicial: activo (no devuelto)

#### 📋 Ver Todos los Préstamos
- Lista completa de préstamos (activos y devueltos)
- Información: ID, objeto, amigo, fecha préstamo, fecha devolución, estado
- Ordenamiento por fecha (más reciente primero)

#### 🟢 Ver Préstamos Activos
- Solo préstamos no devueltos
- Formato tabular simplificado
- Útil para seguimiento de objetos prestados

#### 📥 Devolver Objeto
- Lista de préstamos activos para selección
- Validaciones:
  - Préstamo debe existir
  - Préstamo debe estar activo
- Fecha automática de devolución
- Actualización de estado a "devuelto"

#### 🔍 Buscar Préstamo
- Búsqueda por ID de préstamo
- Información completa con nombres de objeto y amigo
- Estado actual del préstamo

#### 📊 Historial de Préstamos
- Vista completa del historial
- Estadísticas:
  - Total de préstamos
  - Préstamos activos
  - Préstamos devueltos
- Ordenamiento cronológico

## 🖥️ Interfaz de Usuario

### Menú Principal
```
========================================
           MENÚ PRINCIPAL
========================================
1. Gestionar Amigos
2. Gestionar Mis Objetos
3. Gestionar Mis Préstamos
4. Salir
========================================
```

### Menú de Amigos
```
========================================
        GESTIÓN DE AMIGOS
========================================
1. Agregar nuevo amigo
2. Ver todos los amigos
3. Buscar amigo por ID
4. Editar amigo
5. Eliminar amigo
6. Volver al menú principal
========================================
```

### Menú de Objetos
```
========================================
       GESTIÓN DE OBJETOS
========================================
1. Agregar nuevo objeto
2. Ver todos los objetos
3. Buscar objeto por ID
4. Editar objeto
5. Eliminar objeto
6. Ver objetos por categoría
7. Volver al menú principal
========================================
```

### Menú de Préstamos
```
========================================
      GESTIÓN DE PRÉSTAMOS
========================================
1. Crear nuevo préstamo
2. Ver todos los préstamos
3. Ver préstamos activos
4. Devolver objeto prestado
5. Buscar préstamo por ID
6. Ver historial de préstamos
7. Volver al menú principal
========================================
```

## 🔧 Instalación y Configuración

### Requisitos
- Python 3.7 o superior
- MySQL (opcional, para usar con XAMPP)
- Módulo `mysql-connector-python` (para MySQL)

### Instalación

1. **Clonar/Descargar el proyecto**
```bash
git clone [url-del-repositorio]
cd book_app_python-main
```

2. **Instalar dependencias**
```bash
pip install mysql-connector-python
```

3. **Configurar base de datos**

Para **MySQL** (XAMPP):
- Iniciar XAMPP
- Crear base de datos `book_app` en phpMyAdmin
- Verificar configuración en `repository/Conexion.py`

Para **SQLite** (sin configuración adicional):
- Cambiar `self.use_sqlite = True` en `repository/Conexion.py`

4. **Ejecutar la aplicación**
```bash
python -m view.App
```

### Primera Ejecución
- El sistema creará automáticamente todas las tablas necesarias
- Se insertarán las categorías predeterminadas
- Se realizará una prueba de conexión

## 🧪 Pruebas del Sistema

### Script de Pruebas Automáticas
```bash
python test_system.py
```

Las pruebas verifican:
- ✅ Conexión a base de datos
- ✅ Operaciones CRUD de amigos
- ✅ Operaciones CRUD de objetos
- ✅ Operaciones CRUD de préstamos
- ✅ Integridad referencial
- ✅ Validaciones de datos

## 📈 Ejemplos de Uso

### Flujo Típico de Uso

1. **Agregar Amigos**
   - Registrar contactos de personas a quienes prestar objetos
   - Validar información de contacto

2. **Registrar Objetos**
   - Categorizar objetos prestables
   - Describir características importantes

3. **Gestionar Préstamos**
   - Crear préstamo seleccionando amigo y objeto
   - Hacer seguimiento de objetos prestados
   - Registrar devoluciones

4. **Análisis y Reportes**
   - Revisar historial de préstamos
   - Identificar objetos más prestados
   - Seguimiento de amigos más activos

### Casos de Uso Avanzados

#### Prevención de Pérdidas
- Control de objetos actualmente prestados
- Historial completo para seguimiento
- Información de contacto para recordatorios

#### Organización Personal
- Categorización de objetos
- Descripciones detalladas para identificación
- Sistema de búsqueda eficiente

#### Gestión Social
- Registro de diferentes tipos de relaciones (amigos, familia, compañeros)
- Historial de interacciones de préstamo
- Facilita la confianza y reciprocidad

## 🛠️ Mantenimiento y Extensibilidad

### Arquitectura Extensible
- **Separación de capas**: Fácil modificación sin afectar otras partes
- **Patrón Repository**: Cambio simple entre diferentes bases de datos
- **Servicios independientes**: Lógica de negocio reutilizable
- **Validaciones centralizadas**: Mantenimiento simplificado

### Posibles Extensiones
- **API REST**: Exposición de servicios web
- **Interfaz gráfica**: GUI con tkinter o PyQt
- **Notificaciones**: Recordatorios de devolución
- **Reportes**: Generación de estadísticas avanzadas
- **Autenticación**: Sistema multi-usuario
- **Sincronización**: Backup y restauración de datos

### Mejores Prácticas Implementadas
- ✅ Código limpio y documentado
- ✅ Manejo de errores robusto
- ✅ Validación de entrada de usuario
- ✅ Sanitización de datos
- ✅ Separación de responsabilidades
- ✅ Principios SOLID
- ✅ Patrón MVC adaptado

## 🤝 Contribuciones

### Cómo Contribuir
1. Fork del repositorio
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

### Áreas de Mejora
- [ ] Interfaz gráfica de usuario
- [ ] API REST
- [ ] Sistema de notificaciones
- [ ] Reportes avanzados
- [ ] Tests unitarios adicionales
- [ ] Documentación API
- [ ] Internacionalización

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👥 Autor

Desarrollado como proyecto educativo para demostrar:
- Arquitectura de software limpia
- Desarrollo orientado a objetos en Python
- Integración con bases de datos
- Validación y sanitización de datos
- Diseño de interfaces de usuario en consola

---

## 📞 Soporte

Para preguntas, sugerencias o reportes de bugs:
- Crear un issue en GitHub
- Revisar la documentación del código
- Ejecutar las pruebas automáticas para diagnóstico

¡Gracias por usar el Sistema de Gestión de Préstamos de Objetos! 🎉