# -*- coding: utf-8 -*-

from datetime import datetime

from pydantic import BaseModel, Field


class ResourceRequest(BaseModel):
    text: str = Field(..., min_length=1)

    class Config:
        schema_extra: dict = {
            'examples': [
                {
                    'text': 'This is a text example',
                }
            ]
        }


class ResourceRequestList(BaseModel):
    __root__: list[ResourceRequest]

    class Config:
        schema_extra: dict = {
            'examples': [
                [
                    {
                        'text': 'This is a text example',
                    },
                    {
                        'text': 'This is a text example',
                    },
                    {
                        'text': 'This is a text example',
                    }
                ]
            ]
        }


class ResourceResponse(BaseModel):
    id: str
    slug: str
    title: str
    summary: str
    icon: str
    layout: str
    thumbnail: str
    metadata: dict
    usermetadata: dict
    computedmetadata: dict
    created: datetime
    modified: datetime
    last_seqid: int
    last_account_seq: int | None
    summary: str
    queue: str
    origin: dict | None
    extra: dict | None
    relations: list | None
    data: dict | None

    class Config:
        schema_extra: dict = {
            'examples': [
                {
                    'id': '7579aa04fdbb47a0999154d369127fb4',
                    'slug': '7579aa04fdbb47a0999154d369127fb4',
                    'title': '7579aa04fdbb47a0999154d369127fb4',
                    'summary': 'hello, world',
                    'icon': 'text/plain',
                    'layout': '',
                    'thumbnail': '',
                    'metadata': {},
                    'usermetadata': {},
                    'computedmetadata': {},
                    'created': '2023-12-10 15:34:59.787218',
                    'modified': '2023-12-10 15:34:59.787233',
                    'last_seqid': 1920926,
                    'last_account_seq': 208739,
                    'queue': 'shared',
                    'origin': {},
                    'extra': {},
                    'relations': [],
                    'data': {}
                }
            ]
        }


class ResourceResponseList(BaseModel):
    __root__: list[ResourceResponse] = []

    class Config:
        schema_extra: dict = {
            'examples': [
                [
                    {
                        'id': '7579aa04fdbb47a0999154d369127fb4',
                        'slug': '7579aa04fdbb47a0999154d369127fb4',
                        'title': '7579aa04fdbb47a0999154d369127fb4',
                        'summary': 'hello, world',
                        'icon': 'text/plain',
                        'layout': '',
                        'thumbnail': '',
                        'metadata': {},
                        'usermetadata': {},
                        'computedmetadata': {},
                        'created': '2023-12-10 15:34:59.787218',
                        'modified': '2023-12-10 15:34:59.787233',
                        'last_seqid': 1920926,
                        'last_account_seq': 208739,
                        'queue': 'shared',
                        'origin': {},
                        'extra': {},
                        'relations': [],
                        'data': {}
                    }
                ]
            ]
        }
