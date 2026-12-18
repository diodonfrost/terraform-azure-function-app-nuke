"""Shared fixtures for the nuke function unit tests."""

from unittest.mock import MagicMock

import pytest


@pytest.fixture
def resource_client():
    """Return a mocked ResourceManagementClient."""
    return MagicMock()


@pytest.fixture(autouse=True)
def no_dry_run(monkeypatch):
    """Run every test with dry-run disabled unless the test enables it."""
    monkeypatch.delenv("DRY_RUN", raising=False)
