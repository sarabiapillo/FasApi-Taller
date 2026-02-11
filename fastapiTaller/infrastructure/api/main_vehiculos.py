"""Aplicación FastAPI para la API de Vehículos - Puerto 8006."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from infrastructure.api.v1.endpoints import vehiculos
import os

app = FastAPI(
    title="API de Vehículos",
    description="API REST para gestión de vehículos",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar archivos estáticos
static_path = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_path):
    app.mount("/static", StaticFiles(directory=static_path), name="static")

# Incluir routers
app.include_router(vehiculos.router, prefix="/api/v1")


@app.get("/")
async def root():
    """Redirige a la interfaz web de vehículos."""
    html_path = os.path.join(os.path.dirname(__file__), "static", "vehiculos.html")
    if os.path.exists(html_path):
        return FileResponse(html_path)
    return {
        "message": "API de Vehículos",
        "version": "1.0.0",
        "docs": "/docs",
        "web_interface": "/web",
        "endpoints": {
            "listar_vehiculos": "GET /api/v1/vehiculos/",
            "obtener_vehiculo": "GET /api/v1/vehiculos/{id}",
            "crear_vehiculo": "POST /api/v1/vehiculos/",
            "actualizar_vehiculo": "PUT /api/v1/vehiculos/{id}",
            "eliminar_vehiculo": "DELETE /api/v1/vehiculos/{id}",
            "buscar_por_marca": "GET /api/v1/vehiculos/?marca={marca}"
        }
    }


@app.get("/web")
async def interfaz_web():
    """Interfaz web para gestión de vehículos."""
    html_path = os.path.join(os.path.dirname(__file__), "static", "vehiculos.html")
    if os.path.exists(html_path):
        return FileResponse(html_path)
    return {"error": "Interfaz web no encontrada"}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8006)
