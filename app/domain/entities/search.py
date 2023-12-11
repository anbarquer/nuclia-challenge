# -*- coding: utf-8 -*-

from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str

    class Config:
        schema_extra: dict = {
            'examples': [
                {
                    'query': 'Who was president of United States During WWII?',
                }
            ]
        }
