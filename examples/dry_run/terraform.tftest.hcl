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
    condition     = module.test_execution[0].resource_group_to_nuke_name == azurerm_resource_group.to_nuke.name
    error_message = "The resource group to nuke was deleted despite the dry-run mode"
  }
}
