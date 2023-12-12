# -*- coding: utf-8 -*-

from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1)

    class Config:
        schema_extra: dict = {
            'examples': [
                {
                    'query': 'Who was president of United States During WWII?',
                }
            ]
        }
