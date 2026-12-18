"""Unit tests for the error handling of the resource group nuke."""

import logging
from unittest.mock import MagicMock

import pytest
from azure.core.exceptions import HttpResponseError, ResourceExistsError
from helpers import make_rg

from schedulernuke.nuke_resource_groups import (
    NukeResourceGroup,
    ResourceGroupDeletionError,
)


def poller(done=True, error=None):
    """Build a fake LROPoller."""
    p = MagicMock()
    p.done.return_value = done
    if error is not None:
        p.result.side_effect = error
    return p


def test_failure_does_not_stop_other_deletions(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("locked"),
        make_rg("ok"),
    ]
    ok = poller()
    resource_client.resource_groups.begin_delete.side_effect = [
        ResourceExistsError("ScopeLocked"),
        ok,
    ]
    with pytest.raises(ResourceGroupDeletionError) as exc:
        NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=[])
    assert list(exc.value.failures) == ["locked"]
    ok.result.assert_called_once()


def test_non_azure_error_does_not_stop_other_deletions(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("boom"),
        make_rg("ok"),
    ]
    resource_client.resource_groups.begin_delete.side_effect = [
        ValueError("unexpected"),
        poller(),
    ]
    with pytest.raises(ResourceGroupDeletionError) as exc:
        NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=[])
    assert list(exc.value.failures) == ["boom"]
    assert resource_client.resource_groups.begin_delete.call_count == 2


def test_asynchronous_failure_is_reported(resource_client):
    resource_client.resource_groups.list.return_value = [make_rg("rg")]
    resource_client.resource_groups.begin_delete.return_value = poller(
        error=HttpResponseError("dependency error")
    )
    with pytest.raises(ResourceGroupDeletionError) as exc:
        NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=[])
    assert "rg" in str(exc.value)


def test_deletion_still_running_is_not_a_failure(resource_client, caplog):
    resource_client.resource_groups.list.return_value = [make_rg("slow")]
    slow = poller(done=False)
    resource_client.resource_groups.begin_delete.return_value = slow
    with caplog.at_level(logging.INFO):
        NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=[], wait_timeout=0)
    slow.wait.assert_called_once_with(timeout=0.0)
    slow.result.assert_not_called()
    assert "still in progress" in caplog.text


def test_successful_run_logs_and_does_not_raise(resource_client, caplog):
    resource_client.resource_groups.list.return_value = [
        make_rg("home"),
        make_rg("rg"),
    ]
    resource_client.resource_groups.begin_delete.return_value = poller()
    with caplog.at_level(logging.INFO):
        NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=["home"])
    assert "Skipping resource group: home" in caplog.text
    assert "Deleted resource group: rg" in caplog.text


def test_listing_failure_propagates(resource_client):
    resource_client.resource_groups.list.side_effect = HttpResponseError("403")
    with pytest.raises(HttpResponseError):
        NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=[])


def test_polling_failure_in_wait_is_reported(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("broken"),
        make_rg("ok"),
    ]
    broken = poller()
    broken.wait.side_effect = HttpResponseError("polling failed")
    ok = poller()
    resource_client.resource_groups.begin_delete.side_effect = [broken, ok]
    with pytest.raises(ResourceGroupDeletionError) as exc:
        NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=[])
    assert list(exc.value.failures) == ["broken"]
    ok.result.assert_called_once()


def test_wait_deadline_is_shared_and_counted_from_the_start(
    resource_client, monkeypatch
):
    clock = iter([100.0, 130.0, 170.0])
    monkeypatch.setattr(
        "schedulernuke.nuke_resource_groups.time.monotonic", lambda: next(clock)
    )
    resource_client.resource_groups.list.return_value = [
        make_rg("first"),
        make_rg("second"),
    ]
    first, second = poller(), poller()
    resource_client.resource_groups.begin_delete.side_effect = [first, second]
    NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=[], wait_timeout=60)
    # Deadline = 100 + 60. The first wait starts at 130, the second at 170.
    first.wait.assert_called_once_with(timeout=30.0)
    second.wait.assert_called_once_with(timeout=0.0)
