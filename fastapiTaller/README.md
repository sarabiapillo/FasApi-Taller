# Sistema de Gestión - APIs REST

Sistema de gestión con arquitectura hexagonal que incluye dos APIs independientes para la gestión de Clientes y Vehículos.

## 🚀 Características

- **API de Clientes** (Puerto 8005): CRUD completo para gestión de clientes con interfaz web
- **API de Vehículos** (Puerto 8006): CRUD completo para gestión de vehículos con interfaz web
- **Menú Principal** (Puerto 8000): Interfaz web para acceso rápido a las APIs
- **Interfaces Web Interactivas**: CRUD completo desde el navegador sin necesidad de Postman
- **Arquitectura Hexagonal / Clean Architecture**
- **Almacenamiento en Memoria**: No requiere base de datos
- **CORS habilitado**: Permite peticiones desde cualquier origen
- **Documentación automática**: Swagger UI en cada API

## 📋 Requisitos

- Python 3.11+
- pip

## 🔧 Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## 🏃 Ejecución

### Opción 1: Script de Inicio Rápido (Recomendado) ⭐

**PowerShell:**
```bash
.\iniciar.ps1
```

**CMD/Batch:**
```bash
iniciar.bat
```

Esto iniciará automáticamente:
- Menú Principal en http://localhost:8000
- API Clientes en http://localhost:8005
- API Vehículos en http://localhost:8006

### Opción 2: Iniciar APIs individuales

**Menú Principal:**
```bash
.\start_menu.ps1
```

**API de Clientes:**
```bash
.\start_clientes.ps1
```

**API de Vehículos:**
```bash
.\start_vehiculos.ps1
```

### Opción 3: Manual
```bash
# Terminal 1 - Menú
cd "ruta/al/proyecto"
$env:PYTHONPATH = $PWD
python -m uvicorn infrastructure.api.main_menu:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 - Clientes
cd "ruta/al/proyecto"
$env:PYTHONPATH = $PWD
python -m uvicorn infrastructure.api.main_clientes:app --host 0.0.0.0 --port 8005 --reload

# Terminal 3 - Vehículos
cd "ruta/al/proyecto"
$env:PYTHONPATH = $PWD
python -m uvicorn infrastructure.api.main_vehiculos:app --host 0.0.0.0 --port 8006 --reload
```

## 🐳 Docker

### Construir y ejecutar con Docker Compose:
```bash
docker-compose up --build
```

### Ejecutar en segundo plano:
```bash
docker-compose up -d
```

### Detener servicios:
```bash
docker-compose down
```

## 📚 Documentación de las APIs

### 🌐 Interfaces Web Interactivas

**API de Clientes (Puerto 8005):**
- **Interfaz Web:** http://localhost:8005 
- Permite crear, ver, editar y eliminar clientes directamente desde el navegador
- Validación en tiempo real
- Contador de registros
- Diseño moderno y responsive

**API de Vehículos (Puerto 8006):**
- **Interfaz Web:** http://localhost:8006
- Permite crear, ver, editar y eliminar vehículos directamente desde el navegador
- Búsqueda y filtrado por marca
- Validación en tiempo real
- Contador de registros
- Diseño moderno y responsive

### API de Clientes (Puerto 8005)

**Endpoints:**
- `GET /api/v1/clientes/` - Listar todos los clientes
- `GET /api/v1/clientes/{id}` - Obtener un cliente por ID
- `POST /api/v1/clientes/` - Crear un nuevo cliente
- `PUT /api/v1/clientes/{id}` - Actualizar un cliente
- `DELETE /api/v1/clientes/{id}` - Eliminar un cliente

**Swagger UI:** http://localhost:8005/docs

**Ejemplo de Cliente:**
```json
{
  "nombre": "Juan",
  "apellido": "Pérez",
  "email": "juan@example.com",
  "telefono": "+1234567890",
  "direccion": "Calle Principal 123"
}
```

