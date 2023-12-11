# -*- coding: utf-8 -*-

import logging
from logging.config import dictConfig

from celery import Celery

from app.core.config import logging_config, settings

dictConfig(logging_config.dict())
logger = logging.getLogger(settings.PROJECT_NAME)

queue: Celery = Celery(
    f'celery-{settings.PROJECT_NAME}',
    broker=f'redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/{settings.BROKER_DB}',
    backend=f'redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}/{settings.BACKEND_DB}',
)

if settings.NUCLIADB_ENCODER_NEEDED:
    from sentence_transformers import SentenceTransformer

    encoder = SentenceTransformer(settings.NUCLIADB_SENTENCE_TRANSFORMER_MODEL)

queue.autodiscover_tasks(settings.TASKS)
