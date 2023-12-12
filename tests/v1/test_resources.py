# -*- coding: utf-8 -*-

from functools import partial
from unittest import mock

import pytest
from fastapi import status
from httpx import AsyncClient, Response

from app.core.config import settings
from app.core.exception import ErrorException
from app.main import app


@pytest.mark.asyncio
async def test_get_all_resources_ok():
    with mock.patch('app.api.v1.endpoints.resource.ResourceSDKRepo') as mock_resourcesdk_repo:
        mock_resourcesdk_repo.return_value.get_all = mock.AsyncMock()
        mock_resourcesdk_repo.return_value.get_all.return_value = [
            {
                "id": "38f4563c86c24095a268dc41a9e44466",
                "slug": "38f4563c86c24095a268dc41a9e44466",
                "title": "38f4563c86c24095a268dc41a9e44466",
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
                            "label": "0",
                            "cancelled_by_user": False
                        }
                    ],
                    "relations": []
                },
                "computedmetadata": {
                    "field_classifications": []
                },
                "created": "2023-12-12T12:14:26.265884",
                "modified": "2023-12-12T12:14:26.265896",
                "last_seqid": 1966230,
                "last_account_seq": 209628,
                "queue": "shared",
                "origin": None,
                "extra": None,
                "relations": None,
                "data": None
            },
        ]
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                url='/api/v1/resource/?page=0',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_resourcesdk_repo.call_count == 1
    assert mock_resourcesdk_repo.return_value.get_all.await_count == 1
    assert response.json() == [
        {
            "id": "38f4563c86c24095a268dc41a9e44466",
            "slug": "38f4563c86c24095a268dc41a9e44466",
            "title": "38f4563c86c24095a268dc41a9e44466",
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
                        "label": "0",
                        "cancelled_by_user": False
                    }
                ],
                "relations": []
            },
            "computedmetadata": {
                "field_classifications": []
            },
            "created": "2023-12-12T12:14:26.265884",
            "modified": "2023-12-12T12:14:26.265896",
            "last_seqid": 1966230,
            "last_account_seq": 209628,
            "queue": "shared",
            "origin": None,
            "extra": None,
            "relations": None,
            "data": None
        },
    ]


@pytest.mark.asyncio
async def test_get_all_resources_when_there_is_none_ok():
    with mock.patch('app.api.v1.endpoints.resource.ResourceSDKRepo') as mock_resourcesdk_repo:
        mock_resourcesdk_repo.return_value.get_all = mock.AsyncMock()
        mock_resourcesdk_repo.return_value.get_all.return_value = []
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                url='/api/v1/resource/?page=0',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_resourcesdk_repo.call_count == 1
    assert mock_resourcesdk_repo.return_value.get_all.await_count == 1
    assert response.json() == []


