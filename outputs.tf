output "resource_group_name" {
  description = "The name of the resource group"
  value       = var.resource_group_name
}

output "storage_account_id" {
  description = "The ID of the storage account"
  value       = azurerm_storage_account.this.id
}

output "storage_account_name" {
  description = "The name of the storage account"
  value       = azurerm_storage_account.this.name
}

output "service_plan_id" {
  description = "The ID of the service plan"
  value       = azurerm_service_plan.this.id
}

output "service_plan_name" {
  description = "The name of the service plan"
  value       = azurerm_service_plan.this.name
}

output "function_app_id" {
  description = "The ID of the function app"
  value       = azurerm_linux_function_app.this.id
}

output "function_app_default_hostname" {
  description = "The default hostname of the function app"
  value       = azurerm_linux_function_app.this.default_hostname
}

output "function_app_name" {
  description = "The name of the function app"
  value       = azurerm_linux_function_app.this.name
}

output "diagnostic_settings_name" {
  description = "The name of the diagnostic setting, or null when diagnostic settings are disabled"
  value       = try(azurerm_monitor_diagnostic_setting.this[0].name, null)
}

output "diagnostic_settings_target_resource_id" {
  description = "The ID of the resource monitored by the diagnostic setting, or null when diagnostic settings are disabled"
  value       = try(azurerm_monitor_diagnostic_setting.this[0].target_resource_id, null)
}
