"""Unit tests for the dry-run mode of the resource group nuke."""

import logging

from helpers import make_rg

from schedulernuke.nuke_resource_groups import NukeResourceGroup


def test_dry_run_deletes_nothing_and_logs_targets(resource_client, monkeypatch, caplog):
    monkeypatch.setenv("DRY_RUN", "true")
    resource_client.resource_groups.list.return_value = [
        make_rg("home"),
        make_rg("kept", {"keep": "true"}),
        make_rg("victim"),
    ]
    with caplog.at_level(logging.INFO):
        NukeResourceGroup(resource_client).nuke("keep", "true", exclude_rg=["home"])
    resource_client.resource_groups.begin_delete.assert_not_called()
    assert "[DRY-RUN] Would delete resource group: victim" in caplog.text
    assert "Skipping resource group: home" in caplog.text
    assert "kept" not in caplog.text
    assert "Deleting resource group" not in caplog.text
