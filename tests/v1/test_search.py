# -*- coding: utf-8 -*-

from functools import partial
from unittest import mock

import pytest
from fastapi import status
from httpx import AsyncClient

from app.core.config import settings
from app.main import app


@pytest.mark.asyncio
async def test_search_returning_response_ok():
    with mock.patch('app.api.v1.endpoints.search.SearchSDKRepo') as mock_searchsdk_repo:
        mock_searchsdk_repo.return_value.search = mock.AsyncMock()
        mock_searchsdk_repo.return_value.search.return_value = [
            {
                "id": "ac3ad195e99544a9a8cfc34c65cd8b1f",
                "slug": "ac3ad195e99544a9a8cfc34c65cd8b1f",
                "title": "ac3ad195e99544a9a8cfc34c65cd8b1f",
                "summary": "This is a test",
                "icon": "text/plain",
                "layout": "",
                "thumbnail": "",
                "metadata": {
                    "metadata": {},
                    "language": "en",
                    "languages": [
                        "en"
                    ],
                    "status": "PROCESSED"
                },
                "usermetadata": {
                    "classifications": [
                        {
                            "labelset": "default",
                            "label": "n",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "u",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "c",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "l",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "i",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "a",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "-",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "c",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "o",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "d",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "e",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "-",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "t",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "e",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "s",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "t",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "i",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "n",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "g",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "",
                            "label": "",
                            "cancelled_by_user": False
                        },
                        {
                            "labelset": "default",
                            "label": "3",
                            "cancelled_by_user": False
                        }
                    ],
                    "relations": []
                },
                "computedmetadata": {
                    "field_classifications": []
                },
                "created": "2023-12-12T12:13:42.582818",
                "modified": "2023-12-12T12:13:42.582831",
                "last_seqid": 1966212,
                "last_account_seq": 209610,
                "queue": "shared",
                "origin": None,
                "extra": None,
                "relations": None,
                "data": None
            },
        ]
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.post(
                url='/api/v1/search/',
                json={
                    'query': 'Who was president of United States During WWII?'
                }
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_searchsdk_repo.call_count == 1
    assert mock_searchsdk_repo.return_value.search.await_count == 1
    assert response.json() == [
        {
            "id": "ac3ad195e99544a9a8cfc34c65cd8b1f",
            "slug": "ac3ad195e99544a9a8cfc34c65cd8b1f",
            "title": "ac3ad195e99544a9a8cfc34c65cd8b1f",
            "summary": "This is a test",
            "icon": "text/plain",
            "layout": "",
            "thumbnail": "",
            "metadata": {
                "metadata": {},
                "language": "en",
                "languages": [
                    "en"
                ],
                "status": "PROCESSED"
            },
            "usermetadata": {
                "classifications": [
                    {
                        "labelset": "default",
                        "label": "n",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "u",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "c",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "l",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "i",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "a",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "-",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "c",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "o",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "d",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "e",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "-",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "t",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "e",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "s",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "t",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "i",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "n",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "g",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "",
                        "label": "",
                        "cancelled_by_user": False
                    },
                    {
                        "labelset": "default",
                        "label": "3",
                        "cancelled_by_user": False
                    }
                ],
                "relations": []
            },
            "computedmetadata": {
                "field_classifications": []
            },
            "created": "2023-12-12T12:13:42.582818",
            "modified": "2023-12-12T12:13:42.582831",
            "last_seqid": 1966212,
            "last_account_seq": 209610,
            "queue": "shared",
            "origin": None,
            "extra": None,
            "relations": None,
            "data": None
        },
    ]


@pytest.mark.asyncio
async def test_search_nothing_found_ok():
    with mock.patch('app.api.v1.endpoints.search.SearchSDKRepo') as mock_searchsdk_repo:
        mock_searchsdk_repo.return_value.search = mock.AsyncMock()
        mock_searchsdk_repo.return_value.search.return_value = []
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.post(
                url='/api/v1/search/',
                json={
                    'query': 'This question does not have any sense'
                }
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_searchsdk_repo.call_count == 1
    assert mock_searchsdk_repo.return_value.search.await_count == 1
    assert response.json() == []


@pytest.mark.asyncio
async def test_search_wrong_payload_property_error():
    with mock.patch('app.api.v1.endpoints.search.SearchSDKRepo') as mock_searchsdk_repo:
        mock_searchsdk_repo.return_value.search = mock.AsyncMock()
        mock_searchsdk_repo.return_value.search.return_value = []
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.post(
                url='/api/v1/search/',
                json={
                    'quer': 'This question actually makes sense'
                }
            )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    assert mock_searchsdk_repo.call_count == 1
    assert mock_searchsdk_repo.return_value.search.await_count == 0
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'body',
                    'query'
                ],
                'msg': 'field required',
                'type': 'value_error.missing'
            }
        ]
    }


@pytest.mark.asyncio
async def test_search_empty_query_error():
    with mock.patch('app.api.v1.endpoints.search.SearchSDKRepo') as mock_searchsdk_repo:
        mock_searchsdk_repo.return_value.search = mock.AsyncMock()
        mock_searchsdk_repo.return_value.search.return_value = []
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.post(
                url='/api/v1/search/',
                json={
                    'query': ''
                }
            )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    assert mock_searchsdk_repo.call_count == 1
    assert mock_searchsdk_repo.return_value.search.await_count == 0
    assert response.json() == {
        'detail': [
            {
                'loc': [
                    'body',
                    'query'
                ],
                'msg': 'ensure this value has at least 1 characters',
                'type': 'value_error.any_str.min_length',
                'ctx': {
                    'limit_value': 1
                }
            }
        ]
    }


@pytest.mark.asyncio
async def test_method_not_allowed():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        for req in (
            partial(test_client.get),
            partial(test_client.put),
            partial(test_client.delete),
            partial(test_client.patch),
        ):
            response = await req(
                url='/api/v1/search/',
            )
            assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