@pytest.mark.asyncio
async def test_get_resource_by_id_ok():
    with mock.patch('app.api.v1.endpoints.resource.ResourceSDKRepo') as mock_resourcesdk_repo:
        mock_resourcesdk_repo.return_value.get_by_id = mock.AsyncMock()
        mock_resourcesdk_repo.return_value.get_by_id.return_value = {
            "id": "38f4563c86c24095a268dc41a9e44466",
            "slug": "38f4563c86c24095a268dc41a9e44466",
            "title": "38f4563c86c24095a268dc41a9e44466",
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
                        "label": "0",
                        "cancelled_by_user": False
                    }
                ],
                "relations": []
            },
            "computedmetadata": {
                "field_classifications": []
            },
            "created": "2023-12-12T12:14:26.265884",
            "modified": "2023-12-12T12:14:26.265896",
            "last_seqid": 1966230,
            "last_account_seq": 209628,
            "queue": "shared",
            "origin": {
                "source_id": "",
                "url": "",
                "created": None,
                "modified": None,
                "metadata": {},
                "tags": [],
                "collaborators": [],
                "filename": "",
                "related": [],
                "source": "API"
            },
            "extra": None,
            "relations": [],
            "data": {
                "texts": {
                    "text": {
                        "value": {
                            "body": "This is a test",
                            "format": "PLAIN",
                            "md5": "0143a4a46500343061752cfb262a1c29"
                        },
                        "extracted": {
                            "text": {
                                "text": "This is a test",
                                "split_text": {},
                                "deleted_splits": []
                            },
                            "metadata": {
                                "metadata": {
                                    "links": [],
                                    "paragraphs": [
                                        {
                                            "start": 0,
                                            "end": 197,
                                            "start_seconds": [],
                                            "end_seconds": [],
                                            "kind": "TEXT",
                                            "classifications": [],
                                            "sentences": [
                                                {
                                                    "start": 0,
                                                    "end": 197,
                                                    "key": ""
                                                }
                                            ],
                                            "key": ""
                                        }
                                    ],
                                    "ner": {
                                        "Iraq": "GPE",
                                        "Shaibah Logistics Base": "FAC",
                                        "Christmas": "DATE",
                                        "Black Watch": "ORG"
                                    },
                                    "classifications": [],
                                    "last_index": "2023-12-12T12:14:53.472147+00:00",
                                    "last_understanding": "2023-12-12T12:14:53.270954+00:00",
                                    "last_extract": "2023-12-12T12:14:52.917414+00:00",
                                    "last_summary": None,
                                    "thumbnail": None,
                                    "language": "en",
                                    "summary": "This is a test",
                                    "positions": {
                                        "ORG/Black Watch": {
                                            "position": [
                                                {
                                                    "start": 7,
                                                    "end": 18
                                                }
                                            ],
                                            "entity": "Black Watch"
                                        },
                                        "DATE/Christmas": {
                                            "position": [
                                                {
                                                    "start": 27,
                                                    "end": 36
                                                }
                                            ],
                                            "entity": "Christmas"
                                        },
                                        "GPE/Iraq": {
                                            "position": [
                                                {
                                                    "start": 0,
                                                    "end": 4
                                                }
                                            ],
                                            "entity": "Iraq"
                                        },
                                        "FAC/Shaibah Logistics Base": {
                                            "position": [
                                                {
                                                    "start": 174,
                                                    "end": 196
                                                }
                                            ],
                                            "entity": "Shaibah Logistics Base"
                                        }
                                    },
                                    "relations": [
                                        {
                                            "relation": "OTHER",
                                            "label": "participant",
                                            "metadata": {
                                                "paragraph_id": "38f4563c86c24095a268dc41a9e44466/4/text/0-197",
                                                "source_start": 7,
                                                "source_end": 18,
                                                "to_start": 27,
                                                "to_end": 36
                                            },
                                            "from_": {
                                                "value": "Black Watch",
                                                "type": "entity",
                                                "group": "ORG"
                                            },
                                            "to": {
                                                "value": "Christmas",
                                                "type": "entity",
                                                "group": "DATE"
                                            }
                                        },
                                        {
                                            "relation": "OTHER",
                                            "label": "location",
                                            "metadata": {
                                                "paragraph_id": "38f4563c86c24095a268dc41a9e44466/4/text/0-197",
                                                "source_start": 27,
                                                "source_end": 36,
                                                "to_start": 174,
                                                "to_end": 196
                                            },
                                            "from_": {
                                                "value": "Christmas",
                                                "type": "entity",
                                                "group": "DATE"
                                            },
                                            "to": {
                                                "value": "Shaibah Logistics Base",
                                                "type": "entity",
                                                "group": "FAC"
                                            }
                                        }
                                    ]
                                },
                                "split_metadata": {},
                                "deleted_splits": []
                            },
                            "large_metadata": None,
                            "vectors": {
                                "vectors": {
                                    "vectors": [
                                        {
                                            "start": 0,
                                            "end": 197,
                                            "start_paragraph": 0,
                                            "end_paragraph": 197,
                                            "vector": [
                                                0.05433647,
                                                -0.06845395,
                                                0.17716289,
                                                -0.10104705,
                                                0.061733063,
                                                -0.012999086,
                                                -0.022672761,
                                                0.06402974,
                                                0.044883754,
                                                -0.08232755,
                                                -0.017821385,
                                                -0.05645273,
                                                0.08742464,
                                                -0.017951773,
                                                0.0054398933,
                                                0.0948581,
                                                0.04226633,
                                                0.078893185,
                                                -0.05503993,
                                                -0.12541626,
                                                -0.08364367,
                                                0.05899837,
                                                -0.020384414,
                                                0.023375567,
                                                -0.07566741,
                                                -0.08904274,
                                                0.08443388,
                                                0.004608912,
                                                -0.1468265,
                                                -0.029376063,
                                                0.17535348,
                                                0.00041277186,
                                                -0.007572256,
                                                0.09941633,
                                                -0.0028193442,
                                                0.048090614,
                                                0.049221143,
                                                0.11568739,
                                                0.03210969,
                                                0.07825057,
                                                -0.090911746,
                                                -0.07299197,
                                                -0.067466564,
                                                0.0033290247,
                                                0.0118504595,
                                                -0.034411456,
                                                -0.116670564,
                                                -0.02596883,
                                                -0.038101714,
                                                -0.029599506,
                                                0.07419347,
                                                0.10789197,
                                                0.08003604,
                                                0.021148277,
                                                0.006432396,
                                                -0.22933914,
                                                -0.07577086,
                                                -0.033053905,
                                                0.027805528,
                                                0.103105076,
                                                -0.018281626,
                                                0.09530946,
                                                0.03205248,
                                                -0.12518688,
                                                -0.024477793,
                                                0.14492066,
                                                -0.01512205,
                                                -0.13067219,
                                                -0.03548883,
                                                0.010190458,
                                                -0.08357292,
                                                0.11667459,
                                                0.04867291,
                                                0.07728642,
                                                -0.026520895,
                                                0.0076187137,
                                                -0.0030645395,
                                                0.053417716,
                                                0.012130757,
                                                0.07598411,
                                                0.0009979308,
                                                -0.044321705,
                                                0.15500504,
                                                -0.16128223,
                                                0.016334733,
                                                0.01246449,
                                                0.09207619,
                                                -0.018393291,
                                                -0.014935196,
                                                -0.0021406938,
                                                0.037170988,
                                                0.041378677,
                                                0.01892461,
                                                0.094103955,
                                                -0.020496998,
                                                0.119302064,
                                                -0.11982089,
                                                0.014600503,
                                                -0.13332286,
                                                -0.03182882,
                                                -0.08282746,
                                                0.044924933,
                                                0.1626621,
                                                -0.096111685,
                                                0.24042326,
                                                0.07725579,
                                                0.03282668,
                                                0.069821686,
                                                0.028714925,
                                                0.0016833752,
                                                0.13429762,
                                                -0.038512085,
                                                -0.050762203,
                                                -0.007907251,
                                                0.08330732,
                                                -0.08277781,
                                                0.13297924,
                                                -0.016211232,
                                                -0.036317147,
                                                0.0018238663,
                                                0.0502845,
                                                0.13191377,
                                                0.08453622,
                                                0.040101524,
                                                0.10884388,
                                                0.0219379,
                                                -0.07356348,
                                                0.02232831,
                                                -0.07076437,
                                                0.13866203,
                                                0.056707926,
                                                0.035537004,
                                                -0.014695045,
                                                -0.05241567,
                                                0.10115819,
                                                -0.09073712,
                                                -0.048973173,
                                                0.07865716,
                                                0.0005944472,
                                                -0.031562615,
                                                -0.011849511,
                                                -0.06633983,
                                                0.02179031,
                                                -0.116480194,
                                                -0.024044208,
                                                0.012015007,
                                                0.013088325,
                                                0.05235535,
                                                -0.18058275,
                                                0.005916124,
                                                -0.034911573,
                                                0.0027219106,
                                                -0.13846435,
                                                0.11060116,
                                                -0.009713817,
                                                -0.052201763,
                                                -0.04579148,
                                                0.0603381,
                                                -0.016378788,
                                                -0.033385716,
                                                -0.12688108,
                                                -0.02326544,
                                                0.07365099,
                                                -0.04282621,
                                                0.071808815,
                                                0.03232791,
                                                -0.11006157,
                                                0.082195185,
                                                0.010674371,
                                                -0.121480376,
                                                -0.11367645,
                                                -0.11211883,
                                                0.13147196,
                                                -0.04703953,
                                                -0.03718871,
                                                -0.016942523,
                                                0.039379038,
                                                -0.02769962,
                                                0.20538126,
                                                0.0880292,
                                                0.015340861,
                                                0.027050545,
                                                0.04415672,
                                                -0.081966326,
                                                -0.091902725,
                                                -0.084147245,
                                                -0.10125684,
                                                0.032088287,
                                                0.013953346,
                                                0.06467835,
                                                0.0129630705,
                                                -0.043731228,
                                                -0.08200833,
                                                0.010785419,
                                                -0.048797708,
                                                -0.11850001,
                                                -0.03327056,
                                                -0.1494456,
                                                -0.016572222,
                                                0.029203184,
                                                0.06435577,
                                                0.061648667,
                                                0.07910795,
                                                -0.09871808,
                                                0.016479518,
                                                0.11461612,
                                                0.012928994,
                                                0.076057814,
                                                -0.11358634,
                                                -0.031709798,
                                                -0.05459344,
                                                0.08797037,
                                                -0.057964906,
                                                -0.052632295,
                                                0.062431224,
                                                -0.06298974,
                                                -0.065701306,
                                                0.010791111,
                                                -0.0062454767,
                                                -0.6422451,
                                                -0.03531089,
                                                -0.10388274,
                                                -0.091447495,
                                                0.11266987,
                                                0.00810405,
                                                0.19956698,
                                                -0.02367311,
                                                -0.52231604,
                                                -0.099902704,
                                                -0.004802866,
                                                -0.07706695,
                                                -0.0081464425,
                                                -0.08748216,
                                                0.1507819,
                                                0.22609992,
                                                0.08487603,
                                                0.0034132947,
                                                -0.05164344,
                                                0.0064196107,
                                                -0.017095167,
                                                0.011932728,
                                                0.004534095,
                                                -0.21680069,
                                                0.006983997,
                                                0.1364215,
                                                0.1552499,
                                                -0.04584543,
                                                -0.23478681,
                                                0.053482726,
                                                -0.005199787,
                                                0.005014411,
                                                0.11971465,
                                                0.026368946,
                                                -0.06233664,
                                                -0.05628252,
                                                -0.02451277,
                                                -0.015964799,
                                                -0.055098545,
                                                0.031922776,
                                                -0.03320888,
                                                0.013248556,
                                                -0.093497545,
                                                0.21242665,
                                                -0.06325197,
                                                0.04719027,
                                                0.017561184,
                                                0.075086825,
                                                -0.010528376,
                                                0.115242474,
                                                0.08804505,
                                                0.055962585,
                                                -0.18196963,
                                                0.09127723,
                                                -0.0054980502,
                                                -0.11804419,
                                                0.016037356,
                                                0.054767974,
                                                0.06039451,
                                                0.03391826,
                                                0.19272864,
                                                -0.05088997,
                                                0.10892813,
                                                0.01207803,
                                                0.049829718,
                                                -0.0039898963,
                                                -0.005805552,
                                                0.0003519008,
                                                0.02900352,
                                                -0.027479483,
                                                0.0042836918,
                                                -0.08027142,
                                                0.13338909,
                                                0.110939406,
                                                -0.16491167,
                                                -0.104033425,
                                                -0.05453348,
                                                0.018176563,
                                                -0.018220773,
                                                -0.08262062,
                                                0.016097318,
                                                0.015484552,
                                                0.03220489,
                                                -0.035334487,
                                                -0.1270376,
                                                -0.012342978,
                                                -0.0782165,
                                                0.06274712,
                                                0.045102146,
                                                -0.2336542,
                                                -0.021471135,
                                                0.040216617,
                                                0.021977901,
                                                0.012027343,
                                                0.103008516,
                                                0.17626905,
                                                0.044221397,
                                                0.024829343,
                                                0.12211096,
                                                0.06768562,
                                                0.054545604,
                                                0.13157733,
                                                0.05763221,
                                                -0.01376978,
                                                -0.074517325,
                                                -0.042718418,
                                                0.062453147,
                                                0.13723342,
                                                0.07124079,
                                                0.02785961,
                                                -0.037039198,
                                                0.055046476,
                                                0.08445125,
                                                -0.028820077,
                                                -0.110158965,
                                                0.060474757,
                                                0.032342628,
                                                0.031975746,
                                                -0.1415901,
                                                -0.10692336,
                                                -0.014891827,
                                                -0.026247365,
                                                -0.045739546,
                                                0.056778464,
                                                -0.022525989,
                                                0.09965672,
                                                0.13680153,
                                                -0.00966723,
                                                -0.021328941,
                                                0.029776944,
                                                -0.020877834,
                                                0.18170126,
                                                -0.17311549,
                                                -0.035581242,
                                                -0.06167965,
                                                -0.026723968,
                                                0.07703329,
                                                -0.18873687,
                                                0.028770454,
                                                -0.0010488338,
                                                0.109739505,
                                                0.03944611,
                                                -0.047159582,
                                                0.07395466,
                                                0.031162273,
                                                -0.10066226,
                                                -0.19790655,
                                                0.1366339,
                                                -0.04834033,
                                                -0.033316057,
                                                0.009365059,
                                                -0.0468215,
                                                0.08035111,
                                                -0.024302619,
                                                -0.060760997,
                                                0.0040121097,
                                                -0.014215278,
                                                -0.054085173,
                                                0.17381935,
                                                0.04180616,
                                                0.006467043,
                                                -0.031948365,
                                                -0.09241115,
                                                -0.13626015,
                                                0.045105174,
                                                0.14208588,
                                                0.04111502,
                                                0.0574308,
                                                0.050581,
                                                -0.08442712,
                                                -0.028064387,
                                                0.13618813,
                                                -0.053509142,
                                                0.28190488,
                                                -0.12087188,
                                                0.06762361,
                                                0.072780706,
                                                -0.27286056,
                                                0.11156064,
                                                -0.023808716,
                                                0.060304917,
                                                0.065057546,
                                                -0.017353727,
                                                -0.04779347,
                                                -0.068340905,
                                                0.0060081477,
                                                0.027416173,
                                                -0.063623436,
                                                -0.030689716,
                                                0.07814561,
                                                0.008043774,
                                                -0.037915874,
                                                -0.018449765,
                                                -0.0008252066,
                                                -0.0073941112,
                                                0.046365418,
                                                0.041453615,
                                                -0.14481568,
                                                -0.08090235,
                                                -0.004272889,
                                                -0.0051578884,
                                                0.011703463,
                                                0.109042265,
                                                -0.06481445,
                                                -0.037919056,
                                                -0.092577815,
                                                -0.1739406,
                                                0.046287343,
                                                0.063931584,
                                                -0.09891044,
                                                -0.019132113,
                                                -0.004790571,
                                                -0.083172075,
                                                -0.079673715,
                                                -0.13395883,
                                                0.10029218,
                                                0.023454295,
                                                0.0917975,
                                                0.012012515,
                                                -0.0073751183,
                                                0.012636923,
                                                -0.11621253,
                                                0.03549612,
                                                -0.012101667,
                                                0.086431526,
                                                0.0020654327,
                                                -0.018772714,
                                                -0.005278525,
                                                -0.044299666,
                                                -0.03245147,
                                                0.028570555,
                                                0.08317664,
                                                -0.16926958,
                                                0.08430319,
                                                -0.053817805,
                                                0.00005406973,
                                                -0.033579595,
                                                0.05281477,
                                                -0.05890851,
                                                0.063049994,
                                                0.025625773,
                                                -0.077937156,
                                                -0.070667475,
                                                0.08005428,
                                                -0.024908906,
                                                0.033499155,
                                                0.04234334,
                                                -0.048505444,
                                                -0.07502723,
                                                0.017492214,
                                                0.04323236,
                                                0.010225522,
                                                0.13005584,
                                                -0.060812674,
                                                -0.08184963,
                                                -0.012440621,
                                                0.0595468,
                                                -0.019067418,
                                                0.023259891,
                                                -0.0009056163,
                                                0.07494795,
                                                -0.03553712,
                                                -0.12980941,
                                                -0.0957605,
                                                0.09719501,
                                                0.069106266,
                                                0.09561325,
                                                0.0831453,
                                                -0.07116577,
                                                -0.041818798,
                                                0.08603877,
                                                -0.077411674,
                                                0.080105595,
                                                -0.07048001,
                                                0.06033623,
                                                0.015572673,
                                                0.020543471,
                                                0.05862933,
                                                -0.08981298,
                                                -0.04443404,
                                                -0.069669366,
                                                0.003649437,
                                                -0.064839184,
                                                0.10310462,
                                                0.09923863,
                                                0.014392279,
                                                -0.08667492,
                                                -0.01885339,
                                                -0.06621804,
                                                0.021465432,
                                                0.027985767,
                                                -0.00057517097,
                                                -0.033717208,
                                                -0.09839662,
                                                0.091695935,
                                                -0.04695309,
                                                0.006743173,
                                                0.06002586,
                                                0.0062616067,
                                                0.06792651,
                                                -0.04531139,
                                                -0.0944534,
                                                0.07605928,
                                                -0.023411995,
                                                0.011926157,
                                                -0.15723306,
                                                -0.015964212,
                                                -0.050778277,
                                                0.014844828,
                                                0.12154084,
                                                0.06431897,
                                                -0.09970806,
                                                0.03188851,
                                                0.01840527,
                                                -0.008117031,
                                                0.030462192,
                                                -0.03773887,
                                                -0.07875686,
                                                -0.07919118,
                                                0.029918326,
                                                -0.098583266,
                                                0.042501356,
                                                -0.020888198,
                                                0.0509246,
                                                0.19508334,
                                                -0.03251903,
                                                0.18892793,
                                                -0.057003245,
                                                0.0000012572422,
                                                -0.057341654,
                                                -0.051371712,
                                                0.018529873,
                                                -0.10728929,
                                                -0.05187707,
                                                -0.021880975,
                                                -0.027311968,
                                                -0.032772653,
                                                -0.011542917,
                                                -0.017040856,
                                                0.0653733,
                                                0.06765305,
                                                -0.040020194,
                                                0.008257845,
                                                0.038008135,
                                                0.24349982,
                                                0.0137986,
                                                0.15136851,
                                                -0.057063498,
                                                0.09642848,
                                                -0.0028185137,
                                                0.029861854,
                                                0.10219159,
                                                -0.0640365,
                                                -0.0005253983,
                                                -0.021152752,
                                                -0.037915945,
                                                0.034340393,
                                                0.0362793,
                                                -0.12366288,
                                                -0.018975986,
                                                0.042783905,
                                                -0.024188358,
                                                0.0291038,
                                                0.07558863,
                                                -0.08650692,
                                                -0.105782464,
                                                0.065254025,
                                                -0.062721826,
                                                0.09356281,
                                                0.012171232,
                                                -0.04675165,
                                                -0.051197056,
                                                0.07647026,
                                                0.047828928,
                                                0.018841567,
                                                0.056946218,
                                                0.0035968388,
                                                -0.04996873,
                                                -0.04938254,
                                                -0.04427943,
                                                0.030883387,
                                                -0.05114832,
                                                -0.15778613,
                                                0.11748698,
                                                -0.10038137,
                                                -0.0760205,
                                                -0.12182365,
                                                0.09526277,
                                                0.001142016,
                                                -0.004847234,
                                                0.057574105,
                                                0.15933922,
                                                0.058084127,
                                                -0.11595467,
                                                0.009325149,
                                                -0.09463489,
                                                0.008253411,
                                                -0.019308204,
                                                0.04663362,
                                                -0.09159605,
                                                -0.040636502,
                                                0.00063664,
                                                -0.02204223,
                                                0.051362205,
                                                0.07010353,
                                                -0.020377843,
                                                0.1680098,
                                                -0.10495549,
                                                -0.15010251,
                                                0.07344571,
                                                -0.060003124,
                                                -0.017852288,
                                                0.09706667,
                                                -0.008218854,
                                                -0.038254835,
                                                0.087388046,
                                                -0.13104528,
                                                -0.07955227,
                                                -0.057983026,
                                                0.04824395,
                                                0.06648633,
                                                -0.037250686,
                                                -0.03574126,
                                                -0.0025828383,
                                                0.0070937094,
                                                -0.01959665,
                                                0.016015293,
                                                -0.12795755,
                                                0.12802908,
                                                0.068936765,
                                                0.045580234,
                                                0.00039885583,
                                                -0.05217401,
                                                0.0038585938,
                                                0.030436601,
                                                -0.016302923,
                                                -0.048587557,
                                                -0.030998731,
                                                -0.12413375,
                                                0.009894098,
                                                0.16684379,
                                                0.111969516,
                                                0.09500935,
                                                0.009072611,
                                                -0.11429993,
                                                -0.026205694,
                                                0.1268434,
                                                0.020825706,
                                                -0.050663415,
                                                0.023205826,
                                                -0.07196381,
                                                -0.00865497,
                                                -0.05757284,
                                                0.11017225,
                                                -0.006678736,
                                                -0.086457975,
                                                -0.045001324,
                                                0.112078965,
                                                -0.07394917,
                                                0.08406977,
                                                -0.156392,
                                                0.1334065,
                                                -0.11423452,
                                                0.19979595,
                                                -0.052467775,
                                                -0.16759165,
                                                -0.027380755,
                                                -0.05554702,
                                                -0.059235774,
                                                0.12307433,
                                                0.0062734317,
                                                -0.057949103,
                                                -0.025844116,
                                                -0.13255072,
                                                -0.023120262,
                                                -0.05583072,
                                                -0.0075029945,
                                                -0.08165532,
                                                -0.07268214,
                                                0.11202664,
                                                -0.0006784561,
                                                -0.03926996,
                                                -0.05012092,
                                                -0.07748256,
                                                -0.039878756,
                                                -0.11788382,
                                                0.04324707,
                                                0.028561665,
                                                0.1431961,
                                                0.054909397,
                                                0.04091534,
                                                0.12226104,
                                                -0.097563274,
                                                0.15069133,
                                                -0.0165846,
                                                -0.0035776878,
                                                -0.06533884,
                                                -0.073611885,
                                                -0.09861767,
                                                0.016809167,
                                                0.08559524,
                                                0.066917375,
                                                0.0064253467,
                                                0.04650209,
                                                0.06971402,
                                                -0.036469128,
                                                0.014258062,
                                                0.08171327,
                                                -0.04089664,
                                                0.086195394,
                                                0.012997117,
                                                -0.15892933,
                                                -0.16828994,
                                                0.024106858,
                                                -0.026408684,
                                                -0.057167385,
                                                -0.006830458,
                                                -0.1791128,
                                                0.12053556,
                                                -0.02017811,
                                                0.027221696,
                                                0.117106505,
                                                -0.14482386,
                                                -0.06292755,
                                                0.15753631,
                                                -0.017080525,
                                                -0.027849741,
                                                0.073671244,
                                                0.10127127,
                                                0.021553177,
                                                -0.049705766,
                                                -0.009236351,
                                                -0.16453385,
                                                0.030875394,
                                                0.058892027,
                                                -0.011796706,
                                                0.08246992,
                                                -0.035710722,
                                                0.02320893,
                                                -0.049196072,
                                                0.08989454,
                                                -0.029161742,
                                                -0.012486149,
                                                -0.007636893,
                                                0.066518195,
                                                0.11415777,
                                                0.101636834,
                                                0.03546777,
                                                -0.017043253
                                            ]
                                        }
                                    ]
                                },
                                "split_vectors": {},
                                "deleted_splits": []
                            },
                            "uservectors": None,
                            "question_answers": None
                        },
                        "error": None
                    }
                },
                "files": None,
                "links": None,
                "layouts": None,
                "conversations": None,
                "keywordsets": None,
                "datetimes": None,
                "generics": {
                    "title": {
                        "value": "38f4563c86c24095a268dc41a9e44466",
                        "extracted": {
                            "text": {
                                "text": "38f4563c86c24095a268dc41a9e44466",
                                "split_text": None,
                                "deleted_splits": None
                            },
                            "metadata": None,
                            "large_metadata": None,
                            "vectors": None,
                            "uservectors": None,
                            "question_answers": None
                        },
                        "error": None
                    },
                    "summary": {
                        "value": "This is a test",
                        "extracted": {
                            "text": {
                                "text": "This is a test",
                                "split_text": None,
                                "deleted_splits": None
                            },
                            "metadata": None,
                            "large_metadata": None,
                            "vectors": None,
                            "uservectors": None,
                            "question_answers": None
                        },
                        "error": None
                    }
                }
            }
        }

        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                url='/api/v1/resource/38f4563c86c24095a268dc41a9e44466/',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_resourcesdk_repo.call_count == 1
    assert mock_resourcesdk_repo.return_value.get_by_id.await_count == 1
    assert response.json() == {
        "id": "38f4563c86c24095a268dc41a9e44466",
        "slug": "38f4563c86c24095a268dc41a9e44466",
        "title": "38f4563c86c24095a268dc41a9e44466",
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
                    "label": "0",
                    "cancelled_by_user": False
                }
            ],
            "relations": []
        },
        "computedmetadata": {
            "field_classifications": []
        },
        "created": "2023-12-12T12:14:26.265884",
        "modified": "2023-12-12T12:14:26.265896",
        "last_seqid": 1966230,
        "last_account_seq": 209628,
        "queue": "shared",
        "origin": {
            "source_id": "",
            "url": "",
            "created": None,
            "modified": None,
            "metadata": {},
            "tags": [],
            "collaborators": [],
            "filename": "",
            "related": [],
            "source": "API"
        },
        "extra": None,
        "relations": [],
        "data": {
            "texts": {
                "text": {
                    "value": {
                        "body": "This is a test",
                        "format": "PLAIN",
                        "md5": "0143a4a46500343061752cfb262a1c29"
                    },
                    "extracted": {
                        "text": {
                            "text": "This is a test",
                            "split_text": {},
                            "deleted_splits": []
                        },
                        "metadata": {
                            "metadata": {
                                "links": [],
                                "paragraphs": [
                                    {
                                        "start": 0,
                                        "end": 197,
                                        "start_seconds": [],
                                        "end_seconds": [],
                                        "kind": "TEXT",
                                        "classifications": [],
                                        "sentences": [
                                            {
                                                "start": 0,
                                                "end": 197,
                                                "key": ""
                                            }
                                        ],
                                        "key": ""
                                    }
                                ],
                                "ner": {
                                    "Iraq": "GPE",
                                    "Shaibah Logistics Base": "FAC",
                                    "Christmas": "DATE",
                                    "Black Watch": "ORG"
                                },
                                "classifications": [],
                                "last_index": "2023-12-12T12:14:53.472147+00:00",
                                "last_understanding": "2023-12-12T12:14:53.270954+00:00",
                                "last_extract": "2023-12-12T12:14:52.917414+00:00",
                                "last_summary": None,
                                "thumbnail": None,
                                "language": "en",
                                "summary": "This is a test",
                                "positions": {
                                    "ORG/Black Watch": {
                                        "position": [
                                            {
                                                "start": 7,
                                                "end": 18
                                            }
                                        ],
                                        "entity": "Black Watch"
                                    },
                                    "DATE/Christmas": {
                                        "position": [
                                            {
                                                "start": 27,
                                                "end": 36
                                            }
                                        ],
                                        "entity": "Christmas"
                                    },
                                    "GPE/Iraq": {
                                        "position": [
                                            {
                                                "start": 0,
                                                "end": 4
                                            }
                                        ],
                                        "entity": "Iraq"
                                    },
                                    "FAC/Shaibah Logistics Base": {
                                        "position": [
                                            {
                                                "start": 174,
                                                "end": 196
                                            }
                                        ],
                                        "entity": "Shaibah Logistics Base"
                                    }
                                },
                                "relations": [
                                    {
                                        "relation": "OTHER",
                                        "label": "participant",
                                        "metadata": {
                                            "paragraph_id": "38f4563c86c24095a268dc41a9e44466/4/text/0-197",
                                            "source_start": 7,
                                            "source_end": 18,
                                            "to_start": 27,
                                            "to_end": 36
                                        },
                                        "from_": {
                                            "value": "Black Watch",
                                            "type": "entity",
                                            "group": "ORG"
                                        },
                                        "to": {
                                            "value": "Christmas",
                                            "type": "entity",
                                            "group": "DATE"
                                        }
                                    },
                                    {
                                        "relation": "OTHER",
                                        "label": "location",
                                        "metadata": {
                                            "paragraph_id": "38f4563c86c24095a268dc41a9e44466/4/text/0-197",
                                            "source_start": 27,
                                            "source_end": 36,
                                            "to_start": 174,
                                            "to_end": 196
                                        },
                                        "from_": {
                                            "value": "Christmas",
                                            "type": "entity",
                                            "group": "DATE"
                                        },
                                        "to": {
                                            "value": "Shaibah Logistics Base",
                                            "type": "entity",
                                            "group": "FAC"
                                        }
                                    }
                                ]
                            },
                            "split_metadata": {},
                            "deleted_splits": []
                        },
                        "large_metadata": None,
                        "vectors": {
                            "vectors": {
                                "vectors": [
                                    {
                                        "start": 0,
                                        "end": 197,
                                        "start_paragraph": 0,
                                        "end_paragraph": 197,
                                        "vector": [
                                            0.05433647,
                                            -0.06845395,
                                            0.17716289,
                                            -0.10104705,
                                            0.061733063,
                                            -0.012999086,
                                            -0.022672761,
                                            0.06402974,
                                            0.044883754,
                                            -0.08232755,
                                            -0.017821385,
                                            -0.05645273,
                                            0.08742464,
                                            -0.017951773,
                                            0.0054398933,
                                            0.0948581,
                                            0.04226633,
                                            0.078893185,
                                            -0.05503993,
                                            -0.12541626,
                                            -0.08364367,
                                            0.05899837,
                                            -0.020384414,
                                            0.023375567,
                                            -0.07566741,
                                            -0.08904274,
                                            0.08443388,
                                            0.004608912,
                                            -0.1468265,
                                            -0.029376063,
                                            0.17535348,
                                            0.00041277186,
                                            -0.007572256,
                                            0.09941633,
                                            -0.0028193442,
                                            0.048090614,
                                            0.049221143,
                                            0.11568739,
                                            0.03210969,
                                            0.07825057,
                                            -0.090911746,
                                            -0.07299197,
                                            -0.067466564,
                                            0.0033290247,
                                            0.0118504595,
                                            -0.034411456,
                                            -0.116670564,
                                            -0.02596883,
                                            -0.038101714,
                                            -0.029599506,
                                            0.07419347,
                                            0.10789197,
                                            0.08003604,
                                            0.021148277,
                                            0.006432396,
                                            -0.22933914,
                                            -0.07577086,
                                            -0.033053905,
                                            0.027805528,
                                            0.103105076,
                                            -0.018281626,
                                            0.09530946,
                                            0.03205248,
                                            -0.12518688,
                                            -0.024477793,
                                            0.14492066,
                                            -0.01512205,
                                            -0.13067219,
                                            -0.03548883,
                                            0.010190458,
                                            -0.08357292,
                                            0.11667459,
                                            0.04867291,
                                            0.07728642,
                                            -0.026520895,
                                            0.0076187137,
                                            -0.0030645395,
                                            0.053417716,
                                            0.012130757,
                                            0.07598411,
                                            0.0009979308,
                                            -0.044321705,
                                            0.15500504,
                                            -0.16128223,
                                            0.016334733,
                                            0.01246449,
                                            0.09207619,
                                            -0.018393291,
                                            -0.014935196,
                                            -0.0021406938,
                                            0.037170988,
                                            0.041378677,
                                            0.01892461,
                                            0.094103955,
                                            -0.020496998,
                                            0.119302064,
                                            -0.11982089,
                                            0.014600503,
                                            -0.13332286,
                                            -0.03182882,
                                            -0.08282746,
                                            0.044924933,
                                            0.1626621,
                                            -0.096111685,
                                            0.24042326,
                                            0.07725579,
                                            0.03282668,
                                            0.069821686,
                                            0.028714925,
                                            0.0016833752,
                                            0.13429762,
                                            -0.038512085,
                                            -0.050762203,
                                            -0.007907251,
                                            0.08330732,
                                            -0.08277781,
                                            0.13297924,
                                            -0.016211232,
                                            -0.036317147,
                                            0.0018238663,
                                            0.0502845,
                                            0.13191377,
                                            0.08453622,
                                            0.040101524,
                                            0.10884388,
                                            0.0219379,
                                            -0.07356348,
                                            0.02232831,
                                            -0.07076437,
                                            0.13866203,
                                            0.056707926,
                                            0.035537004,
                                            -0.014695045,
                                            -0.05241567,
                                            0.10115819,
                                            -0.09073712,
                                            -0.048973173,
                                            0.07865716,
                                            0.0005944472,
                                            -0.031562615,
                                            -0.011849511,
                                            -0.06633983,
                                            0.02179031,
                                            -0.116480194,
                                            -0.024044208,
                                            0.012015007,
                                            0.013088325,
                                            0.05235535,
                                            -0.18058275,
                                            0.005916124,
                                            -0.034911573,
                                            0.0027219106,
                                            -0.13846435,
                                            0.11060116,
                                            -0.009713817,
                                            -0.052201763,
                                            -0.04579148,
                                            0.0603381,
                                            -0.016378788,
                                            -0.033385716,
                                            -0.12688108,
                                            -0.02326544,
                                            0.07365099,
                                            -0.04282621,
                                            0.071808815,
                                            0.03232791,
                                            -0.11006157,
                                            0.082195185,
                                            0.010674371,
                                            -0.121480376,
                                            -0.11367645,
                                            -0.11211883,
                                            0.13147196,
                                            -0.04703953,
                                            -0.03718871,
                                            -0.016942523,
                                            0.039379038,
                                            -0.02769962,
                                            0.20538126,
                                            0.0880292,
                                            0.015340861,
                                            0.027050545,
                                            0.04415672,
                                            -0.081966326,
                                            -0.091902725,
                                            -0.084147245,
                                            -0.10125684,
                                            0.032088287,
                                            0.013953346,
                                            0.06467835,
                                            0.0129630705,
                                            -0.043731228,
                                            -0.08200833,
                                            0.010785419,
                                            -0.048797708,
                                            -0.11850001,
                                            -0.03327056,
                                            -0.1494456,
                                            -0.016572222,
                                            0.029203184,
                                            0.06435577,
                                            0.061648667,
                                            0.07910795,
                                            -0.09871808,
                                            0.016479518,
                                            0.11461612,
                                            0.012928994,
                                            0.076057814,
                                            -0.11358634,
                                            -0.031709798,
                                            -0.05459344,
                                            0.08797037,
                                            -0.057964906,
                                            -0.052632295,
                                            0.062431224,
                                            -0.06298974,
                                            -0.065701306,
                                            0.010791111,
                                            -0.0062454767,
                                            -0.6422451,
                                            -0.03531089,
                                            -0.10388274,
                                            -0.091447495,
                                            0.11266987,
                                            0.00810405,
                                            0.19956698,
                                            -0.02367311,
                                            -0.52231604,
                                            -0.099902704,
                                            -0.004802866,
                                            -0.07706695,
                                            -0.0081464425,
                                            -0.08748216,
                                            0.1507819,
                                            0.22609992,
                                            0.08487603,
                                            0.0034132947,
                                            -0.05164344,
                                            0.0064196107,
                                            -0.017095167,
                                            0.011932728,
                                            0.004534095,
                                            -0.21680069,
                                            0.006983997,
                                            0.1364215,
                                            0.1552499,
                                            -0.04584543,
                                            -0.23478681,
                                            0.053482726,
                                            -0.005199787,
                                            0.005014411,
                                            0.11971465,
                                            0.026368946,
                                            -0.06233664,
                                            -0.05628252,
                                            -0.02451277,
                                            -0.015964799,
                                            -0.055098545,
                                            0.031922776,
                                            -0.03320888,
                                            0.013248556,
                                            -0.093497545,
                                            0.21242665,
                                            -0.06325197,
                                            0.04719027,
                                            0.017561184,
                                            0.075086825,
                                            -0.010528376,
                                            0.115242474,
                                            0.08804505,
                                            0.055962585,
                                            -0.18196963,
                                            0.09127723,
                                            -0.0054980502,
                                            -0.11804419,
                                            0.016037356,
                                            0.054767974,
                                            0.06039451,
                                            0.03391826,
                                            0.19272864,
                                            -0.05088997,
                                            0.10892813,
                                            0.01207803,
                                            0.049829718,
                                            -0.0039898963,
                                            -0.005805552,
                                            0.0003519008,
                                            0.02900352,
                                            -0.027479483,
                                            0.0042836918,
                                            -0.08027142,
                                            0.13338909,
                                            0.110939406,
                                            -0.16491167,
                                            -0.104033425,
                                            -0.05453348,
                                            0.018176563,
                                            -0.018220773,
                                            -0.08262062,
                                            0.016097318,
                                            0.015484552,
                                            0.03220489,
                                            -0.035334487,
                                            -0.1270376,
                                            -0.012342978,
                                            -0.0782165,
                                            0.06274712,
                                            0.045102146,
                                            -0.2336542,
                                            -0.021471135,
                                            0.040216617,
                                            0.021977901,
                                            0.012027343,
                                            0.103008516,
                                            0.17626905,
                                            0.044221397,
                                            0.024829343,
                                            0.12211096,
                                            0.06768562,
                                            0.054545604,
                                            0.13157733,
                                            0.05763221,
                                            -0.01376978,
                                            -0.074517325,
                                            -0.042718418,
                                            0.062453147,
                                            0.13723342,
                                            0.07124079,
                                            0.02785961,
                                            -0.037039198,
                                            0.055046476,
                                            0.08445125,
                                            -0.028820077,
                                            -0.110158965,
                                            0.060474757,
                                            0.032342628,
                                            0.031975746,
                                            -0.1415901,
                                            -0.10692336,
                                            -0.014891827,
                                            -0.026247365,
                                            -0.045739546,
                                            0.056778464,
                                            -0.022525989,
                                            0.09965672,
                                            0.13680153,
                                            -0.00966723,
                                            -0.021328941,
                                            0.029776944,
                                            -0.020877834,
                                            0.18170126,
                                            -0.17311549,
                                            -0.035581242,
                                            -0.06167965,
                                            -0.026723968,
                                            0.07703329,
                                            -0.18873687,
                                            0.028770454,
                                            -0.0010488338,
                                            0.109739505,
                                            0.03944611,
                                            -0.047159582,
                                            0.07395466,
                                            0.031162273,
                                            -0.10066226,
                                            -0.19790655,
                                            0.1366339,
                                            -0.04834033,
                                            -0.033316057,
                                            0.009365059,
                                            -0.0468215,
                                            0.08035111,
                                            -0.024302619,
                                            -0.060760997,
                                            0.0040121097,
                                            -0.014215278,
                                            -0.054085173,
                                            0.17381935,
                                            0.04180616,
                                            0.006467043,
                                            -0.031948365,
                                            -0.09241115,
                                            -0.13626015,
                                            0.045105174,
                                            0.14208588,
                                            0.04111502,
                                            0.0574308,
                                            0.050581,
                                            -0.08442712,
                                            -0.028064387,
                                            0.13618813,
                                            -0.053509142,
                                            0.28190488,
                                            -0.12087188,
                                            0.06762361,
                                            0.072780706,
                                            -0.27286056,
                                            0.11156064,
                                            -0.023808716,
                                            0.060304917,
                                            0.065057546,
                                            -0.017353727,
                                            -0.04779347,
                                            -0.068340905,
                                            0.0060081477,
                                            0.027416173,
                                            -0.063623436,
                                            -0.030689716,
                                            0.07814561,
                                            0.008043774,
                                            -0.037915874,
                                            -0.018449765,
                                            -0.0008252066,
                                            -0.0073941112,
                                            0.046365418,
                                            0.041453615,
                                            -0.14481568,
                                            -0.08090235,
                                            -0.004272889,
                                            -0.0051578884,
                                            0.011703463,
                                            0.109042265,
                                            -0.06481445,
                                            -0.037919056,
                                            -0.092577815,
                                            -0.1739406,
                                            0.046287343,
                                            0.063931584,
                                            -0.09891044,
                                            -0.019132113,
                                            -0.004790571,
                                            -0.083172075,
                                            -0.079673715,
                                            -0.13395883,
                                            0.10029218,
                                            0.023454295,
                                            0.0917975,
                                            0.012012515,
                                            -0.0073751183,
                                            0.012636923,
                                            -0.11621253,
                                            0.03549612,
                                            -0.012101667,
                                            0.086431526,
                                            0.0020654327,
                                            -0.018772714,
                                            -0.005278525,
                                            -0.044299666,
                                            -0.03245147,
                                            0.028570555,
                                            0.08317664,
                                            -0.16926958,
                                            0.08430319,
                                            -0.053817805,
                                            0.00005406973,
                                            -0.033579595,
                                            0.05281477,
                                            -0.05890851,
                                            0.063049994,
                                            0.025625773,
                                            -0.077937156,
                                            -0.070667475,
                                            0.08005428,
                                            -0.024908906,
                                            0.033499155,
                                            0.04234334,
                                            -0.048505444,
                                            -0.07502723,
                                            0.017492214,
                                            0.04323236,
                                            0.010225522,
                                            0.13005584,
                                            -0.060812674,
                                            -0.08184963,
                                            -0.012440621,
                                            0.0595468,
                                            -0.019067418,
                                            0.023259891,
                                            -0.0009056163,
                                            0.07494795,
                                            -0.03553712,
                                            -0.12980941,
                                            -0.0957605,
                                            0.09719501,
                                            0.069106266,
                                            0.09561325,
                                            0.0831453,
                                            -0.07116577,
                                            -0.041818798,
                                            0.08603877,
                                            -0.077411674,
                                            0.080105595,
                                            -0.07048001,
                                            0.06033623,
                                            0.015572673,
                                            0.020543471,
                                            0.05862933,
                                            -0.08981298,
                                            -0.04443404,
                                            -0.069669366,
                                            0.003649437,
                                            -0.064839184,
                                            0.10310462,
                                            0.09923863,
                                            0.014392279,
                                            -0.08667492,
                                            -0.01885339,
                                            -0.06621804,
                                            0.021465432,
                                            0.027985767,
                                            -0.00057517097,
                                            -0.033717208,
                                            -0.09839662,
                                            0.091695935,
                                            -0.04695309,
                                            0.006743173,
                                            0.06002586,
                                            0.0062616067,
                                            0.06792651,
                                            -0.04531139,
                                            -0.0944534,
                                            0.07605928,
                                            -0.023411995,
                                            0.011926157,
                                            -0.15723306,
                                            -0.015964212,
                                            -0.050778277,
                                            0.014844828,
                                            0.12154084,
                                            0.06431897,
                                            -0.09970806,
                                            0.03188851,
                                            0.01840527,
                                            -0.008117031,
                                            0.030462192,
                                            -0.03773887,
                                            -0.07875686,
                                            -0.07919118,
                                            0.029918326,
                                            -0.098583266,
                                            0.042501356,
                                            -0.020888198,
                                            0.0509246,
                                            0.19508334,
                                            -0.03251903,
                                            0.18892793,
                                            -0.057003245,
                                            0.0000012572422,
                                            -0.057341654,
                                            -0.051371712,
                                            0.018529873,
                                            -0.10728929,
                                            -0.05187707,
                                            -0.021880975,
                                            -0.027311968,
                                            -0.032772653,
                                            -0.011542917,
                                            -0.017040856,
                                            0.0653733,
                                            0.06765305,
                                            -0.040020194,
                                            0.008257845,
                                            0.038008135,
                                            0.24349982,
                                            0.0137986,
                                            0.15136851,
                                            -0.057063498,
                                            0.09642848,
                                            -0.0028185137,
                                            0.029861854,
                                            0.10219159,
                                            -0.0640365,
                                            -0.0005253983,
                                            -0.021152752,
                                            -0.037915945,
                                            0.034340393,
                                            0.0362793,
                                            -0.12366288,
                                            -0.018975986,
                                            0.042783905,
                                            -0.024188358,
                                            0.0291038,
                                            0.07558863,
                                            -0.08650692,
                                            -0.105782464,
                                            0.065254025,
                                            -0.062721826,
                                            0.09356281,
                                            0.012171232,
                                            -0.04675165,
                                            -0.051197056,
                                            0.07647026,
                                            0.047828928,
                                            0.018841567,
                                            0.056946218,
                                            0.0035968388,
                                            -0.04996873,
                                            -0.04938254,
                                            -0.04427943,
                                            0.030883387,
                                            -0.05114832,
                                            -0.15778613,
                                            0.11748698,
                                            -0.10038137,
                                            -0.0760205,
                                            -0.12182365,
                                            0.09526277,
                                            0.001142016,
                                            -0.004847234,
                                            0.057574105,
                                            0.15933922,
                                            0.058084127,
                                            -0.11595467,
                                            0.009325149,
                                            -0.09463489,
                                            0.008253411,
                                            -0.019308204,
                                            0.04663362,
                                            -0.09159605,
                                            -0.040636502,
                                            0.00063664,
                                            -0.02204223,
                                            0.051362205,
                                            0.07010353,
                                            -0.020377843,
                                            0.1680098,
                                            -0.10495549,
                                            -0.15010251,
                                            0.07344571,
                                            -0.060003124,
                                            -0.017852288,
                                            0.09706667,
                                            -0.008218854,
                                            -0.038254835,
                                            0.087388046,
                                            -0.13104528,
                                            -0.07955227,
                                            -0.057983026,
                                            0.04824395,
                                            0.06648633,
                                            -0.037250686,
                                            -0.03574126,
                                            -0.0025828383,
                                            0.0070937094,
                                            -0.01959665,
                                            0.016015293,
                                            -0.12795755,
                                            0.12802908,
                                            0.068936765,
                                            0.045580234,
                                            0.00039885583,
                                            -0.05217401,
                                            0.0038585938,
                                            0.030436601,
                                            -0.016302923,
                                            -0.048587557,
                                            -0.030998731,
                                            -0.12413375,
                                            0.009894098,
                                            0.16684379,
                                            0.111969516,
                                            0.09500935,
                                            0.009072611,
                                            -0.11429993,
                                            -0.026205694,
                                            0.1268434,
                                            0.020825706,
                                            -0.050663415,
                                            0.023205826,
                                            -0.07196381,
                                            -0.00865497,
                                            -0.05757284,
                                            0.11017225,
                                            -0.006678736,
                                            -0.086457975,
                                            -0.045001324,
                                            0.112078965,
                                            -0.07394917,
                                            0.08406977,
                                            -0.156392,
                                            0.1334065,
                                            -0.11423452,
                                            0.19979595,
                                            -0.052467775,
                                            -0.16759165,
                                            -0.027380755,
                                            -0.05554702,
                                            -0.059235774,
                                            0.12307433,
                                            0.0062734317,
                                            -0.057949103,
                                            -0.025844116,
                                            -0.13255072,
                                            -0.023120262,
                                            -0.05583072,
                                            -0.0075029945,
                                            -0.08165532,
                                            -0.07268214,
                                            0.11202664,
                                            -0.0006784561,
                                            -0.03926996,
                                            -0.05012092,
                                            -0.07748256,
                                            -0.039878756,
                                            -0.11788382,
                                            0.04324707,
                                            0.028561665,
                                            0.1431961,
                                            0.054909397,
                                            0.04091534,
                                            0.12226104,
                                            -0.097563274,
                                            0.15069133,
                                            -0.0165846,
                                            -0.0035776878,
                                            -0.06533884,
                                            -0.073611885,
                                            -0.09861767,
                                            0.016809167,
                                            0.08559524,
                                            0.066917375,
                                            0.0064253467,
                                            0.04650209,
                                            0.06971402,
                                            -0.036469128,
                                            0.014258062,
                                            0.08171327,
                                            -0.04089664,
                                            0.086195394,
                                            0.012997117,
                                            -0.15892933,
                                            -0.16828994,
                                            0.024106858,
                                            -0.026408684,
                                            -0.057167385,
                                            -0.006830458,
                                            -0.1791128,
                                            0.12053556,
                                            -0.02017811,
                                            0.027221696,
                                            0.117106505,
                                            -0.14482386,
                                            -0.06292755,
                                            0.15753631,
                                            -0.017080525,
                                            -0.027849741,
                                            0.073671244,
                                            0.10127127,
                                            0.021553177,
                                            -0.049705766,
                                            -0.009236351,
                                            -0.16453385,
                                            0.030875394,
                                            0.058892027,
                                            -0.011796706,
                                            0.08246992,
                                            -0.035710722,
                                            0.02320893,
                                            -0.049196072,
                                            0.08989454,
                                            -0.029161742,
                                            -0.012486149,
                                            -0.007636893,
                                            0.066518195,
                                            0.11415777,
                                            0.101636834,
                                            0.03546777,
                                            -0.017043253
                                        ]
                                    }
                                ]
                            },
                            "split_vectors": {},
                            "deleted_splits": []
                        },
                        "uservectors": None,
                        "question_answers": None
                    },
                    "error": None
                }
            },
            "files": None,
            "links": None,
            "layouts": None,
            "conversations": None,
            "keywordsets": None,
            "datetimes": None,
            "generics": {
                "title": {
                    "value": "38f4563c86c24095a268dc41a9e44466",
                    "extracted": {
                        "text": {
                            "text": "38f4563c86c24095a268dc41a9e44466",
                            "split_text": None,
                            "deleted_splits": None
                        },
                        "metadata": None,
                        "large_metadata": None,
                        "vectors": None,
                        "uservectors": None,
                        "question_answers": None
                    },
                    "error": None
                },
                "summary": {
                    "value": "This is a test",
                    "extracted": {
                        "text": {
                            "text": "This is a test",
                            "split_text": None,
                            "deleted_splits": None
                        },
                        "metadata": None,
                        "large_metadata": None,
                        "vectors": None,
                        "uservectors": None,
                        "question_answers": None
                    },
                    "error": None
                }
            }
        }
    }


