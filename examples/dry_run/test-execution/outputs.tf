output "identity_to_nuke_id" {
  description = "The ID of the identity inside the resource group to nuke, read after the function ran"
  value       = data.azurerm_user_assigned_identity.to_nuke.id
}
