"""
Health Check Routes
"""
import platform
import sys
from datetime import datetime

from fastapi import APIRouter

from app.models import HealthResponse, InfoResponse
from app.config import settings


router = APIRouter()

# Application start time for uptime calculation
_start_time = datetime.now()


@router.get(
    "/actuator/health",
    response_model=HealthResponse,
    summary="Health check",
    description="Returns the health status of the application",
    responses={
        200: {"description": "Application is healthy"}
    }
)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="UP",
        components={
            "memory": {"status": "UP"},
            "diskSpace": {"status": "UP"}
        }
    )


@router.get(
    "/actuator/info",
    response_model=InfoResponse,
    summary="Application info",
    description="Returns information about the application",
    responses={
        200: {"description": "Application information"}
    }
)
async def app_info():
    """Application info endpoint"""
    uptime = datetime.now() - _start_time
    
    return InfoResponse(
        app={
            "name": settings.app_name,
            "version": settings.app_version,
            "description": "User Address Directory API"
        },
        runtime={
            "python_version": sys.version,
            "platform": platform.platform(),
            "uptime": str(uptime)
        }
    )
