"""Página HTML de menú principal."""
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Menú Principal - Sistema de Gestión",
    description="Punto de entrada al sistema",
    version="1.0.0"
)

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_class=HTMLResponse)
async def menu_principal():
    """Página principal con menú de navegación."""
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Sistema de Gestión - Menú Principal</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            .container {
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                padding: 40px;
                max-width: 800px;
                width: 100%;
            }
            h1 {
                color: #333;
                text-align: center;
                margin-bottom: 10px;
                font-size: 2.5em;
            }
            .subtitle {
                text-align: center;
                color: #666;
                margin-bottom: 40px;
                font-size: 1.1em;
            }
            .api-cards {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 20px;
                margin-bottom: 30px;
            }
            .api-card {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                border-radius: 15px;
                padding: 30px;
                color: white;
                transition: transform 0.3s, box-shadow 0.3s;
            }
            .api-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            }
            .api-card h2 {
                margin-bottom: 15px;
                font-size: 1.8em;
            }
            .api-card p {
                margin-bottom: 20px;
                opacity: 0.9;
            }
            .links {
                display: flex;
                flex-direction: column;
                gap: 10px;
            }
            .api-link {
                background: rgba(255,255,255,0.2);
                padding: 10px 15px;
                border-radius: 8px;
                text-decoration: none;
                color: white;
                display: flex;
                justify-content: space-between;
                align-items: center;
                transition: background 0.3s;
            }
            .api-link:hover {
                background: rgba(255,255,255,0.3);
            }
            .badge {
                background: rgba(255,255,255,0.3);
                padding: 4px 10px;
                border-radius: 12px;
                font-size: 0.85em;
            }
            .footer {
                text-align: center;
                color: #666;
                margin-top: 30px;
                padding-top: 20px;
                border-top: 2px solid #eee;
            }
            .status {
                display: inline-block;
                width: 10px;
                height: 10px;
                background: #4caf50;
                border-radius: 50%;
                margin-right: 8px;
                animation: pulse 2s infinite;
            }
            @keyframes pulse {
                0%, 100% { opacity: 1; }
                50% { opacity: 0.5; }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Sistema de Gestión</h1>
            <p class="subtitle">Selecciona la API con la que deseas trabajar</p>
            
            <div class="api-cards">
                <div class="api-card">
                    <h2>👥 API de Clientes</h2>
                    <p><span class="status"></span>Puerto 8005 - Activo</p>
                    <div class="links">
                        <a href="http://localhost:8005" class="api-link" target="_blank">
                            <span>� Interfaz Web</span>
                            <span class="badge">CRUD</span>
                        </a>
                        <a href="http://localhost:8005/docs" class="api-link" target="_blank">
                            <span>📚 Documentación</span>
                            <span class="badge">Swagger</span>
                        </a>
                        <a href="http://localhost:8005/api/v1/clientes/" class="api-link" target="_blank">
                            <span>📋 Ver Clientes</span>
                            <span class="badge">API</span>
                        </a>
                        <a href="http://localhost:8005/health" class="api-link" target="_blank">
                            <span>💚 Health Check</span>
                            <span class="badge">Status</span>
                        </a>
                    </div>
                </div>
                
                <div class="api-card">
                    <h2>🚗 API de Vehículos</h2>
                    <p><span class="status"></span>Puerto 8006 - Activo</p>
                    <div class="links">
                        <a href="http://localhost:8006" class="api-link" target="_blank">
                            <span>� Interfaz Web</span>
                            <span class="badge">CRUD</span>
                        </a>
                        <a href="http://localhost:8006/docs" class="api-link" target="_blank">
                            <span>📚 Documentación</span>
                            <span class="badge">Swagger</span>
                        </a>
                        <a href="http://localhost:8006/api/v1/vehiculos/" class="api-link" target="_blank">
                            <span>📋 Ver Vehículos</span>
                            <span class="badge">API</span>
                        </a>
                        <a href="http://localhost:8006/health" class="api-link" target="_blank">
                            <span>💚 Health Check</span>
                            <span class="badge">Status</span>
                        </a>
                    </div>
                </div>
            </div>
            
            <div class="footer">
                <p><strong>Arquitectura:</strong> Hexagonal / Clean Architecture</p>
                <p><strong>Framework:</strong> FastAPI | <strong>Almacenamiento:</strong> In-Memory</p>
                <p style="margin-top: 10px; color: #999;">© 2026 Sistema de Gestión</p>
            </div>
        </div>
    </body>
    </html>
    """
    return html_content


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
