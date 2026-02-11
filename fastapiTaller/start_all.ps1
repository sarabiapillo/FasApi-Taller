# Script para iniciar todas las APIs simultáneamente
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "  Sistema de Gestión - Iniciando todas las APIs  " -ForegroundColor Cyan
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host ""

$env:PYTHONPATH = "$PWD"

# Función para iniciar una API en un nuevo proceso
function Start-API {
    param (
        [string]$Name,
        [string]$Module,
        [int]$Port,
        [string]$Color
    )
    
    Write-Host "Iniciando $Name en puerto $Port..." -ForegroundColor $Color
    
    Start-Process powershell -ArgumentList "-NoExit", "-Command", @"
        `$Host.UI.RawUI.WindowTitle = '$Name - Puerto $Port'
        `$env:PYTHONPATH = '$PWD'
        Write-Host '========================================' -ForegroundColor $Color
        Write-Host '  $Name' -ForegroundColor $Color
        Write-Host '  Puerto: $Port' -ForegroundColor $Color
        Write-Host '========================================' -ForegroundColor $Color
        Write-Host ''
        python -m uvicorn $Module --host 0.0.0.0 --port $Port --reload
"@
}

# Iniciar cada API en una ventana separada
Start-API -Name "MENÚ PRINCIPAL" -Module "infrastructure.api.main_menu:app" -Port 8000 -Color "Cyan"
Start-Sleep -Seconds 2

Start-API -Name "API CLIENTES" -Module "infrastructure.api.main_clientes:app" -Port 8005 -Color "Green"
Start-Sleep -Seconds 2

Start-API -Name "API VEHÍCULOS" -Module "infrastructure.api.main_vehiculos:app" -Port 8006 -Color "Yellow"

Write-Host ""
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "  Todas las APIs están iniciando...              " -ForegroundColor Cyan
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "URLs disponibles:" -ForegroundColor White
Write-Host "  - Menú Principal: http://localhost:8000" -ForegroundColor Cyan
Write-Host "  - API Clientes:   http://localhost:8005/docs" -ForegroundColor Green
Write-Host "  - API Vehículos:  http://localhost:8006/docs" -ForegroundColor Yellow
Write-Host ""
Write-Host "Presiona Ctrl+C para cerrar esta ventana" -ForegroundColor Gray
Write-Host "Las APIs seguirán ejecutándose en sus ventanas separadas" -ForegroundColor Gray
Write-Host ""

# Mantener la ventana abierta
Read-Host "Presiona Enter para cerrar esta ventana (las APIs seguirán ejecutándose)"
