# -*- coding: utf-8 -*-

from nucliadb_models.resource import Resource, ResourceList

from app.domain.entities.resource import ResourceResponse, ResourceResponseList
from app.domain.repositories.resource import ResourceRepo
from app.infra.sdk.nucliadb import nuclia_kb_ctx, nuclia_client_ctx


class ResourceSDKRepo(ResourceRepo):
    async def get_by_id(
            self,
            resource_id: str,
    ) -> ResourceResponse | dict:
        async with nuclia_kb_ctx() as nuclia_kb:
            resource: Resource | None = await nuclia_kb.async_get(
                key=resource_id,
            )

            return ResourceResponse(**resource.dict()) if resource is not None else {}

    async def get_all(
            self,
            page: int,
    ) -> ResourceResponseList | list:
        async with nuclia_client_ctx() as nuclia_client:
            # The async method always raises a validation error for some reason and does not have pagination
            # 1 validation error for Resource\nid\n  field required (type=value_error.missing)",
            # resources_list: ResourceList = await nuclia_client.async_list_resources()

            resources_list: ResourceList = nuclia_client.list_resources(page=page)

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
        async with nuclia_client_ctx() as nuclia_client:
            await nuclia_client.async_del_resource(
                id=resource_id,
            )