### API de Vehículos (Puerto 8006)

**Endpoints:**
- `GET /api/v1/vehiculos/` - Listar todos los vehículos
- `GET /api/v1/vehiculos/{id}` - Obtener un vehículo por ID
- `GET /api/v1/vehiculos/?marca={marca}` - Buscar vehículos por marca
- `POST /api/v1/vehiculos/` - Crear un nuevo vehículo
- `PUT /api/v1/vehiculos/{id}` - Actualizar un vehículo
- `DELETE /api/v1/vehiculos/{id}` - Eliminar un vehículo

**Swagger UI:** http://localhost:8006/docs

**Ejemplo de Vehículo:**
```json
{
  "marca": "Toyota",
  "modelo": "Corolla",
  "año": 2023,
  "placa": "ABC123",
  "color": "Blanco",
  "tipo": "sedan",
  "precio": 25000.00
}
```

## 🏗️ Estructura del Proyecto

```
fastapiTaller/
├── core/                          # Núcleo del dominio
│   ├── domain/
│   │   └── entities/
│   │       ├── cliente.py         # Entidad Cliente
│   │       └── vehiculo.py        # Entidad Vehículo
│   └── config/
├── application/                    # Capa de aplicación
│   └── services/
│       ├── cliente_service.py     # Lógica de negocio de clientes
│       └── vehiculo_service.py    # Lógica de negocio de vehículos
├── infrastructure/                 # Infraestructura
│   ├── adapters/
│   │   └── database/
│   │       ├── cliente_repository.py    # Repositorio en memoria
│   │       └── vehiculo_repository.py   # Repositorio en memoria
│   └── api/
│       ├── main_menu.py           # Menú principal (puerto 8000)
│       ├── main_clientes.py       # API Clientes (puerto 8005)
│       ├── main_vehiculos.py      # API Vehículos (puerto 8006)
│       └── v1/
│           ├── endpoints/
│           │   ├── clientes.py
│           │   └── vehiculos.py
│           ├── schemas_clientes.py
│           └── schemas_vehiculos.py
├── start_all.ps1                  # Iniciar todas las APIs
├── start_menu.ps1                 # Iniciar menú principal
├── start_clientes.ps1             # Iniciar API clientes
├── start_vehiculos.ps1            # Iniciar API vehículos
├── docker-compose.yml             # Configuración Docker
├── Dockerfile                     # Imagen Docker
└── requirements.txt               # Dependencias Python
```

## 🎯 Características Técnicas

- **FastAPI**: Frame tienes 3 opciones:

### Opción 1: Interfaces Web (Más Fácil) ⭐
1. Accede al menú principal: http://localhost:8000
2. Haz clic en "🌐 Interfaz Web" de Clientes o Vehículos
3. Usa los formularios para crear, editar y eliminar registros
4. ¡No necesitas Postman ni otras herramientas!

### Opción 2: Swagger UI
1. API Clientes: http://localhost:8005/docs
2. API Vehículos: http://localhost:8006/docs
3. Prueba los endpoints directamente desde la documentación

### Opción 3: Herramientas externas
- Postman
- curl
-as (dominio, aplicación, infraestructura)
- **Almacenamiento en Memoria**: Datos persistentes durante la ejecución
- **Validaciones**: Validación automática de emails, unicidad de placas, etc.

## 📝 Notas

- Los datos se almacenan en memoria y se pierden al reiniciar las APIs
- Cada API es completamente independiente
- CORS está configurado para aceptar peticiones de cualquier origen (en producción, especificar orígenes permitidos)
- Las APIs incluyen validaciones de negocio (unicidad de emails y placas)

## 🔍 Testing

Para probar las APIs:

1. Accede al menú principal: http://localhost:8000
2. Utiliza Swagger UI para interactuar con las APIs
3. O utiliza herramientas como Postman, curl, o httpie

## 📄 Licencia

Este proyecto es de código abierto para fines educativos.
