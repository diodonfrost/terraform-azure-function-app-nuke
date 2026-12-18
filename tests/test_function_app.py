"""Unit tests for the Azure Function entrypoint."""

from unittest.mock import MagicMock, patch

import function_app


def test_entrypoint_uses_one_client(monkeypatch):
    monkeypatch.setenv("CURRENT_SUBSCRIPTION_ID", "sub-id")
    monkeypatch.setenv("CURRENT_RESOURCE_GROUP", "home")
    monkeypatch.setenv("TAG_KEY", "keep")
    monkeypatch.setenv("TAG_VALUE", "true")
    with patch.object(function_app, "DefaultAzureCredential") as cred, patch.object(
        function_app, "ResourceManagementClient"
    ) as client_cls, patch.object(function_app, "NukeResourceGroup") as nuke_cls:
        function_app.schedulernuke.build().get_user_function()(
            MagicMock(past_due=False)
        )
    cred.assert_called_once_with()
    client_cls.assert_called_once()
    assert client_cls.call_args.kwargs["subscription_id"] == "sub-id"
    nuke_cls.return_value.nuke.assert_called_once_with(
        tag_key="keep", tag_value="true", exclude_rg=["home"]
    )
