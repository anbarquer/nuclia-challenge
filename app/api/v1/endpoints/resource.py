# -*- coding: utf-8 -*-

from fastapi import APIRouter, Depends, Query, status, Body

from app.domain.entities.resource import ResourceResponseList, ResourceResponse, ResourceRequest
from app.domain.use_cases.resource import EntityUseCase
from app.infra.sdk.repositories.resource import ResourceSDKRepo
from app.task.resource import task_create_resource, task_update_resource

router = APIRouter()


@router.get(
    path='/',
    response_model=ResourceResponseList,
)
async def get_all_resources(
    page: int = Query(
        ge=0,
        default=0,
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
    response_model=ResourceResponse | dict,
)
async def get_resource_by_id(
    resource_id: str,
    use_case=Depends(
        lambda: EntityUseCase(
            repo=ResourceSDKRepo(),
        )
    ),
) -> ResourceResponse | dict:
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


@router.post(
    path='/',
    status_code=status.HTTP_201_CREATED,
)
async def create_resource(
    resource: ResourceRequest = Body(...),
) -> None:
    task_create_resource.apply_async(
        (resource.text,)
    )


@router.patch(
    path='/{resource_id}/',
    status_code=status.HTTP_204_NO_CONTENT,
)
def update_resource(
    resource_id: str,
    resource: ResourceRequest = Body(...),
) -> None:
    task_update_resource.apply_async(
        (resource_id, resource.text,)
    )
