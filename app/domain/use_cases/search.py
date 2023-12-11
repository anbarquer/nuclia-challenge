# -*- coding: utf-8 -*-


from app.domain.entities.resource import ResourceResponse
from app.domain.repositories.search import SearchRepo


class SearchUseCase(object):
    repo: SearchRepo

    def __init__(
            self,
            repo: SearchRepo,
    ) -> None:
        self.repo = repo

    async def search(
            self,
            query: str,
    ) -> ResourceResponse | dict:
        return await self.repo.search(
            query=query,
        )
