"""
In-Memory Address Repository
"""
from datetime import datetime
from threading import Lock
from typing import List, Optional

from app.models import Address, AddressRequest


class AddressRepository:
    """Thread-safe in-memory address repository"""
    
    def __init__(self):
        self._addresses: dict[int, Address] = {}
        self._next_id: int = 1
        self._lock = Lock()
    
    def create(self, request: AddressRequest) -> Address:
        """Create a new address"""
        with self._lock:
            now = datetime.now()
            address = Address(
                id=self._next_id,
                name=request.name,
                phone=request.phone,
                email=request.email,
                street=request.street,
                city=request.city,
                state=request.state,
                zip_code=request.zip_code,
                country=request.country,
                created_at=now,
                updated_at=now
            )
            self._addresses[self._next_id] = address
            self._next_id += 1
            return address
    
    def find_by_id(self, id: int) -> Optional[Address]:
        """Find address by ID"""
        with self._lock:
            return self._addresses.get(id)
    
    def find_all(self) -> List[Address]:
        """Get all addresses"""
        with self._lock:
            return list(self._addresses.values())
    
    def update(self, id: int, request: AddressRequest) -> Optional[Address]:
        """Update an existing address"""
        with self._lock:
            if id not in self._addresses:
                return None
            
            existing = self._addresses[id]
            updated = Address(
                id=id,
                name=request.name,
                phone=request.phone,
                email=request.email,
                street=request.street,
                city=request.city,
                state=request.state,
                zip_code=request.zip_code,
                country=request.country,
                created_at=existing.created_at,
                updated_at=datetime.now()
            )
            self._addresses[id] = updated
            return updated
    
    def delete(self, id: int) -> bool:
        """Delete an address by ID"""
        with self._lock:
            if id in self._addresses:
                del self._addresses[id]
                return True
            return False
    
    def exists(self, id: int) -> bool:
        """Check if address exists"""
        with self._lock:
            return id in self._addresses
    
    def search_by_keyword(self, keyword: str) -> List[Address]:
        """Search addresses by keyword across all fields"""
        if not keyword:
            return self.find_all()
        
        keyword_lower = keyword.lower()
        results = []
        
        with self._lock:
            for address in self._addresses.values():
                if self._matches_keyword(address, keyword_lower):
                    results.append(address)
        
        return results
    
    def _matches_keyword(self, address: Address, keyword: str) -> bool:
        """Check if address matches keyword"""
        searchable_fields = [
            address.name,
            address.phone,
            address.email,
            address.street,
            address.city,
            address.state,
            address.zip_code,
            address.country
        ]
        
        for field in searchable_fields:
            if field and keyword in field.lower():
                return True
        return False
    
    def find_by_name_containing(self, name: str) -> List[Address]:
        """Find addresses by name (case-insensitive)"""
        name_lower = name.lower()
        results = []
        
        with self._lock:
            for address in self._addresses.values():
                if name_lower in address.name.lower():
                    results.append(address)
        
        return results
    
    def find_by_city(self, city: str) -> List[Address]:
        """Find addresses by city (case-insensitive)"""
        city_lower = city.lower()
        results = []
        
        with self._lock:
            for address in self._addresses.values():
                if address.city and city_lower in address.city.lower():
                    results.append(address)
        
        return results
    
    def delete_all(self) -> None:
        """Delete all addresses (for testing)"""
        with self._lock:
            self._addresses.clear()
            self._next_id = 1


# Global repository instance
address_repository = AddressRepository()
