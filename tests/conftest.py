"""Shared fixtures for the nuke function unit tests."""

from unittest.mock import MagicMock

import pytest


@pytest.fixture
def resource_client():
    """Return a mocked ResourceManagementClient."""
    return MagicMock()
