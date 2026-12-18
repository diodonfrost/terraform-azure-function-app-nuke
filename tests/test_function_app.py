"""Unit tests for the Azure Function entrypoint."""

from unittest.mock import MagicMock, patch

import pytest

import function_app
from schedulernuke.nuke_resource_groups import ResourceGroupDeletionError


def test_entrypoint_uses_one_client(monkeypatch):
    monkeypatch.setenv("CURRENT_SUBSCRIPTION_ID", "sub-id")
    monkeypatch.setenv("CURRENT_RESOURCE_GROUP", "home")
    monkeypatch.setenv("TAG_KEY", "keep")
    monkeypatch.setenv("TAG_VALUE", "true")
    with (
        patch.object(function_app, "DefaultAzureCredential") as cred,
        patch.object(function_app, "ResourceManagementClient") as client_cls,
        patch.object(function_app, "NukeResourceGroup") as nuke_cls,
    ):
        function_app.schedulernuke.build().get_user_function()(
            MagicMock(past_due=False)
        )
    cred.assert_called_once_with()
    client_cls.assert_called_once()
    assert client_cls.call_args.kwargs["subscription_id"] == "sub-id"
    nuke_cls.return_value.nuke.assert_called_once_with(
        tag_key="keep", tag_value="true", exclude_rg=["home"]
    )


def test_entrypoint_without_exclude_tags(monkeypatch):
    monkeypatch.setenv("CURRENT_SUBSCRIPTION_ID", "sub-id")
    monkeypatch.setenv("CURRENT_RESOURCE_GROUP", "home")
    monkeypatch.delenv("TAG_KEY", raising=False)
    monkeypatch.delenv("TAG_VALUE", raising=False)
    with (
        patch.object(function_app, "DefaultAzureCredential"),
        patch.object(function_app, "ResourceManagementClient"),
        patch.object(function_app, "NukeResourceGroup") as nuke_cls,
    ):
        function_app.schedulernuke.build().get_user_function()(
            MagicMock(past_due=False)
        )
    nuke_cls.return_value.nuke.assert_called_once_with(
        tag_key=None, tag_value="", exclude_rg=["home"]
    )


def test_timer_binding_metadata():
    functions = function_app.app.get_functions()
    assert [f.get_function_name() for f in functions] == ["schedulernuke"]
    (binding,) = functions[0].get_bindings()
    assert binding.type == "timerTrigger"
    assert binding.schedule == "%ScheduleAppSetting%"
    assert binding.use_monitor is True
    assert binding.run_on_startup is False


def test_entrypoint_propagates_deletion_errors(monkeypatch):
    monkeypatch.setenv("CURRENT_SUBSCRIPTION_ID", "sub-id")
    monkeypatch.setenv("CURRENT_RESOURCE_GROUP", "home")
    error = ResourceGroupDeletionError({"locked": Exception("ScopeLocked")})
    with (
        patch.object(function_app, "DefaultAzureCredential"),
        patch.object(function_app, "ResourceManagementClient"),
        patch.object(function_app, "NukeResourceGroup") as nuke_cls,
    ):
        nuke_cls.return_value.nuke.side_effect = error
        with pytest.raises(ResourceGroupDeletionError):
            function_app.schedulernuke.build().get_user_function()(
                MagicMock(past_due=False)
            )
