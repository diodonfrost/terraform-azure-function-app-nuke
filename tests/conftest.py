"""Shared fixtures for the nuke function unit tests."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest


def make_rg(name, tags=None, managed_by=None):
    """Build a fake resource group as returned by the Azure SDK."""
    return SimpleNamespace(name=name, tags=tags, managed_by=managed_by)


@pytest.fixture
def resource_client():
    """Return a mocked ResourceManagementClient."""
    return MagicMock()
