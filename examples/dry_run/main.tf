resource "random_pet" "suffix" {}

resource "azurerm_resource_group" "test" {
  name     = "test-${random_pet.suffix.id}"
  location = "swedencentral"

  tags = {
    do_not_delete = "true"
  }
}

resource "azurerm_resource_group" "to_nuke" {
  name     = "rg-to-nuke-${random_pet.suffix.id}"
  location = "swedencentral"
}

module "nuke_dry_run" {
  source = "../../"

  function_app_name             = "fpn-dry-run-${random_pet.suffix.id}"
  resource_group_name           = azurerm_resource_group.test.name
  location                      = azurerm_resource_group.test.location
  scheduler_ncrontab_expression = "0 0 22 * * 5"
  dry_run                       = true

  exclude_tags = {
    key   = "do_not_delete"
    value = "true"
  }
}

module "test_execution" {
  count  = var.test_mode ? 1 : 0
  source = "./test-execution"

  function_app_name           = module.nuke_dry_run.function_app_name
  function_app_hostname       = module.nuke_dry_run.function_app_default_hostname
  resource_group_name         = module.nuke_dry_run.resource_group_name
  resource_group_to_nuke_name = azurerm_resource_group.to_nuke.name

  depends_on = [module.nuke_dry_run]
}
