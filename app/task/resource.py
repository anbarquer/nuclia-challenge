# -*- coding: utf-8 -*-

from app.core.config import settings
from app.core.exception import TaskErrorException
from app.core.extension import queue
from app.domain.use_cases.resource import TaskEntityUseCase
from app.infra.sdk.repositories.resource import TaskResourceSDKRepo

use_case: TaskEntityUseCase = TaskEntityUseCase(
    repo=TaskResourceSDKRepo(),
)


@queue.task(
    autoretry_for=(
        TaskErrorException,
    ),
    retry_kwargs={
        'max_retries': settings.MAX_RETRIES
    }
)
def task_create_resource(
    text: str,
) -> None:
    use_case.create_resource(
        text=text,
    )


@queue.task(
    autoretry_for=(
        TaskErrorException,
    ),
    retry_kwargs={
        'max_retries': settings.MAX_RETRIES
    }
)
def task_update_resource(
    resource_id: str,
    text: str,
) -> None:
    use_case.update_resource(
        resource_id=resource_id,
        text=text,
    )
