"""Unit tests for the resource group nuke logic."""

from conftest import make_rg

from schedulernuke.nuke_resource_groups import NukeResourceGroup


def deleted(resource_client):
    """Return the names of the resource groups passed to begin_delete."""
    return [
        c.kwargs["resource_group_name"]
        for c in resource_client.resource_groups.begin_delete.call_args_list
    ]


def test_deletes_untagged_and_keeps_tagged(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("untagged"),
        make_rg("other-tag", {"env": "dev"}),
        make_rg("kept", {"keep": "true", "env": "dev"}),
    ]
    NukeResourceGroup(resource_client).nuke("keep", "true", exclude_rg=[])
    assert deleted(resource_client) == ["untagged", "other-tag"]


def test_skips_excluded_resource_group(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("home"),
        make_rg("victim"),
    ]
    NukeResourceGroup(resource_client).nuke("keep", "true", exclude_rg=["home"])
    assert deleted(resource_client) == ["victim"]


def test_wrong_tag_value_is_deleted(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("rg", {"keep": "false"})
    ]
    NukeResourceGroup(resource_client).nuke("keep", "true", exclude_rg=[])
    assert deleted(resource_client) == ["rg"]
