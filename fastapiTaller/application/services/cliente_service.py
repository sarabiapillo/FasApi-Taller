"""Servicio de aplicación para Clientes."""
from typing import List, Optional
from core.domain.entities.cliente import Cliente
from infrastructure.adapters.database.cliente_repository import ClienteRepositoryInMemory
import uuid


class ClienteService:
    """Servicio para gestionar la lógica de negocio de clientes."""
    
    def __init__(self, repository: ClienteRepositoryInMemory):
        """Inicializa el servicio con el repositorio."""
        self.repository = repository
    
    def crear_cliente(
        self,
        nombre: str,
        apellido: str,
        email: str,
        telefono: str,
        direccion: Optional[str] = None
    ) -> Cliente:
        """Crea un nuevo cliente."""
        # Verificar si el email ya existe
        cliente_existente = self.repository.find_by_email(email)
        if cliente_existente:
            raise ValueError(f"Ya existe un cliente con el email {email}")
        
        cliente = Cliente(
            id=str(uuid.uuid4()),
            nombre=nombre,
            apellido=apellido,
            email=email,
            telefono=telefono,
            direccion=direccion
        )
        return self.repository.create(cliente)
    
    def obtener_cliente(self, cliente_id: str) -> Optional[Cliente]:
        """Obtiene un cliente por su ID."""
        return self.repository.get_by_id(cliente_id)
    
    def listar_clientes(self) -> List[Cliente]:
        """Lista todos los clientes."""
        return self.repository.get_all()
    
    def actualizar_cliente(
        self,
        cliente_id: str,
        nombre: str,
        apellido: str,
        email: str,
        telefono: str,
        direccion: Optional[str] = None
    ) -> Optional[Cliente]:
        """Actualiza un cliente existente."""
        cliente_existente = self.repository.get_by_id(cliente_id)
        if not cliente_existente:
            return None
        
        # Verificar si el nuevo email ya pertenece a otro cliente
        otro_cliente = self.repository.find_by_email(email)
        if otro_cliente and otro_cliente.id != cliente_id:
            raise ValueError(f"El email {email} ya está en uso por otro cliente")
        
        cliente_actualizado = Cliente(
            id=cliente_id,
            nombre=nombre,
            apellido=apellido,
            email=email,
            telefono=telefono,
            direccion=direccion,
            created_at=cliente_existente.created_at
        )
        return self.repository.update(cliente_id, cliente_actualizado)
    
    def eliminar_cliente(self, cliente_id: str) -> bool:
        """Elimina un cliente."""
        return self.repository.delete(cliente_id)
