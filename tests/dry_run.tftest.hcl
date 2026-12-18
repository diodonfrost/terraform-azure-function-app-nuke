# Offline test: every provider is mocked, no Azure credentials are needed.

mock_provider "azurerm" {
  mock_data "azurerm_subscription" {
    defaults = {
      id              = "/subscriptions/00000000-0000-0000-0000-000000000000"
      subscription_id = "00000000-0000-0000-0000-000000000000"
    }
  }
}

mock_provider "random" {}

variables {
  function_app_name   = "fn-dry-run-test"
  resource_group_name = "rg-dry-run-test"
  location            = "swedencentral"
}

run "dry_run_is_disabled_by_default" {
  command = plan

  assert {
    condition     = azurerm_linux_function_app.this.app_settings["DRY_RUN"] == "false"
    error_message = "DRY_RUN must be 'false' by default"
  }
}

run "dry_run_enabled" {
  command = plan

  variables {
    dry_run = true
  }

  assert {
    condition     = azurerm_linux_function_app.this.app_settings["DRY_RUN"] == "true"
    error_message = "DRY_RUN must be 'true' when dry_run is enabled"
  }
}

run "dry_run_null_falls_back_to_default" {
  command = plan

  variables {
    dry_run = null
  }

  assert {
    condition     = azurerm_linux_function_app.this.app_settings["DRY_RUN"] == "false"
    error_message = "A null dry_run must fall back to 'false'"
  }
}
