output "function_app_name" {
  description = "The name of the function app"
  value       = module.nuke_dry_run.function_app_name
}

output "resource_group_to_nuke_name" {
  description = "The name of the resource group that the dry run must not delete"
  value       = azurerm_resource_group.to_nuke.name
}
