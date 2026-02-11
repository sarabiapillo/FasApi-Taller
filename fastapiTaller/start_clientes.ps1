# Script para iniciar la API de Clientes
Write-Host "Iniciando API de Clientes en puerto 8005..." -ForegroundColor Green
$env:PYTHONPATH = "$PWD"
python -m uvicorn infrastructure.api.main_clientes:app --host 0.0.0.0 --port 8005 --reload
