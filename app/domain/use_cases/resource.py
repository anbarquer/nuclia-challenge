# -*- coding: utf-8 -*-


from app.domain.entities.resource import ResourceResponse, ResourceResponseList
from app.domain.repositories.resource import ResourceRepo, TaskResourceRepo


class EntityUseCase(object):
    repo: ResourceRepo

    def __init__(
        self,
        repo: ResourceRepo,
    ) -> None:
        self.repo = repo

    async def get_by_id(
        self,
        resource_id: str,
    ) -> ResourceResponse | dict:
        return await self.repo.get_by_id(
            resource_id=resource_id,
        )

    async def get_all(
        self,
        page: int,
    ) -> ResourceResponseList | list:
        return await self.repo.get_all(
            page=page,
        )

    async def delete_by_id(
        self,
        resource_id: str,
    ) -> None:
        return await self.repo.delete(
            resource_id=resource_id,
        )


class TaskEntityUseCase(object):
    repo: TaskResourceRepo

    def __init__(
        self,
        repo: TaskResourceRepo,
    ) -> None:
        self.repo = repo

    def create_resource(
        self,
        text: str,
    ) -> None:
        self.repo.create(
            text=text,
        )

    def update_resource(
        self,
        resource_id: str,
        text: str,
    ) -> None:
        self.repo.update(
            resource_id=resource_id,
            text=text,
        )
