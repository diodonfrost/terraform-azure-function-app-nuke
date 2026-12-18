run "create_test_infrastructure" {
  command = apply

  variables {
    test_mode = true
  }

  assert {
    condition     = module.nuke_dry_run.function_app_name == "fpn-dry-run-${random_pet.suffix.id}"
    error_message = "Invalid function app name"
  }

  assert {
    condition     = module.test_execution[0].identity_to_nuke_id == azurerm_user_assigned_identity.to_nuke.id
    error_message = "The resource group to nuke was deleted despite the dry-run mode"
  }
}
