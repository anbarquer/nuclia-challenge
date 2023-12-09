# -*- coding: utf-8 -*-

import os
from ast import literal_eval
from typing import Union, Optional
from pydantic import BaseModel, AnyHttpUrl
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Base
    MIGRATE_USERS: bool = os.environ.get('MIGRATE_USERS', 'True')
    PROJECT_NAME: str = os.environ.get('PROJECT_NAME', 'nuclia-challenge')
    API_PREFIX: str = os.environ.get('API_PREFIX', '/api/v1')
    API_PORT: int = int(os.environ.get('API_PORT', '5000'))
    OPENAPI_URL: str = os.environ.get('OPENAPI_URL', '/openapi.json')
    BACKEND_CORS_ORIGINS: list[Union[AnyHttpUrl | str]] = literal_eval(os.environ.get('BACKEND_CORS_ORIGINS', '["*"]'))
    HEALTH_CHECK_ENDPOINT: str = os.environ.get('HEALTH_CHECK_ENDPOINT', '/health-check/')

    # Celery
    REDIS_HOST: str = os.environ.get(
        'REDIS_HOST',
        'redis',
    )
    REDIS_PORT: str = os.environ.get(
        'REDIS_PORT',
        '6379'
    )
    BACKEND_DB: str = os.environ.get('BACKEND_DB', '11')
    BROKER_DB: str = os.environ.get('BROKER_DB', '11')
    BROKER_URL: str = os.environ.get(
        'BROKER_URL',
        'redis://{host}/{database}'
    )

    MAX_RETRIES: int = int(os.environ.get('MAX_RETRIES', '5'))
    TASKS: list[str] = literal_eval(os.environ.get(
        'TASKS',
        '["app.task.account.task_change_account_state", "app.task.account.task_change_account_username"]'
    ))


settings = Settings()


class LogConfig(BaseModel):
    LOGGER_NAME: str = settings.PROJECT_NAME
    LOG_FORMAT: str = '%(levelprefix)s%(name)s:%(asctime)s:%(filename)s:%(lineno)d:%(message)s'
    LOG_LEVEL: str = os.environ.get('LOG_LEVEL', 'DEBUG')

    # Logging config
    version = 1
    disable_existing_loggers = False
    formatters = {
        'default': {
            '()': 'uvicorn.logging.DefaultFormatter',
            'fmt': LOG_FORMAT,
            'datefmt': '%Y-%m-%d %H:%M:%S',
        },
    }
    handlers = {
        'default': {
            'formatter': 'default',
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stderr',
        },
        'logfile': {
            'formatter': 'default',
            'class': 'logging.FileHandler',
            'filename': f'../{LOGGER_NAME}.log',
            'mode': 'a+',
            'delay': True,
        },
    }
    loggers = {
        settings.PROJECT_NAME: {
            'handlers': [
                'default',
            ],
            'level': LOG_LEVEL
        },
        'cli': {
            'handlers': [
                'default',
                'logfile'
            ],
            'level': LOG_LEVEL
        },
    }


logging_config = LogConfig()