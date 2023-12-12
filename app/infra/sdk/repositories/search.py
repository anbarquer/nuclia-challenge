# -*- coding: utf-8 -*-

from nucliadb_models.search import KnowledgeboxSearchResults
from nucliadb_sdk.client import FindRequest

from app.domain.entities.resource import ResourceResponse, ResourceResponseList
from app.domain.repositories.search import SearchRepo
from app.infra.sdk.nucliadb import async_nuclia_client_ctx


class SearchSDKRepo(SearchRepo):
    async def search(
            self,
            query: str,
    ) -> ResourceResponseList:
        async with async_nuclia_client_ctx() as nuclia_client:
            resources_list: KnowledgeboxSearchResults = await nuclia_client.async_search(
                FindRequest(query=query)
            )

            # https://stackoverflow.com/questions/55762673/how-to-parse-list-of-models-with-pydantic
            # In this thread it being said that this is a more clean and performant way to serialize objects
            return ResourceResponseList.parse_obj(
                [ResourceResponse(**value.dict()) for _, value in resources_list.resources.items()]
                if resources_list.resources else []
            )
