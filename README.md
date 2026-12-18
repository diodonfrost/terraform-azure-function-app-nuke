# terraform-azure-function-app-nuke

[![CI](https://github.com/diodonfrost/terraform-azure-function-app-nuke/workflows/CI/badge.svg)](https://github.com/diodonfrost/terraform-azure-function-app-nuke)

Terraform module which create an Azure function app which nuke all resources group on the current subscription.

> [!WARNING]
> The function deletes every resource group of the subscription, except the one it is deployed in and
> the ones carrying the `exclude_tags` tag. Make sure every resource group you want to keep is tagged
> before the first scheduled run.

## Usage
```hcl
module "azure-function-app-nuke" {
  source = "diodonfrost/function-app-nuke/azure"

  function_app_name             = "my-function-app-name"
  resource_group_name           = "my-resource-group-name"
  location                      = "my-azure-location"
  scheduler_ncrontab_expression = "0 0 22 * * 1-5"

  exclude_tags = {
    key   = "to_exclude"
    value = "true"
  }
}
```

`scheduler_ncrontab_expression` uses the six-field [NCRONTAB](https://learn.microsoft.com/azure/azure-functions/functions-bindings-timer#ncrontab-expressions)
format of Azure Functions (`{second} {minute} {hour} {day} {month} {day-of-week}`), evaluated in UTC.
The example above runs at 22:00 UTC from Monday to Friday.

`exclude_tags` is optional. As in Azure, the tag key is case-insensitive and the tag value is case-sensitive.
Without it, every resource group except the function's own is deleted.

## Dry run

Set `dry_run = true` to check what the function would delete before letting it delete anything.
In this mode the function lists the resource groups as usual, then only logs
`[DRY-RUN] Would delete resource group: <name>` for each one instead of deleting it.
Switching `dry_run` back to `false` updates the function app settings in place.

```hcl
module "azure-function-app-nuke" {
  source = "diodonfrost/function-app-nuke/azure"

  function_app_name   = "my-function-app-name"
  resource_group_name = "my-resource-group-name"
  location            = "my-azure-location"
  dry_run             = true
}
```

## OpenTofu

The module supports OpenTofu >= 1.8. OpenTofu loads `versions.tofu` instead of `versions.tf`,
so both files must declare the same `required_providers`: change them together. A pre-commit
hook (`scripts/check-versions-tofu.sh`) fails when they drift apart.

## Examples

*   [main](https://github.com/diodonfrost/terraform-azure-function-app-nuke/tree/master/examples/main) - Create an Azure Function that will delete all resource groups from the current subscription except those with the tag {"to_nuke": "false"}.
*   [dry_run](https://github.com/diodonfrost/terraform-azure-function-app-nuke/tree/master/examples/dry_run) - Deploy the function in dry-run mode: it only logs the resource groups it would delete. The example test invokes the function and checks that nothing was deleted.
*   [diagnostic_settings](https://github.com/diodonfrost/terraform-azure-function-app-nuke/tree/master/examples/diagnostic_settings) - Send the function app logs to Event Hub, Log Analytics or a storage account through diagnostic settings.

<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
|------|---------|
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.4.0 |
| <a name="requirement_archive"></a> [archive](#requirement\_archive) | >= 2.7.0, < 3.0.0 |
| <a name="requirement_azurerm"></a> [azurerm](#requirement\_azurerm) | >= 4.0.0, < 5.0 |
| <a name="requirement_random"></a> [random](#requirement\_random) | >= 3.0.0, < 4.0 |

## Providers

| Name | Version |
|------|---------|
| <a name="provider_archive"></a> [archive](#provider\_archive) | >= 2.7.0, < 3.0.0 |
| <a name="provider_azurerm"></a> [azurerm](#provider\_azurerm) | >= 4.0.0, < 5.0 |
| <a name="provider_random"></a> [random](#provider\_random) | >= 3.0.0, < 4.0 |
| <a name="provider_terraform"></a> [terraform](#provider\_terraform) | n/a |

## Modules

No modules.

## Resources

| Name | Type |
|------|------|
| [archive_file.this](https://registry.terraform.io/providers/hashicorp/archive/latest/docs/resources/file) | resource |
| [azurerm_linux_function_app.this](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/linux_function_app) | resource |
| [azurerm_monitor_diagnostic_setting.this](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/monitor_diagnostic_setting) | resource |
| [azurerm_role_assignment.this](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/role_assignment) | resource |
| [azurerm_role_definition.this](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/role_definition) | resource |
| [azurerm_service_plan.this](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/service_plan) | resource |
| [azurerm_storage_account.this](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/storage_account) | resource |
| [random_id.service_plan_suffix](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/id) | resource |
| [random_id.storage_suffix](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/id) | resource |
| [terraform_data.replacement](https://registry.terraform.io/providers/hashicorp/terraform/latest/docs/resources/data) | resource |
| [azurerm_subscription.current](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/data-sources/subscription) | data source |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| <a name="input_application_insights"></a> [application\_insights](#input\_application\_insights) | Configuration for using an existing external Application Insights.<br/>Only the connection string is used: instrumentation\_key is deprecated and ignored,<br/>because Application Insights instrumentation key ingestion is retired. | <pre>object({<br/>    connection_string   = string<br/>    instrumentation_key = optional(string)<br/>  })</pre> | `null` | no |
| <a name="input_diagnostic_settings"></a> [diagnostic\_settings](#input\_diagnostic\_settings) | Diagnostic settings for the function app | <pre>object({<br/>    name                           = string<br/>    storage_account_id             = optional(string, null)<br/>    log_analytics_id               = optional(string, null)<br/>    log_analytics_destination_type = optional(string, null)<br/>    eventhub_name                  = optional(string, null)<br/>    eventhub_authorization_rule_id = optional(string, null)<br/>    log_categories                 = optional(list(string), ["FunctionAppLogs"])<br/>    enable_metrics                 = optional(bool, false)<br/>  })</pre> | `null` | no |
| <a name="input_dry_run"></a> [dry\_run](#input\_dry\_run) | Enable dry-run mode. When true, the function only logs the resource groups it would delete, without deleting them. | `bool` | `false` | no |
| <a name="input_exclude_tags"></a> [exclude\_tags](#input\_exclude\_tags) | Exclude resource groups with this tag. The tag key is case-insensitive and the value is case-sensitive, as in Azure. When null, every resource group except the function's own is deleted. | <pre>object({<br/>    key   = string<br/>    value = string<br/>  })</pre> | `null` | no |
| <a name="input_function_app_name"></a> [function\_app\_name](#input\_function\_app\_name) | The prefix of the Azure Function App name | `string` | n/a | yes |
| <a name="input_location"></a> [location](#input\_location) | The location of the Azure resources | `string` | n/a | yes |
| <a name="input_python_version"></a> [python\_version](#input\_python\_version) | The Python version to use for the Azure Function App | `string` | `"3.12"` | no |
| <a name="input_resource_group_name"></a> [resource\_group\_name](#input\_resource\_group\_name) | The name of the Resource Group where the Linux Function App should exist | `string` | n/a | yes |
| <a name="input_scheduler_ncrontab_expression"></a> [scheduler\_ncrontab\_expression](#input\_scheduler\_ncrontab\_expression) | The NCRONTAB expression which defines the schedule of the Azure function app | `string` | `"0 0 22 * * 5"` | no |
| <a name="input_service_plan_name"></a> [service\_plan\_name](#input\_service\_plan\_name) | The name of the Azure service plan | `string` | `null` | no |
| <a name="input_storage_account_name"></a> [storage\_account\_name](#input\_storage\_account\_name) | The backend storage account name which will be used by this Function App | `string` | `null` | no |
| <a name="input_tags"></a> [tags](#input\_tags) | The tags to apply to the Azure resources | `map(string)` | `{}` | no |

## Outputs

| Name | Description |
|------|-------------|
| <a name="output_diagnostic_settings_name"></a> [diagnostic\_settings\_name](#output\_diagnostic\_settings\_name) | The name of the diagnostic setting, or null when diagnostic settings are disabled |
| <a name="output_diagnostic_settings_target_resource_id"></a> [diagnostic\_settings\_target\_resource\_id](#output\_diagnostic\_settings\_target\_resource\_id) | The ID of the resource monitored by the diagnostic setting, or null when diagnostic settings are disabled |
| <a name="output_function_app_default_hostname"></a> [function\_app\_default\_hostname](#output\_function\_app\_default\_hostname) | The default hostname of the function app |
| <a name="output_function_app_id"></a> [function\_app\_id](#output\_function\_app\_id) | The ID of the function app |
| <a name="output_function_app_name"></a> [function\_app\_name](#output\_function\_app\_name) | The name of the function app |
| <a name="output_resource_group_name"></a> [resource\_group\_name](#output\_resource\_group\_name) | The name of the resource group |
| <a name="output_service_plan_id"></a> [service\_plan\_id](#output\_service\_plan\_id) | The ID of the service plan |
| <a name="output_service_plan_name"></a> [service\_plan\_name](#output\_service\_plan\_name) | The name of the service plan |
| <a name="output_storage_account_id"></a> [storage\_account\_id](#output\_storage\_account\_id) | The ID of the storage account |
| <a name="output_storage_account_name"></a> [storage\_account\_name](#output\_storage\_account\_name) | The name of the storage account |
<!-- END_TF_DOCS -->

## Authors

Modules managed by [diodonfrost](https://github.com/diodonfrost)

## Licence

Apache 2 Licensed. See LICENSE for full details.

## Resources

* [python function app](https://docs.microsoft.com/en-us/azure/azure-functions/functions-create-first-function-python)
