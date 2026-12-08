"""Shared RequestFactory helpers compatible with both Python 3.11/3.12 and 3.14 on Django 4.2."""

from django.contrib.auth.models import AnonymousUser
from django.contrib.messages.storage.fallback import FallbackStorage
from django.contrib.sessions.middleware import SessionMiddleware
from django.test import RequestFactory
from django.urls import resolve


class ViewRunnerMixin:
    """Provide client-like get/post helpers via RequestFactory without Client's Python 3.14 context copy issue."""

    def setUp(self):
        super().setUp()
        self.factory = RequestFactory()
        self.session_data = {}
        self.user = AnonymousUser()

    def _attach_middleware(self, request):
        middleware = SessionMiddleware(lambda req: None)
        middleware.process_request(request)
        request.session.update(self.session_data)
        request.session.save()
        request.user = self.user
        request._messages = FallbackStorage(request)
        return request

    def _dispatch(self, request):
        match = resolve(request.path_info)
        response = match.func(request, *match.args, **match.kwargs)
        self.session_data = dict(request.session.items())
        return response

    def rf_get(self, path, data=None):
        req = self.factory.get(path, data=data or {})
        self._attach_middleware(req)
        return self._dispatch(req)

    def rf_post(self, path, data=None):
        req = self.factory.post(path, data=data or {})
        self._attach_middleware(req)
        return self._dispatch(req)

