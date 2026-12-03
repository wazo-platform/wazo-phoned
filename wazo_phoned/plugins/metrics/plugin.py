# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from functools import wraps

from flask import abort, request
from netaddr import IPAddress
from xivo.flask.metrics.plugin import init_flask_metrics


def verify_loopback(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if request.remote_addr and IPAddress(request.remote_addr).is_loopback():
            return func(*args, **kwargs)
        abort(403)

    return wrapper


class Plugin:
    def load(self, dependencies):
        # phoned listens on 0.0.0.0 without nginx in front
        init_flask_metrics(dependencies['api'], metrics_decorator=verify_loopback)
