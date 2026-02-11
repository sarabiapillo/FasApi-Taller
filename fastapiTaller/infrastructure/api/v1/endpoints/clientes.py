"""Endpoints para la API de Clientes."""
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from infrastructure.api.v1.schemas_clientes import (
    ClienteCreate,
    ClienteUpdate,
    ClienteResponse,
    MessageResponse
)
from application.services.cliente_service import ClienteService
from infrastructure.adapters.database.cliente_repository import ClienteRepositoryInMemory

router = APIRouter(prefix="/clientes", tags=["Clientes"])

# Repositorio en memoria (singleton)
_cliente_repository = ClienteRepositoryInMemory()


def get_cliente_service() -> ClienteService:
    """Dependency para obtener el servicio de clientes."""
    return ClienteService(_cliente_repository)


@router.get("/", response_model=List[ClienteResponse])
async def listar_clientes(
    service: ClienteService = Depends(get_cliente_service)
):
    """Lista todos los clientes."""
    clientes = service.listar_clientes()
    return clientes


@router.get("/{cliente_id}", response_model=ClienteResponse)
async def obtener_cliente(
    cliente_id: str,
    service: ClienteService = Depends(get_cliente_service)
):
    """Obtiene un cliente por ID."""
    cliente = service.obtener_cliente(cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente


@router.post("/", response_model=ClienteResponse, status_code=201)
async def crear_cliente(
    cliente_data: ClienteCreate,
    service: ClienteService = Depends(get_cliente_service)
):
    """Crea un nuevo cliente."""
    try:
        cliente = service.crear_cliente(
            nombre=cliente_data.nombre,
            apellido=cliente_data.apellido,
            email=cliente_data.email,
            telefono=cliente_data.telefono,
            direccion=cliente_data.direccion
        )
        return cliente
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{cliente_id}", response_model=ClienteResponse)
async def actualizar_cliente(
    cliente_id: str,
    cliente_data: ClienteUpdate,
    service: ClienteService = Depends(get_cliente_service)
):
    """Actualiza un cliente existente."""
    try:
        cliente = service.actualizar_cliente(
            cliente_id=cliente_id,
            nombre=cliente_data.nombre,
            apellido=cliente_data.apellido,
            email=cliente_data.email,
            telefono=cliente_data.telefono,
            direccion=cliente_data.direccion
        )
        if not cliente:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return cliente
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{cliente_id}", response_model=MessageResponse)
async def eliminar_cliente(
    cliente_id: str,
    service: ClienteService = Depends(get_cliente_service)
):
    """Elimina un cliente."""
    success = service.eliminar_cliente(cliente_id)
    if not success:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return MessageResponse(message="Cliente eliminado exitosamente")
