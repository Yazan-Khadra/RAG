# the base route module

from fastapi import FastAPI, APIRouter, Depends
from helpers.config import get_settings, Settings


import os

base_route = APIRouter()


@base_route.get("/health")
async def health_check(app_settings: Settings = Depends(get_settings)):
    """health check endpoint"""

    return {
        "status": "ok",
        "service": app_settings.APP_NAME,   
        "version": app_settings.APP_VERSION,
    }
