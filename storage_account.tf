resource "random_id" "storage_suffix" {
  byte_length = 4
}

resource "azurerm_storage_account" "this" {
  name                     = local.generated_storage_name
  resource_group_name      = var.resource_group_name
  location                 = var.location
  account_tier             = "Standard"
  account_replication_type = "LRS"

  min_tls_version                 = "TLS1_2"
  https_traffic_only_enabled      = true
  allow_nested_items_to_be_public = false

  tags = var.tags
}
