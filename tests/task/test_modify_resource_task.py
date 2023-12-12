# -*- coding: utf-8 -*-

from unittest import mock

import pytest

from app.core.exception import TaskErrorException
from app.task.resource import task_update_resource


def test_modify_resource_ok(celery_config):
    with mock.patch('app.infra.sdk.nucliadb.get_or_create', return_value=mock.MagicMock()) as mock_kb_ctx:
        mock_kb_ctx.update_resource = mock.MagicMock()
        mock_kb_ctx.get = mock.MagicMock()
        mock_kb_ctx.update_resource.return_value = None
        task_update_resource(
            resource_id='as87d98as7d987as98d7asd',
            text='This is a test',
        )

    assert mock_kb_ctx.call_count == 1
    assert mock_kb_ctx.return_value.update_resource.call_count == 1
    assert mock_kb_ctx.return_value.get.call_count == 1


def test_modify_resource_id_not_found(celery_config):
    with mock.patch('app.infra.sdk.nucliadb.get_or_create',
                    side_effect=Exception('\'NoneType\' object has no attribute \'id\'')) as mock_kb_ctx:
        with pytest.raises(TaskErrorException) as exc_info:
            task_update_resource(
                resource_id='this does not exist',
                text='This is a test',
            )

    err, *_ = exc_info.value.args
    assert mock_kb_ctx.call_count == 1
    assert err == [
        {
            'loc': [
                'kb'
            ],
            'msg': "There was an error on knowledge box service: 'NoneType' object has no attribute 'id'",
            'type': 'error'
        }
    ]
