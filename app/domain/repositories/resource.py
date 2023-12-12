# -*- coding: utf-8 -*-

from abc import ABCMeta, abstractmethod
from typing import Any


class ResourceRepo(metaclass=ABCMeta):
    @abstractmethod
    async def get_by_id(
        self,
        *args,
        **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def get_all(
        self,
        *args,
        **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    async def delete(
        self,
        *args,
        **kwargs,
    ) -> Any:
        raise NotImplementedError


class TaskResourceRepo(metaclass=ABCMeta):
    @abstractmethod
    def create(
        self,
        *args,
        **kwargs,
    ) -> Any:
        raise NotImplementedError

    @abstractmethod
    def update(
        self,
        *args,
        **kwargs,
    ) -> Any:
        raise NotImplementedError
