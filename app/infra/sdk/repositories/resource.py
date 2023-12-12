# -*- coding: utf-8 -*-

import asyncio

from nucliadb_models.resource import Resource, ResourceList

from app.core.config import settings
from app.core.extension import encoder
from app.domain.entities.resource import ResourceResponse, ResourceResponseList
from app.domain.repositories.resource import ResourceRepo, TaskResourceRepo
from app.infra.sdk.nucliadb import async_nuclia_kb_ctx, async_nuclia_client_ctx, nuclia_kb_ctx


class ResourceSDKRepo(ResourceRepo):
    async def get_by_id(
        self,
        resource_id: str,
    ) -> ResourceResponse | dict:
        async with async_nuclia_kb_ctx() as nuclia_kb:
            resource: Resource | None = await nuclia_kb.async_get(
                key=resource_id,
            )

            return ResourceResponse(**resource.dict()) if resource is not None else {}

    async def get_all(
        self,
        page: int,
    ) -> ResourceResponseList | list:
        async with async_nuclia_client_ctx() as nuclia_client:
            # The async method always raises a validation error for some reason and does not have pagination
            # 1 validation error for Resource\nid\n  field required (type=value_error.missing)",
            # resources_list: ResourceList = await nuclia_client.async_list_resources()

            # we'll use a workaround with the blocking version
            # https://stackoverflow.com/questions/66294024/how-to-call-synchronous-functions-from-async-functions-in-safe-manner
            loop = asyncio.get_event_loop()
            get_resources_task = loop.run_in_executor(None, nuclia_client.list_resources, page)
            resources_list: ResourceList = await get_resources_task

            # https://stackoverflow.com/questions/55762673/how-to-parse-list-of-models-with-pydantic
            # In this thread it being said that this is a more clean and performant way to serialize objects
            return ResourceResponseList.parse_obj(
                [ResourceResponse(**resource.dict()) for resource in resources_list.resources]
                if resources_list.resources else []
            )

    async def delete(
        self,
        resource_id: str,
    ) -> None:
        async with async_nuclia_client_ctx() as nuclia_client:
            await nuclia_client.async_del_resource(
                id=resource_id,
            )


class TaskResourceSDKRepo(TaskResourceRepo):

    def create(
        self,
        text: str,
    ) -> None:
        with nuclia_kb_ctx() as nuclia_kb:
            nuclia_kb.upload(
                text=text,
                vectors={
                    settings.NUCLIADB_SENTENCE_TRANSFORMER_MODEL: encoder.encode([text])[0]
                }
            )

    def update(
        self,
        resource_id: str,
        text: str,
    ) -> None:
        with nuclia_kb_ctx() as nuclia_kb:
            nuclia_kb.update_resource(
                resource=nuclia_kb.get(
                    key=resource_id,
                ),
                text=text,
            )
