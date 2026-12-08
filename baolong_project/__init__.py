"""BaoLong_Nhom2 Django project package."""

import sys


def _patch_django42_py314_context_copy():
    """Backport Django's Python 3.14 fix for BaseContext.__copy__ so Django Admin templates render cleanly."""
    if sys.version_info < (3, 14):
        return
    try:
        from django.template.context import BaseContext
    except Exception:
        return

    if getattr(BaseContext.__copy__, "_baolong_py314_patched", False):
        return

    def _safe_base_context_copy(self):
        duplicate = self.__class__.__new__(self.__class__)
        duplicate.__dict__ = self.__dict__.copy()
        duplicate.dicts = self.dicts[:]
        return duplicate

    _safe_base_context_copy._baolong_py314_patched = True
    BaseContext.__copy__ = _safe_base_context_copy


_patch_django42_py314_context_copy()
