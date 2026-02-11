"""Servicio de aplicación para Vehículos."""
from typing import List, Optional
from core.domain.entities.vehiculo import Vehiculo
from infrastructure.adapters.database.vehiculo_repository import VehiculoRepositoryInMemory
import uuid


class VehiculoService:
    """Servicio para gestionar la lógica de negocio de vehículos."""
    
    def __init__(self, repository: VehiculoRepositoryInMemory):
        """Inicializa el servicio con el repositorio."""
        self.repository = repository
    
    def crear_vehiculo(
        self,
        marca: str,
        modelo: str,
        año: int,
        placa: str,
        color: str,
        tipo: str,
        precio: Optional[float] = None
    ) -> Vehiculo:
        """Crea un nuevo vehículo."""
        # Verificar si la placa ya existe
        vehiculo_existente = self.repository.find_by_placa(placa)
        if vehiculo_existente:
            raise ValueError(f"Ya existe un vehículo con la placa {placa}")
        
        vehiculo = Vehiculo(
            id=str(uuid.uuid4()),
            marca=marca,
            modelo=modelo,
            año=año,
            placa=placa,
            color=color,
            tipo=tipo,
            precio=precio
        )
        return self.repository.create(vehiculo)
    
    def obtener_vehiculo(self, vehiculo_id: str) -> Optional[Vehiculo]:
        """Obtiene un vehículo por su ID."""
        return self.repository.get_by_id(vehiculo_id)
    
    def listar_vehiculos(self) -> List[Vehiculo]:
        """Lista todos los vehículos."""
        return self.repository.get_all()
    
    def actualizar_vehiculo(
        self,
        vehiculo_id: str,
        marca: str,
        modelo: str,
        año: int,
        placa: str,
        color: str,
        tipo: str,
        precio: Optional[float] = None
    ) -> Optional[Vehiculo]:
        """Actualiza un vehículo existente."""
        vehiculo_existente = self.repository.get_by_id(vehiculo_id)
        if not vehiculo_existente:
            return None
        
        # Verificar si la nueva placa ya pertenece a otro vehículo
        otro_vehiculo = self.repository.find_by_placa(placa)
        if otro_vehiculo and otro_vehiculo.id != vehiculo_id:
            raise ValueError(f"La placa {placa} ya está en uso por otro vehículo")
        
        vehiculo_actualizado = Vehiculo(
            id=vehiculo_id,
            marca=marca,
            modelo=modelo,
            año=año,
            placa=placa,
            color=color,
            tipo=tipo,
            precio=precio,
            created_at=vehiculo_existente.created_at
        )
        return self.repository.update(vehiculo_id, vehiculo_actualizado)
    
    def eliminar_vehiculo(self, vehiculo_id: str) -> bool:
        """Elimina un vehículo."""
        return self.repository.delete(vehiculo_id)
    
    def buscar_por_marca(self, marca: str) -> List[Vehiculo]:
        """Busca vehículos por marca."""
        return self.repository.find_by_marca(marca)
