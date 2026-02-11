# Script para iniciar el menú principal
Write-Host "Iniciando Menu Principal en puerto 8000..." -ForegroundColor Green
$env:PYTHONPATH = "$PWD"
python -m uvicorn infrastructure.api.main_menu:app --host 0.0.0.0 --port 8000 --reload
