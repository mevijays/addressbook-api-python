"""
Address API Routes
"""
from typing import List, Optional
from datetime import datetime

from fastapi import APIRouter, HTTPException, Query, Path, status
from fastapi.responses import JSONResponse

from app.models import Address, AddressRequest, ErrorResponse
from app.service import AddressService, ResourceNotFoundError
from app.repository import address_repository


router = APIRouter()
service = AddressService(address_repository)


def create_error_response(status_code: int, error: str, message: str) -> JSONResponse:
    """Create a standardized error response"""
    return JSONResponse(
        status_code=status_code,
        content={
            "timestamp": datetime.now().isoformat(),
            "status": status_code,
            "error": error,
            "message": message
        }
    )


@router.post(
    "",
    response_model=Address,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new address",
    description="Creates a new user address entry",
    responses={
        201: {"description": "Address created successfully"},
        400: {"model": ErrorResponse, "description": "Validation error"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def create_address(request: AddressRequest):
    """Create a new address"""
    try:
        return service.create(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "",
    response_model=List[Address],
    summary="Get all addresses",
    description="Retrieves all user addresses",
    responses={
        200: {"description": "List of addresses"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def get_all_addresses():
    """Get all addresses"""
    return service.get_all()


@router.get(
    "/search",
    response_model=List[Address],
    summary="Search addresses",
    description="Searches addresses by keyword across all fields",
    responses={
        200: {"description": "List of matching addresses"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def search_addresses(
    q: Optional[str] = Query(None, description="Search keyword")
):
    """Search addresses by keyword"""
    return service.search(q)


@router.get(
    "/search/name",
    response_model=List[Address],
    summary="Search by name",
    description="Searches addresses by name",
    responses={
        200: {"description": "List of matching addresses"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def search_by_name(
    name: str = Query(..., description="Name to search")
):
    """Search addresses by name"""
    return service.find_by_name(name)


@router.get(
    "/search/city",
    response_model=List[Address],
    summary="Search by city",
    description="Searches addresses by city",
    responses={
        200: {"description": "List of matching addresses"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def search_by_city(
    city: str = Query(..., description="City to search")
):
    """Search addresses by city"""
    return service.find_by_city(city)


@router.get(
    "/{id}",
    response_model=Address,
    summary="Get address by ID",
    description="Retrieves a user address by its ID",
    responses={
        200: {"description": "Address found"},
        404: {"model": ErrorResponse, "description": "Address not found"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def get_address(
    id: int = Path(..., description="Address ID", ge=1)
):
    """Get address by ID"""
    try:
        return service.get_by_id(id)
    except ResourceNotFoundError as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.put(
    "/{id}",
    response_model=Address,
    summary="Update address",
    description="Updates an existing user address",
    responses={
        200: {"description": "Address updated successfully"},
        400: {"model": ErrorResponse, "description": "Validation error"},
        404: {"model": ErrorResponse, "description": "Address not found"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def update_address(
    request: AddressRequest,
    id: int = Path(..., description="Address ID", ge=1)
):
    """Update address by ID"""
    try:
        return service.update(id, request)
    except ResourceNotFoundError as e:
        raise HTTPException(status_code=404, detail=e.message)


@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete address",
    description="Deletes a user address",
    responses={
        204: {"description": "Address deleted successfully"},
        404: {"model": ErrorResponse, "description": "Address not found"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    }
)
async def delete_address(
    id: int = Path(..., description="Address ID", ge=1)
):
    """Delete address by ID"""
    try:
        service.delete(id)
    except ResourceNotFoundError as e:
        raise HTTPException(status_code=404, detail=e.message)