@pytest.mark.asyncio
async def test_get_resource_by_id_not_found_ok():
    with mock.patch('app.api.v1.endpoints.resource.ResourceSDKRepo') as mock_resourcesdk_repo:
        mock_resourcesdk_repo.return_value.get_by_id = mock.AsyncMock()
        mock_resourcesdk_repo.return_value.get_by_id.return_value = {}
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.get(
                url='/api/v1/resource/38f4563c86c24095a268dc41a9e44466/',
            )

    assert response.status_code == status.HTTP_200_OK
    assert mock_resourcesdk_repo.call_count == 1
    assert mock_resourcesdk_repo.return_value.get_by_id.await_count == 1
    assert response.json() == {}


@pytest.mark.asyncio
async def test_delete_resource_ok():
    with mock.patch('app.api.v1.endpoints.resource.ResourceSDKRepo') as mock_resourcesdk_repo:
        mock_resourcesdk_repo.return_value.delete = mock.AsyncMock()
        mock_resourcesdk_repo.return_value.delete.return_value = Response(
            status_code=status.HTTP_204_NO_CONTENT,
        )
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.delete(
                url='/api/v1/resource/38f4563c86c24095a268dc41a9e44466/',
            )

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert mock_resourcesdk_repo.call_count == 1
    assert mock_resourcesdk_repo.return_value.delete.await_count == 1


