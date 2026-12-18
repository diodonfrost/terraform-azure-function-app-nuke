"""Unit tests for the dry-run decorator."""

import logging
from unittest.mock import MagicMock

import pytest

from schedulernuke.decorators import skip_on_dry_run


class Target:
    """Minimal class using the decorator."""

    def __init__(self):
        self.calls = MagicMock(return_value="result")

    @skip_on_dry_run
    def process(self, resource_id, action):
        return self.calls(resource_id, action)


@pytest.mark.parametrize("value", ["true", "TRUE", "True"])
def test_dry_run_skips_and_logs(monkeypatch, caplog, value):
    monkeypatch.setenv("DRY_RUN", value)
    target = Target()
    with caplog.at_level(logging.INFO):
        assert target.process("rg-1", "delete resource group") is None
    target.calls.assert_not_called()
    assert "[DRY-RUN] Would delete resource group: rg-1" in caplog.text


@pytest.mark.parametrize("value", [None, "false", "", "yes", "1"])
def test_without_dry_run_calls_the_method(monkeypatch, value):
    if value is not None:
        monkeypatch.setenv("DRY_RUN", value)
    target = Target()
    assert target.process("rg-1", "delete resource group") == "result"
    target.calls.assert_called_once_with("rg-1", "delete resource group")


def test_wrapper_keeps_the_method_metadata():
    assert Target.process.__name__ == "process"
