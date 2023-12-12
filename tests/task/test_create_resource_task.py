# -*- coding: utf-8 -*-

from unittest import mock

import pytest

from app.core.config import settings
from app.core.exception import TaskErrorException
from app.task.resource import task_create_resource


def test_create_resource_ok(celery_config):
    with mock.patch('app.infra.sdk.nucliadb.get_or_create', return_value=mock.MagicMock()) as mock_kb_ctx:
        with mock.patch('app.infra.sdk.repositories.resource.encoder') as mock_encoder:
            mock_encoder.encode = mock.MagicMock()
            mock_encoder.encode.return_value = [1, 2, 3]
            mock_kb_ctx.upload = mock.MagicMock()
            task_create_resource(
                text='This is a test',
            )

    assert mock_kb_ctx.call_count == 1
    assert mock_kb_ctx.return_value.upload.call_count == 1
    assert mock_encoder.encode.call_count == 1


def test_create_resource_db_conn_error(celery_config):
    settings.NUCLIADB_BASE_URL = 'http://this-url-does-not-exist:8080'
    with mock.patch('app.infra.sdk.nucliadb.get_or_create',
                    side_effect=Exception(
                        '"HTTPConnectionPool(host=\'this-url-does-not-exist\', port=8080):'
                        ' Max retries exceeded with url: /api/v1/kb/s/nuclia-code-testing-kb')) as mock_kb_ctx:
        with pytest.raises(TaskErrorException) as exc_info:
            task_create_resource(
                text='This is a test',
            )

    err, *_ = exc_info.value.args
    assert mock_kb_ctx.call_count == 1
    assert err == [
        {
            'loc': [
                'kb'
            ],
            'msg': 'There was an error on knowledge box service: '
                   '"HTTPConnectionPool(host=\'this-url-does-not-exist\', port=8080): '
                   'Max retries exceeded with url: /api/v1/kb/s/nuclia-code-testing-kb',
            'type': 'error'
        }
    ]
