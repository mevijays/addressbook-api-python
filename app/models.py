"""
Pydantic Models for Address API
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, EmailStr, ConfigDict


class AddressRequest(BaseModel):
    """Request model for creating/updating an address"""
    
    name: str = Field(..., min_length=1, max_length=100, description="Name of the person")
    phone: Optional[str] = Field(None, max_length=20, description="Phone number")
    email: Optional[EmailStr] = Field(None, max_length=100, description="Email address")
    street: Optional[str] = Field(None, max_length=200, description="Street address")
    city: Optional[str] = Field(None, max_length=100, description="City")
    state: Optional[str] = Field(None, max_length=50, description="State/Province")
    zip_code: Optional[str] = Field(None, max_length=20, description="ZIP/Postal code")
    country: Optional[str] = Field(None, max_length=100, description="Country")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "John Doe",
                "phone": "1234567890",
                "email": "john@example.com",
                "street": "123 Main St",
                "city": "New York",
                "state": "NY",
                "zip_code": "10001",
                "country": "USA"
            }
        }
    )


class Address(BaseModel):
    """Response model for an address"""
    
    id: int = Field(..., description="Unique identifier")
    name: str = Field(..., description="Name of the person")
    phone: Optional[str] = Field(None, description="Phone number")
    email: Optional[str] = Field(None, description="Email address")
    street: Optional[str] = Field(None, description="Street address")
    city: Optional[str] = Field(None, description="City")
    state: Optional[str] = Field(None, description="State/Province")
    zip_code: Optional[str] = Field(None, description="ZIP/Postal code")
    country: Optional[str] = Field(None, description="Country")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "name": "John Doe",
                "phone": "1234567890",
                "email": "john@example.com",
                "street": "123 Main St",
                "city": "New York",
                "state": "NY",
                "zip_code": "10001",
                "country": "USA",
                "created_at": "2024-01-01T00:00:00",
                "updated_at": "2024-01-01T00:00:00"
            }
        }
    )


class ErrorResponse(BaseModel):
    """Error response model"""
    
    timestamp: str = Field(..., description="Error timestamp")
    status: int = Field(..., description="HTTP status code")
    error: str = Field(..., description="Error type")
    message: Optional[str] = Field(None, description="Error message")
    errors: Optional[dict] = Field(None, description="Validation errors")


class HealthResponse(BaseModel):
    """Health check response"""
    
    status: str = Field(..., description="Health status")
    components: Optional[dict] = Field(None, description="Component health details")


class InfoResponse(BaseModel):
    """Application info response"""
    
    app: dict = Field(..., description="Application information")
    runtime: dict = Field(..., description="Runtime information")
