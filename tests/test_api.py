"""
Integration and E2E tests for API endpoints
"""
import pytest
from fastapi.testclient import TestClient

from main import app
from app.repository import address_repository


@pytest.fixture(autouse=True)
def reset_repository():
    """Reset repository before each test"""
    address_repository.delete_all()
    yield
    address_repository.delete_all()


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


@pytest.fixture
def sample_address():
    """Sample address data"""
    return {
        "name": "John Doe",
        "phone": "1234567890",
        "email": "john@example.com",
        "street": "123 Main St",
        "city": "New York",
        "state": "NY",
        "zip_code": "10001",
        "country": "USA"
    }


class TestHealthEndpoints:
    """Tests for health endpoints"""
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/actuator/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "UP"
    
    def test_info(self, client):
        """Test info endpoint"""
        response = client.get("/actuator/info")
        
        assert response.status_code == 200
        data = response.json()
        assert data["app"]["name"] == "addressbook-api"
        assert "python_version" in data["runtime"]


class TestAddressEndpoints:
    """Tests for address API endpoints"""
    
    def test_create_address(self, client, sample_address):
        """Test creating an address"""
        response = client.post("/api/addresses", json=sample_address)
        
        assert response.status_code == 201
        data = response.json()
        assert data["id"] == 1
        assert data["name"] == "John Doe"
        assert data["created_at"] is not None
    
    def test_create_address_validation_error(self, client):
        """Test validation error on create"""
        response = client.post("/api/addresses", json={})
        
        assert response.status_code == 422
    
    def test_create_invalid_email(self, client):
        """Test invalid email validation"""
        response = client.post("/api/addresses", json={
            "name": "John Doe",
            "email": "not-an-email"
        })
        
        assert response.status_code == 422
    
    def test_get_all_addresses(self, client, sample_address):
        """Test getting all addresses"""
        client.post("/api/addresses", json=sample_address)
        client.post("/api/addresses", json=sample_address)
        
        response = client.get("/api/addresses")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_get_all_empty(self, client):
        """Test getting all when empty"""
        response = client.get("/api/addresses")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 0
    
    def test_get_address_by_id(self, client, sample_address):
        """Test getting address by ID"""
        create_response = client.post("/api/addresses", json=sample_address)
        address_id = create_response.json()["id"]
        
        response = client.get(f"/api/addresses/{address_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "John Doe"
    
    def test_get_address_not_found(self, client):
        """Test getting non-existent address"""
        response = client.get("/api/addresses/999")
        
        assert response.status_code == 404
    
    def test_update_address(self, client, sample_address):
        """Test updating an address"""
        create_response = client.post("/api/addresses", json=sample_address)
        address_id = create_response.json()["id"]
        
        update_data = {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "city": "Boston"
        }
        
        response = client.put(f"/api/addresses/{address_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Jane Doe"
        assert data["city"] == "Boston"
    
    def test_update_address_not_found(self, client):
        """Test updating non-existent address"""
        response = client.put("/api/addresses/999", json={"name": "Test"})
        
        assert response.status_code == 404
    
    def test_delete_address(self, client, sample_address):
        """Test deleting an address"""
        create_response = client.post("/api/addresses", json=sample_address)
        address_id = create_response.json()["id"]
        
        response = client.delete(f"/api/addresses/{address_id}")
        
        assert response.status_code == 204
        
        # Verify deleted
        get_response = client.get(f"/api/addresses/{address_id}")
        assert get_response.status_code == 404
    
    def test_delete_address_not_found(self, client):
        """Test deleting non-existent address"""
        response = client.delete("/api/addresses/999")
        
        assert response.status_code == 404
    
    def test_search_addresses(self, client):
        """Test searching addresses"""
        client.post("/api/addresses", json={"name": "John Smith", "city": "New York"})
        client.post("/api/addresses", json={"name": "Jane Doe", "city": "Los Angeles"})
        
        response = client.get("/api/addresses/search?q=John")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["name"] == "John Smith"
    
    def test_search_empty_returns_all(self, client):
        """Test search with empty keyword returns all"""
        client.post("/api/addresses", json={"name": "John"})
        client.post("/api/addresses", json={"name": "Jane"})
        
        response = client.get("/api/addresses/search?q=")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_search_by_name(self, client):
        """Test searching by name"""
        client.post("/api/addresses", json={"name": "John Smith"})
        client.post("/api/addresses", json={"name": "John Doe"})
        client.post("/api/addresses", json={"name": "Jane Doe"})
        
        response = client.get("/api/addresses/search/name?name=John")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_search_by_city(self, client):
        """Test searching by city"""
        client.post("/api/addresses", json={"name": "John", "city": "New York"})
        client.post("/api/addresses", json={"name": "Jane", "city": "New York"})
        client.post("/api/addresses", json={"name": "Bob", "city": "Chicago"})
        
        response = client.get("/api/addresses/search/city?city=New%20York")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2


class TestE2EWorkflow:
    """End-to-end workflow tests"""
    
    def test_complete_crud_workflow(self, client):
        """Test complete CRUD workflow"""
        # 1. Verify health
        health_response = client.get("/actuator/health")
        assert health_response.status_code == 200
        
        # 2. Create
        create_response = client.post("/api/addresses", json={
            "name": "E2E Test User",
            "email": "e2e@test.com",
            "city": "Test City"
        })
        assert create_response.status_code == 201
        address_id = create_response.json()["id"]
        
        # 3. Read
        get_response = client.get(f"/api/addresses/{address_id}")
        assert get_response.status_code == 200
        assert get_response.json()["name"] == "E2E Test User"
        
        # 4. Update
        update_response = client.put(f"/api/addresses/{address_id}", json={
            "name": "Updated User",
            "email": "updated@test.com",
            "city": "Updated City"
        })
        assert update_response.status_code == 200
        assert update_response.json()["name"] == "Updated User"
        
        # 5. Delete
        delete_response = client.delete(f"/api/addresses/{address_id}")
        assert delete_response.status_code == 204
        
        # 6. Verify deleted
        verify_response = client.get(f"/api/addresses/{address_id}")
        assert verify_response.status_code == 404
    
    def test_search_workflow(self, client):
        """Test search workflow"""
        # Create test data
        addresses = [
            {"name": "Alice Smith", "email": "alice@test.com", "city": "New York"},
            {"name": "Bob Johnson", "email": "bob@test.com", "city": "Los Angeles"},
            {"name": "Alice Brown", "email": "aliceb@test.com", "city": "New York"},
            {"name": "Charlie Davis", "email": "charlie@test.com", "city": "Chicago"}
        ]
        
        for addr in addresses:
            response = client.post("/api/addresses", json=addr)
            assert response.status_code == 201
        
        # Test get all
        all_response = client.get("/api/addresses")
        assert len(all_response.json()) == 4
        
        # Test keyword search
        search_response = client.get("/api/addresses/search?q=Alice")
        assert len(search_response.json()) == 2
        
        # Test name search
        name_response = client.get("/api/addresses/search/name?name=Johnson")
        assert len(name_response.json()) == 1
        
        # Test city search
        city_response = client.get("/api/addresses/search/city?city=New%20York")
        assert len(city_response.json()) == 2
