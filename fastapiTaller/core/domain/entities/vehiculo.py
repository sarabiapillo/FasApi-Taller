"""Entidad de dominio para Vehículo."""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Vehiculo:
    """Entidad Vehículo."""
    
    id: str
    marca: str
    modelo: str
    año: int
    placa: str
    color: str
    tipo: str  # sedan, suv, camioneta, etc.
    precio: Optional[float] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validaciones post inicialización."""
        if not self.marca:
            raise ValueError("La marca es requerida")
        if not self.modelo:
            raise ValueError("El modelo es requerido")
        if not self.placa:
            raise ValueError("La placa es requerida")
        if self.año < 1900 or self.año > 2100:
            raise ValueError("Año inválido")
        
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
