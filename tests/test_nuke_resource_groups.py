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


def test_tag_key_is_case_insensitive(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("upper-key", {"KEEP": "true"}),
        make_rg("mixed-key", {"Keep": "true"}),
    ]
    NukeResourceGroup(resource_client).nuke("keep", "true", exclude_rg=[])
    assert deleted(resource_client) == []


def test_tag_value_is_case_sensitive(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("rg", {"keep": "True"})
    ]
    NukeResourceGroup(resource_client).nuke("keep", "true", exclude_rg=[])
    assert deleted(resource_client) == ["rg"]


def test_excluded_resource_group_name_is_case_insensitive(resource_client):
    resource_client.resource_groups.list.return_value = [make_rg("My-Home-RG")]
    NukeResourceGroup(resource_client).nuke(
        "keep", "true", exclude_rg=["my-home-rg"]
    )
    assert deleted(resource_client) == []


def test_no_exclude_tag_deletes_all_but_excluded(resource_client):
    resource_client.resource_groups.list.return_value = [
        make_rg("home"),
        make_rg("tagged", {"keep": "true"}),
        make_rg("untagged"),
    ]
    NukeResourceGroup(resource_client).nuke(None, "", exclude_rg=["home"])
    assert deleted(resource_client) == ["tagged", "untagged"]
