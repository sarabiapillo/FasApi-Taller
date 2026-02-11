@echo off
echo ================================================
echo   Sistema de Gestion - Iniciando todas las APIs
echo ================================================
echo.

cd /d "%~dp0"

echo Iniciando Menu Principal (puerto 8000)...
start "Menu Principal" cmd /k "set PYTHONPATH=%CD% && python -m uvicorn infrastructure.api.main_menu:app --host 0.0.0.0 --port 8000 --reload"

timeout /t 3 /nobreak >nul

echo Iniciando API Clientes (puerto 8005)...
start "API Clientes" cmd /k "set PYTHONPATH=%CD% && python -m uvicorn infrastructure.api.main_clientes:app --host 0.0.0.0 --port 8005 --reload"

timeout /t 3 /nobreak >nul

echo Iniciando API Vehiculos (puerto 8006)...
start "API Vehiculos" cmd /k "set PYTHONPATH=%CD% && python -m uvicorn infrastructure.api.main_vehiculos:app --host 0.0.0.0 --port 8006 --reload"

echo.
echo ============================================
echo   Todas las APIs han iniciado
echo ============================================
echo.
echo URLs disponibles:
echo   Menu Principal:  http://localhost:8000
echo   API Clientes:    http://localhost:8005
echo   API Vehiculos:   http://localhost:8006
echo.
echo Documentacion Swagger:
echo   Clientes:  http://localhost:8005/docs
echo   Vehiculos: http://localhost:8006/docs
echo.
pause
