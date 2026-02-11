"""Repositorio en memoria para Vehículos."""
from typing import Dict, List, Optional
from core.domain.entities.vehiculo import Vehiculo
from datetime import datetime
import uuid


class VehiculoRepositoryInMemory:
    """Repositorio en memoria para gestionar vehículos."""
    
    def __init__(self):
        """Inicializa el repositorio con almacenamiento en memoria."""
        self._vehiculos: Dict[str, Vehiculo] = {}
    
    def create(self, vehiculo: Vehiculo) -> Vehiculo:
        """Crea un nuevo vehículo."""
        if not vehiculo.id:
            vehiculo.id = str(uuid.uuid4())
        vehiculo.created_at = datetime.now()
        vehiculo.updated_at = datetime.now()
        self._vehiculos[vehiculo.id] = vehiculo
        return vehiculo
    
    def get_by_id(self, vehiculo_id: str) -> Optional[Vehiculo]:
        """Obtiene un vehículo por su ID."""
        return self._vehiculos.get(vehiculo_id)
    
    def get_all(self) -> List[Vehiculo]:
        """Obtiene todos los vehículos."""
        return list(self._vehiculos.values())
    
    def update(self, vehiculo_id: str, vehiculo: Vehiculo) -> Optional[Vehiculo]:
        """Actualiza un vehículo existente."""
        if vehiculo_id not in self._vehiculos:
            return None
        vehiculo.id = vehiculo_id
        vehiculo.updated_at = datetime.now()
        self._vehiculos[vehiculo_id] = vehiculo
        return vehiculo
    
    def delete(self, vehiculo_id: str) -> bool:
        """Elimina un vehículo."""
        if vehiculo_id in self._vehiculos:
            del self._vehiculos[vehiculo_id]
            return True
        return False
    
    def find_by_placa(self, placa: str) -> Optional[Vehiculo]:
        """Busca un vehículo por placa."""
        for vehiculo in self._vehiculos.values():
            if vehiculo.placa == placa:
                return vehiculo
        return None
    
    def find_by_marca(self, marca: str) -> List[Vehiculo]:
        """Busca vehículos por marca."""
        return [v for v in self._vehiculos.values() if v.marca.lower() == marca.lower()]
