# -*- coding: utf-8 -*-

from fastapi import APIRouter

from app.api.v1.endpoints import resource, search

v1_router = APIRouter()

v1_router.include_router(resource.router, prefix='/resource', tags=['resource'])
v1_router.include_router(search.router, prefix='/search', tags=['search'])
