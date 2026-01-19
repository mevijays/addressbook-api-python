"""
Unit tests for service layer
"""
import pytest
from unittest.mock import Mock, MagicMock

from app.service import AddressService, ResourceNotFoundError
from app.models import AddressRequest, Address
from datetime import datetime


@pytest.fixture
def mock_repo():
    """Create a mock repository"""
    return Mock()


@pytest.fixture
def service(mock_repo):
    """Create service with mock repository"""
    return AddressService(mock_repo)


@pytest.fixture
def sample_request():
    """Sample address request"""
    return AddressRequest(
        name="John Doe",
        email="john@example.com",
        city="New York"
    )


@pytest.fixture
def sample_address():
    """Sample address response"""
    return Address(
        id=1,
        name="John Doe",
        email="john@example.com",
        city="New York",
        phone=None,
        street=None,
        state=None,
        zip_code=None,
        country=None,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )


class TestResourceNotFoundError:
    """Tests for ResourceNotFoundError"""
    
    def test_error_message(self):
        """Test error message format"""
        error = ResourceNotFoundError("Address", 123)
        
        assert error.resource == "Address"
        assert error.id == 123
        assert "123" in error.message
        assert "Address" in error.message


class TestAddressService:
    """Tests for AddressService"""
    
    def test_create(self, service, mock_repo, sample_request, sample_address):
        """Test creating an address"""
        mock_repo.create.return_value = sample_address
        
        result = service.create(sample_request)
        
        mock_repo.create.assert_called_once_with(sample_request)
        assert result == sample_address
    
    def test_get_by_id(self, service, mock_repo, sample_address):
        """Test getting address by ID"""
        mock_repo.find_by_id.return_value = sample_address
        
        result = service.get_by_id(1)
        
        mock_repo.find_by_id.assert_called_once_with(1)
        assert result == sample_address
    
    def test_get_by_id_not_found(self, service, mock_repo):
        """Test getting non-existent address"""
        mock_repo.find_by_id.return_value = None
        
        with pytest.raises(ResourceNotFoundError) as exc_info:
            service.get_by_id(999)
        
        assert exc_info.value.id == 999
    
    def test_get_all(self, service, mock_repo, sample_address):
        """Test getting all addresses"""
        mock_repo.find_all.return_value = [sample_address]
        
        result = service.get_all()
        
        mock_repo.find_all.assert_called_once()
        assert len(result) == 1
    
    def test_update(self, service, mock_repo, sample_request, sample_address):
        """Test updating an address"""
        mock_repo.exists.return_value = True
        mock_repo.update.return_value = sample_address
        
        result = service.update(1, sample_request)
        
        mock_repo.exists.assert_called_once_with(1)
        mock_repo.update.assert_called_once_with(1, sample_request)
        assert result == sample_address
    
    def test_update_not_found(self, service, mock_repo, sample_request):
        """Test updating non-existent address"""
        mock_repo.exists.return_value = False
        
        with pytest.raises(ResourceNotFoundError):
            service.update(999, sample_request)
    
    def test_delete(self, service, mock_repo):
        """Test deleting an address"""
        mock_repo.exists.return_value = True
        mock_repo.delete.return_value = True
        
        service.delete(1)
        
        mock_repo.exists.assert_called_once_with(1)
        mock_repo.delete.assert_called_once_with(1)
    
    def test_delete_not_found(self, service, mock_repo):
        """Test deleting non-existent address"""
        mock_repo.exists.return_value = False
        
        with pytest.raises(ResourceNotFoundError):
            service.delete(999)
    
    def test_search(self, service, mock_repo, sample_address):
        """Test searching addresses"""
        mock_repo.search_by_keyword.return_value = [sample_address]
        
        result = service.search("John")
        
        mock_repo.search_by_keyword.assert_called_once_with("John")
        assert len(result) == 1
    
    def test_search_empty(self, service, mock_repo, sample_address):
        """Test search with empty keyword"""
        mock_repo.find_all.return_value = [sample_address]
        
        result = service.search("")
        
        mock_repo.find_all.assert_called_once()
    
    def test_search_whitespace(self, service, mock_repo, sample_address):
        """Test search with whitespace keyword"""
        mock_repo.find_all.return_value = [sample_address]
        
        result = service.search("   ")
        
        mock_repo.find_all.assert_called_once()
    
    def test_find_by_name(self, service, mock_repo, sample_address):
        """Test finding by name"""
        mock_repo.find_by_name_containing.return_value = [sample_address]
        
        result = service.find_by_name("John")
        
        mock_repo.find_by_name_containing.assert_called_once_with("John")
    
    def test_find_by_city(self, service, mock_repo, sample_address):
        """Test finding by city"""
        mock_repo.find_by_city.return_value = [sample_address]
        
        result = service.find_by_city("New York")
        
        mock_repo.find_by_city.assert_called_once_with("New York")
