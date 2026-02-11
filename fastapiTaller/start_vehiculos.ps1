# Script para iniciar la API de Vehículos
Write-Host "Iniciando API de Vehículos en puerto 8006..." -ForegroundColor Green
$env:PYTHONPATH = "$PWD"
python -m uvicorn infrastructure.api.main_vehiculos:app --host 0.0.0.0 --port 8006 --reload
