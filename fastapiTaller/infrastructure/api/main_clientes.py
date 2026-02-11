"""Aplicación FastAPI para la API de Clientes - Puerto 8005."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from infrastructure.api.v1.endpoints import clientes
import os

app = FastAPI(
    title="API de Clientes",
    description="API REST para gestión de clientes",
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
app.include_router(clientes.router, prefix="/api/v1")


@app.get("/")
async def root():
    """Redirige a la interfaz web de clientes."""
    html_path = os.path.join(os.path.dirname(__file__), "static", "clientes.html")
    if os.path.exists(html_path):
        return FileResponse(html_path)
    return {
        "message": "API de Clientes",
        "version": "1.0.0",
        "docs": "/docs",
        "web_interface": "/web",
        "endpoints": {
            "listar_clientes": "GET /api/v1/clientes/",
            "obtener_cliente": "GET /api/v1/clientes/{id}",
            "crear_cliente": "POST /api/v1/clientes/",
            "actualizar_cliente": "PUT /api/v1/clientes/{id}",
            "eliminar_cliente": "DELETE /api/v1/clientes/{id}"
        }
    }


@app.get("/web")
async def interfaz_web():
    """Interfaz web para gestión de clientes."""
    html_path = os.path.join(os.path.dirname(__file__), "static", "clientes.html")
    if os.path.exists(html_path):
        return FileResponse(html_path)
    return {"error": "Interfaz web no encontrada"}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8005)
