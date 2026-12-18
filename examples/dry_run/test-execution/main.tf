data "azurerm_function_app_host_keys" "this" {
  name                = var.function_app_name
  resource_group_name = var.resource_group_name
}

resource "terraform_data" "invoke_function" {
  provisioner "local-exec" {
    command = "python3 ${path.module}/invoke_function.py ${var.function_app_hostname} schedulernuke"

    environment = {
      FUNCTION_MASTER_KEY = data.azurerm_function_app_host_keys.this.primary_key
    }
  }
}

# Reading a resource inside the group fails if the group was deleted, or is
# being deleted, by the function.
data "azurerm_user_assigned_identity" "to_nuke" {
  name                = var.identity_to_nuke_name
  resource_group_name = var.resource_group_to_nuke_name

  depends_on = [terraform_data.invoke_function]
}
