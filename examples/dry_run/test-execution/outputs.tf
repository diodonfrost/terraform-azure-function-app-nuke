output "resource_group_to_nuke_name" {
  description = "The name of the resource group to nuke, read after the function ran"
  value       = data.azurerm_resource_group.to_nuke.name
}
