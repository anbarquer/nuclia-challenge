# -*- coding: utf-8 -*-

from contextlib import asynccontextmanager, contextmanager
from typing import ContextManager

from fastapi import status
from nucliadb_sdk.client import NucliaDBClient
from nucliadb_sdk.knowledgebox import KnowledgeBox
from nucliadb_sdk.utils import get_or_create

from app.core.config import settings
from app.core.exception import ErrorException, TaskErrorException


@asynccontextmanager
async def async_nuclia_client_ctx(
) -> ContextManager[NucliaDBClient]:
    try:
        nuclia_kb = get_or_create(
            slug=settings.NUCLIADB_KB_DEFAULT_NAME,
            nucliadb_base_url=settings.NUCLIADB_BASE_URL,
        )

        nuclia_client = NucliaDBClient(
            url=f'{settings.NUCLIADB_BASE_URL}/api/v1/kb/{nuclia_kb.id}',
            environment=settings.NUCLIADB_ENV
        )

        yield nuclia_client

    except Exception as exc:
        raise ErrorException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=[
                {
                    'loc': [
                        'client',
                    ],
                    'msg': f'There was an error on database client service: {str(exc)}',
                    'type': 'error',
                }
            ]
        )


@asynccontextmanager
async def async_nuclia_kb_ctx(
) -> ContextManager[KnowledgeBox]:
    try:
        nuclia_kb = get_or_create(
            slug=settings.NUCLIADB_KB_DEFAULT_NAME,
            nucliadb_base_url=settings.NUCLIADB_BASE_URL,
        )

        yield nuclia_kb

    except Exception as exc:
        raise ErrorException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=[
                {
                    'loc': [
                        'kb',
                    ],
                    'msg': f'There was an error on knowledge box service: {str(exc)}',
                    'type': 'error',
                }
            ]
        )


@contextmanager
def nuclia_client_ctx(
) -> ContextManager[NucliaDBClient]:
    try:
        nuclia_kb = get_or_create(
            slug=settings.NUCLIADB_KB_DEFAULT_NAME,
            nucliadb_base_url=settings.NUCLIADB_BASE_URL,
        )

        nuclia_client = NucliaDBClient(
            url=f'{settings.NUCLIADB_BASE_URL}/api/v1/kb/{nuclia_kb.id}',
            environment=settings.NUCLIADB_ENV
        )

        yield nuclia_client

    except Exception as exc:
        raise TaskErrorException(
            detail=[
                {
                    'loc': [
                        'client',
                    ],
                    'msg': f'There was an error on database client service: {str(exc)}',
                    'type': 'error',
                }
            ]
        )


@contextmanager
def nuclia_kb_ctx(
) -> ContextManager[KnowledgeBox]:
    try:
        nuclia_kb = get_or_create(
            slug=settings.NUCLIADB_KB_DEFAULT_NAME,
            nucliadb_base_url=settings.NUCLIADB_BASE_URL,
        )
        yield nuclia_kb

    except Exception as exc:
        raise TaskErrorException(
            detail=[
                {
                    'loc': [
                        'kb',
                    ],
                    'msg': f'There was an error on knowledge box service: {str(exc)}',
                    'type': 'error',
                }
            ]
        )
