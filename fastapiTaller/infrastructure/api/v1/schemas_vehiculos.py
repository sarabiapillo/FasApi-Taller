"""Schemas para la API de Vehículos."""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class VehiculoBase(BaseModel):
    """Schema base para Vehículo."""
    marca: str
    modelo: str
    año: int
    placa: str
    color: str
    tipo: str
    precio: Optional[float] = None


class VehiculoCreate(VehiculoBase):
    """Schema para crear un Vehículo."""
    pass


class VehiculoUpdate(VehiculoBase):
    """Schema para actualizar un Vehículo."""
    pass


class VehiculoResponse(VehiculoBase):
    """Schema de respuesta para Vehículo."""
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    """Schema para mensajes de respuesta."""
    message: str
