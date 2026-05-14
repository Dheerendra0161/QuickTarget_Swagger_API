from fastapi import APIRouter
from app.api.routes import command_routes, auth_routes

api_router = APIRouter()

api_router.include_router(auth_routes.router)  # no prefix
api_router.include_router(command_routes.router, prefix="/api/HES")