# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from hamcrest import assert_that, contains_string, equal_to

from .helpers.base import BasePhonedIntegrationTest
from .helpers.wait_strategy import PhonedAPIWaitStrategy

FETCH_METRICS_FROM_LOOPBACK = (
    'from urllib.request import urlopen; '
    'print(urlopen("http://127.0.0.1:9498/0.1/metrics").read().decode())'
)


class TestMetrics(BasePhonedIntegrationTest):
    asset = 'default_config'
    wait_strategy = PhonedAPIWaitStrategy()

    def test_metrics_from_loopback(self):
        self.get_status_result()

        body = self.docker_exec(
            ['python', '-c', FETCH_METRICS_FROM_LOOPBACK], 'phoned'
        ).decode()

        assert_that(
            body,
            contains_string(
                'flask_http_request_duration_seconds_count'
                '{endpoint="status_plugin.status",method="GET",status="200"}'
            ),
        )

    def test_metrics_refused_from_an_authorized_subnet(self):
        response = self.get_metrics_result()

        assert_that(response.status_code, equal_to(403))