@pytest.mark.asyncio
async def test_delete_resource_does_not_exist_error():
    with mock.patch('app.api.v1.endpoints.resource.ResourceSDKRepo') as mock_resourcesdk_repo:
        mock_resourcesdk_repo.return_value.delete = mock.AsyncMock()
        mock_resourcesdk_repo.return_value.delete.side_effect = ErrorException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "loc": [
                    "client"
                ],
                "msg": "There was an error on database client service: 'No key 38f4563c86c24095a268dasdasdc41a9e44466'",
                "type": "error"
            }
        )
        async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
            response = await test_client.delete(
                url='/api/v1/resource/38f4563c86c24095a268dasdasdc41a9e44466/',
            )

    assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
    assert mock_resourcesdk_repo.call_count == 1
    assert mock_resourcesdk_repo.return_value.delete.await_count == 1
    assert response.json() == {
        'detail': {
            'loc': [
                'client'
            ],
            'msg': "There was an error on database client service: 'No key 38f4563c86c24095a268dasdasdc41a9e44466'",
            'type': 'error'
        }
    }


@pytest.mark.asyncio
async def test_method_not_allowed():
    async with AsyncClient(app=app, base_url=f'http://{settings.PROJECT_NAME}') as test_client:
        for req in (
            partial(test_client.put),
            partial(test_client.delete),
            partial(test_client.head),
            partial(test_client.options),
        ):
            response = await req(
                url='/api/v1/resource/',
            )
            assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED
