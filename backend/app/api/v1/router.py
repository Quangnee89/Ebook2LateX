from fastapi import APIRouter

from app.api.v1.routes_documents import router as documents_router
from app.api.v1.routes_parse import router as parse_router

api_router = APIRouter()
api_router.include_router(parse_router, tags=["parse"])
api_router.include_router(documents_router, tags=["documents"])

