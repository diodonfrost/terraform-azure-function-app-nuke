variable "function_app_name" {
  type        = string
  description = "The prefix of the Azure Function App name"
}

variable "service_plan_name" {
  type        = string
  description = "The name of the Azure service plan"
  default     = null
}

variable "storage_account_name" {
  type        = string
  description = "The backend storage account name which will be used by this Function App"
  default     = null
}

variable "resource_group_name" {
  type        = string
  description = "The name of the Resource Group where the Linux Function App should exist"
}

variable "location" {
  type        = string
  description = "The location of the Azure resources"
}

variable "python_version" {
  type        = string
  description = "The Python version to use for the Azure Function App"
  default     = "3.12"
}

variable "application_insights" {
  description = <<-EOT
    Configuration for using an existing external Application Insights.
    Only the connection string is used: instrumentation_key is deprecated and ignored,
    because Application Insights instrumentation key ingestion is retired.
  EOT
  type = object({
    connection_string   = string
    instrumentation_key = optional(string)
  })
  default   = null
  sensitive = true
}

variable "scheduler_ncrontab_expression" {
  description = "The NCRONTAB expression which defines the schedule of the Azure function app"
  type        = string
  default     = "0 0 22 * * 5"
}

variable "exclude_tags" {
  type = object({
    key   = string
    value = string
  })
  description = "Exclude resource groups with this tag. The tag key is case-insensitive and the value is case-sensitive, as in Azure. When null, every resource group except the function's own is deleted."
  default     = null

  validation {
    condition = var.exclude_tags == null || try(
      length(trimspace(var.exclude_tags.key)) > 0 && var.exclude_tags.key == trimspace(var.exclude_tags.key) && var.exclude_tags.value != null,
      false
    )
    error_message = "exclude_tags.key must not be empty or have leading or trailing spaces, and exclude_tags.value must not be null."
  }
}

variable "dry_run" {
  description = "Enable dry-run mode. When true, the function only logs the resource groups it would delete, without deleting them."
  type        = bool
  default     = false
  nullable    = false
}

variable "diagnostic_settings" {
  description = "Diagnostic settings for the function app"
  type = object({
    name                           = string
    storage_account_id             = optional(string, null)
    log_analytics_id               = optional(string, null)
    log_analytics_destination_type = optional(string, null)
    eventhub_name                  = optional(string, null)
    eventhub_authorization_rule_id = optional(string, null)
    log_categories                 = optional(list(string), ["FunctionAppLogs"])
    enable_metrics                 = optional(bool, false)
  })
  default = null
}

variable "tags" {
  type        = map(string)
  description = "The tags to apply to the Azure resources"
  default     = {}
}
