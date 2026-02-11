"""Entidad de dominio para Cliente."""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Cliente:
    """Entidad Cliente."""
    
    id: str
    nombre: str
    apellido: str
    email: str
    telefono: str
    direccion: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validaciones post inicialización."""
        if not self.nombre:
            raise ValueError("El nombre es requerido")
        if not self.apellido:
            raise ValueError("El apellido es requerido")
        if not self.email:
            raise ValueError("El email es requerido")
        if not self.telefono:
            raise ValueError("El teléfono es requerido")
        
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
