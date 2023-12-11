# -*- coding: utf-8 -*-

from fastapi import APIRouter, Depends, Query, status

from app.domain.entities.resource import ResourceResponseList, ResourceResponse
from app.domain.use_cases.resource import EntityUseCase
from app.infra.sdk.repositories.resource import ResourceSDKRepo

router = APIRouter()


@router.get(
    path='/',
    response_model=ResourceResponseList,
)
async def get_all_resources(
        page: int = Query(
            ge=1,
            default=1,
        ),
        use_case=Depends(
            lambda: EntityUseCase(
                repo=ResourceSDKRepo(),
            )
        ),
) -> ResourceResponseList:
    return await use_case.get_all(page)


@router.get(
    path='/{resource_id}/',
    response_model=ResourceResponse,
)
async def get_resource_by_id(
        resource_id: str,
        use_case=Depends(
            lambda: EntityUseCase(
                repo=ResourceSDKRepo(),
            )
        ),
) -> ResourceResponse:
    return await use_case.get_by_id(
        resource_id=resource_id,
    )


@router.delete(
    path='/{resource_id}/',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_resource_by_id(
        resource_id: str,
        use_case=Depends(
            lambda: EntityUseCase(
                repo=ResourceSDKRepo(),
            )
        ),
) -> None:
    return await use_case.delete_by_id(
        resource_id=resource_id,
    )
