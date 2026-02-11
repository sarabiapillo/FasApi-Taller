# Script simple para iniciar todas las APIs
Write-Host "Iniciando Sistema de Gestión..." -ForegroundColor Cyan
Write-Host ""

# Establecer PYTHONPATH
$env:PYTHONPATH = $PWD

# Iniciar Menú Principal
Write-Host "1. Iniciando Menú Principal (puerto 8000)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; `$env:PYTHONPATH='$PWD'; Write-Host 'MENÚ PRINCIPAL - Puerto 8000' -ForegroundColor Cyan; python -m uvicorn infrastructure.api.main_menu:app --host 0.0.0.0 --port 8000 --reload"

Start-Sleep -Seconds 3

# Iniciar API Clientes
Write-Host "2. Iniciando API Clientes (puerto 8005)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; `$env:PYTHONPATH='$PWD'; Write-Host 'API CLIENTES - Puerto 8005' -ForegroundColor Green; python -m uvicorn infrastructure.api.main_clientes:app --host 0.0.0.0 --port 8005 --reload"

Start-Sleep -Seconds 3

# Iniciar API Vehículos
Write-Host "3. Iniciando API Vehículos (puerto 8006)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; `$env:PYTHONPATH='$PWD'; Write-Host 'API VEHÍCULOS - Puerto 8006' -ForegroundColor Yellow; python -m uvicorn infrastructure.api.main_vehiculos:app --host 0.0.0.0 --port 8006 --reload"

Start-Sleep -Seconds 2

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  ✅ Todas las APIs han iniciado" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "URLs disponibles:" -ForegroundColor White
Write-Host "  🌐 Menú Principal:  http://localhost:8000" -ForegroundColor Cyan
Write-Host "  👥 API Clientes:    http://localhost:8005" -ForegroundColor Green
Write-Host "  🚗 API Vehículos:   http://localhost:8006" -ForegroundColor Yellow
Write-Host ""
Write-Host "Documentación Swagger:" -ForegroundColor White
Write-Host "  📚 Clientes:  http://localhost:8005/docs" -ForegroundColor Green
Write-Host "  📚 Vehículos: http://localhost:8006/docs" -ForegroundColor Yellow
Write-Host ""
Write-Host "Presiona cualquier tecla para cerrar..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
