"""Repositorio en memoria para Clientes."""
from typing import Dict, List, Optional
from core.domain.entities.cliente import Cliente
from datetime import datetime
import uuid


class ClienteRepositoryInMemory:
    """Repositorio en memoria para gestionar clientes."""
    
    def __init__(self):
        """Inicializa el repositorio con almacenamiento en memoria."""
        self._clientes: Dict[str, Cliente] = {}
    
    def create(self, cliente: Cliente) -> Cliente:
        """Crea un nuevo cliente."""
        if not cliente.id:
            cliente.id = str(uuid.uuid4())
        cliente.created_at = datetime.now()
        cliente.updated_at = datetime.now()
        self._clientes[cliente.id] = cliente
        return cliente
    
    def get_by_id(self, cliente_id: str) -> Optional[Cliente]:
        """Obtiene un cliente por su ID."""
        return self._clientes.get(cliente_id)
    
    def get_all(self) -> List[Cliente]:
        """Obtiene todos los clientes."""
        return list(self._clientes.values())
    
    def update(self, cliente_id: str, cliente: Cliente) -> Optional[Cliente]:
        """Actualiza un cliente existente."""
        if cliente_id not in self._clientes:
            return None
        cliente.id = cliente_id
        cliente.updated_at = datetime.now()
        self._clientes[cliente_id] = cliente
        return cliente
    
    def delete(self, cliente_id: str) -> bool:
        """Elimina un cliente."""
        if cliente_id in self._clientes:
            del self._clientes[cliente_id]
            return True
        return False
    
    def find_by_email(self, email: str) -> Optional[Cliente]:
        """Busca un cliente por email."""
        for cliente in self._clientes.values():
            if cliente.email == email:
                return cliente
        return None
