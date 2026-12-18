variable "function_app_name" {
  description = "The name of the function app to invoke"
  type        = string
}

variable "function_app_hostname" {
  description = "The default hostname of the function app to invoke"
  type        = string
}

variable "resource_group_name" {
  description = "The resource group of the function app"
  type        = string
}

variable "resource_group_to_nuke_name" {
  description = "The resource group that the dry run must not delete"
  type        = string
}

variable "identity_to_nuke_name" {
  description = "A user assigned identity inside the resource group that the dry run must not delete"
  type        = string
}
