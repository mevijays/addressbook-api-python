"""
Unit tests for repository
"""
import pytest
from app.repository import AddressRepository
from app.models import AddressRequest


@pytest.fixture
def repo():
    """Create a fresh repository for each test"""
    return AddressRepository()


@pytest.fixture
def sample_request():
    """Sample address request"""
    return AddressRequest(
        name="John Doe",
        phone="1234567890",
        email="john@example.com",
        street="123 Main St",
        city="New York",
        state="NY",
        zip_code="10001",
        country="USA"
    )


class TestAddressRepository:
    """Tests for AddressRepository"""
    
    def test_create(self, repo, sample_request):
        """Test creating an address"""
        address = repo.create(sample_request)
        
        assert address.id == 1
        assert address.name == "John Doe"
        assert address.email == "john@example.com"
        assert address.created_at is not None
        assert address.updated_at is not None
    
    def test_create_multiple(self, repo, sample_request):
        """Test creating multiple addresses"""
        addr1 = repo.create(sample_request)
        addr2 = repo.create(sample_request)
        
        assert addr1.id == 1
        assert addr2.id == 2
    
    def test_find_by_id(self, repo, sample_request):
        """Test finding address by ID"""
        created = repo.create(sample_request)
        found = repo.find_by_id(created.id)
        
        assert found is not None
        assert found.id == created.id
        assert found.name == "John Doe"
    
    def test_find_by_id_not_found(self, repo):
        """Test finding non-existent address"""
        found = repo.find_by_id(999)
        assert found is None
    
    def test_find_all(self, repo, sample_request):
        """Test finding all addresses"""
        repo.create(sample_request)
        repo.create(sample_request)
        
        all_addresses = repo.find_all()
        assert len(all_addresses) == 2
    
    def test_find_all_empty(self, repo):
        """Test finding all when empty"""
        all_addresses = repo.find_all()
        assert len(all_addresses) == 0
    
    def test_update(self, repo, sample_request):
        """Test updating an address"""
        created = repo.create(sample_request)
        
        update_request = AddressRequest(
            name="Jane Doe",
            phone="9876543210",
            email="jane@example.com",
            city="Boston"
        )
        
        updated = repo.update(created.id, update_request)
        
        assert updated is not None
        assert updated.name == "Jane Doe"
        assert updated.city == "Boston"
        assert updated.created_at == created.created_at
    
    def test_update_not_found(self, repo, sample_request):
        """Test updating non-existent address"""
        updated = repo.update(999, sample_request)
        assert updated is None
    
    def test_delete(self, repo, sample_request):
        """Test deleting an address"""
        created = repo.create(sample_request)
        result = repo.delete(created.id)
        
        assert result is True
        assert repo.find_by_id(created.id) is None
    
    def test_delete_not_found(self, repo):
        """Test deleting non-existent address"""
        result = repo.delete(999)
        assert result is False
    
    def test_exists(self, repo, sample_request):
        """Test checking if address exists"""
        created = repo.create(sample_request)
        
        assert repo.exists(created.id) is True
        assert repo.exists(999) is False
    
    def test_search_by_keyword(self, repo):
        """Test searching by keyword"""
        repo.create(AddressRequest(name="John Smith", city="New York"))
        repo.create(AddressRequest(name="Jane Doe", city="Los Angeles"))
        
        results = repo.search_by_keyword("John")
        assert len(results) == 1
        assert results[0].name == "John Smith"
    
    def test_search_by_keyword_case_insensitive(self, repo):
        """Test case-insensitive search"""
        repo.create(AddressRequest(name="John Smith"))
        
        results = repo.search_by_keyword("john")
        assert len(results) == 1
    
    def test_search_by_keyword_empty(self, repo):
        """Test search with empty keyword returns all"""
        repo.create(AddressRequest(name="John"))
        repo.create(AddressRequest(name="Jane"))
        
        results = repo.search_by_keyword("")
        assert len(results) == 2
    
    def test_find_by_name_containing(self, repo):
        """Test finding by name"""
        repo.create(AddressRequest(name="John Smith"))
        repo.create(AddressRequest(name="John Doe"))
        repo.create(AddressRequest(name="Jane Doe"))
        
        results = repo.find_by_name_containing("John")
        assert len(results) == 2
    
    def test_find_by_city(self, repo):
        """Test finding by city"""
        repo.create(AddressRequest(name="John", city="New York"))
        repo.create(AddressRequest(name="Jane", city="New York"))
        repo.create(AddressRequest(name="Bob", city="Chicago"))
        
        results = repo.find_by_city("New York")
        assert len(results) == 2
    
    def test_delete_all(self, repo, sample_request):
        """Test deleting all addresses"""
        repo.create(sample_request)
        repo.create(sample_request)
        
        repo.delete_all()
        
        assert len(repo.find_all()) == 0
