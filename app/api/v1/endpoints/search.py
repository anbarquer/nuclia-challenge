# -*- coding: utf-8 -*-

from fastapi import APIRouter, Depends

from app.domain.entities.resource import ResourceResponseList
from app.domain.entities.search import SearchRequest
from app.domain.use_cases.search import SearchUseCase
from app.infra.sdk.repositories.search import SearchSDKRepo

router = APIRouter()


@router.post(
    path='/',
    response_model=ResourceResponseList,
)
async def perform_search(
        question: SearchRequest,
        use_case=Depends(
            lambda: SearchUseCase(
                repo=SearchSDKRepo(),
            )
        )
) -> ResourceResponseList:
    return await use_case.search(
        query=question.query,
    )
