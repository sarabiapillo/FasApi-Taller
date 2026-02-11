"""Schemas para la API de Clientes."""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class ClienteBase(BaseModel):
    """Schema base para Cliente."""
    nombre: str
    apellido: str
    email: EmailStr
    telefono: str
    direccion: Optional[str] = None


class ClienteCreate(ClienteBase):
    """Schema para crear un Cliente."""
    pass


class ClienteUpdate(ClienteBase):
    """Schema para actualizar un Cliente."""
    pass


class ClienteResponse(ClienteBase):
    """Schema de respuesta para Cliente."""
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    """Schema para mensajes de respuesta."""
    message: str
