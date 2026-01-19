"""
Address Service - Business Logic Layer
"""
from typing import List, Optional

from app.models import Address, AddressRequest
from app.repository import AddressRepository


class ResourceNotFoundError(Exception):
    """Exception raised when a resource is not found"""
    
    def __init__(self, resource: str, id: int):
        self.resource = resource
        self.id = id
        self.message = f"{resource} not found with id: {id}"
        super().__init__(self.message)


class AddressService:
    """Address service with business logic"""
    
    def __init__(self, repository: AddressRepository):
        self._repository = repository
    
    def create(self, request: AddressRequest) -> Address:
        """Create a new address"""
        return self._repository.create(request)
    
    def get_by_id(self, id: int) -> Address:
        """Get address by ID"""
        address = self._repository.find_by_id(id)
        if not address:
            raise ResourceNotFoundError("Address", id)
        return address
    
    def get_all(self) -> List[Address]:
        """Get all addresses"""
        return self._repository.find_all()
    
    def update(self, id: int, request: AddressRequest) -> Address:
        """Update an existing address"""
        if not self._repository.exists(id):
            raise ResourceNotFoundError("Address", id)
        
        address = self._repository.update(id, request)
        if not address:
            raise ResourceNotFoundError("Address", id)
        return address
    
    def delete(self, id: int) -> None:
        """Delete an address"""
        if not self._repository.exists(id):
            raise ResourceNotFoundError("Address", id)
        self._repository.delete(id)
    
    def search(self, keyword: Optional[str]) -> List[Address]:
        """Search addresses by keyword"""
        if not keyword or not keyword.strip():
            return self._repository.find_all()
        return self._repository.search_by_keyword(keyword.strip())
    
    def find_by_name(self, name: str) -> List[Address]:
        """Find addresses by name"""
        return self._repository.find_by_name_containing(name)
    
    def find_by_city(self, city: str) -> List[Address]:
        """Find addresses by city"""
        return self._repository.find_by_city(city)
