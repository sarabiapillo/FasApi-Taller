"""Endpoints para la API de Vehículos."""
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from infrastructure.api.v1.schemas_vehiculos import (
    VehiculoCreate,
    VehiculoUpdate,
    VehiculoResponse,
    MessageResponse
)
from application.services.vehiculo_service import VehiculoService
from infrastructure.adapters.database.vehiculo_repository import VehiculoRepositoryInMemory

router = APIRouter(prefix="/vehiculos", tags=["Vehículos"])

# Repositorio en memoria (singleton)
_vehiculo_repository = VehiculoRepositoryInMemory()


def get_vehiculo_service() -> VehiculoService:
    """Dependency para obtener el servicio de vehículos."""
    return VehiculoService(_vehiculo_repository)


@router.get("/", response_model=List[VehiculoResponse])
async def listar_vehiculos(
    marca: Optional[str] = Query(None, description="Filtrar por marca"),
    service: VehiculoService = Depends(get_vehiculo_service)
):
    """Lista todos los vehículos o filtra por marca."""
    if marca:
        vehiculos = service.buscar_por_marca(marca)
    else:
        vehiculos = service.listar_vehiculos()
    return vehiculos


@router.get("/{vehiculo_id}", response_model=VehiculoResponse)
async def obtener_vehiculo(
    vehiculo_id: str,
    service: VehiculoService = Depends(get_vehiculo_service)
):
    """Obtiene un vehículo por ID."""
    vehiculo = service.obtener_vehiculo(vehiculo_id)
    if not vehiculo:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return vehiculo


@router.post("/", response_model=VehiculoResponse, status_code=201)
async def crear_vehiculo(
    vehiculo_data: VehiculoCreate,
    service: VehiculoService = Depends(get_vehiculo_service)
):
    """Crea un nuevo vehículo."""
    try:
        vehiculo = service.crear_vehiculo(
            marca=vehiculo_data.marca,
            modelo=vehiculo_data.modelo,
            año=vehiculo_data.año,
            placa=vehiculo_data.placa,
            color=vehiculo_data.color,
            tipo=vehiculo_data.tipo,
            precio=vehiculo_data.precio
        )
        return vehiculo
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{vehiculo_id}", response_model=VehiculoResponse)
async def actualizar_vehiculo(
    vehiculo_id: str,
    vehiculo_data: VehiculoUpdate,
    service: VehiculoService = Depends(get_vehiculo_service)
):
    """Actualiza un vehículo existente."""
    try:
        vehiculo = service.actualizar_vehiculo(
            vehiculo_id=vehiculo_id,
            marca=vehiculo_data.marca,
            modelo=vehiculo_data.modelo,
            año=vehiculo_data.año,
            placa=vehiculo_data.placa,
            color=vehiculo_data.color,
            tipo=vehiculo_data.tipo,
            precio=vehiculo_data.precio
        )
        if not vehiculo:
            raise HTTPException(status_code=404, detail="Vehículo no encontrado")
        return vehiculo
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{vehiculo_id}", response_model=MessageResponse)
async def eliminar_vehiculo(
    vehiculo_id: str,
    service: VehiculoService = Depends(get_vehiculo_service)
):
    """Elimina un vehículo."""
    success = service.eliminar_vehiculo(vehiculo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return MessageResponse(message="Vehículo eliminado exitosamente")
