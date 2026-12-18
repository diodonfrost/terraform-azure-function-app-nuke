# Dry run

Deploy the nuke function with `dry_run = true`: it only logs the resource groups it would delete,
as `[DRY-RUN] Would delete resource group: <name>`, and deletes nothing.

## Usage

To run this example you need to execute:

```bash
$ terraform init
$ terraform plan
$ terraform apply
```

`terraform test` also invokes the function once (`test_mode = true`), waits two minutes, then reads
back a user assigned identity created inside the untagged `rg-to-nuke-*` resource group: the test
fails if the function deleted that group. It needs `python3` on the machine running Terraform.
Terraform hides the output of the invocation script because it uses the function master key: read
`test-execution/invoke_function.log` to see it.

Note that this example may create resources which can cost money (Azure function app, for example). Run terraform destroy when you don't need these resources.

<!-- BEGIN_TF_DOCS -->
## Requirements

| Name | Version |
|------|---------|
| <a name="requirement_terraform"></a> [terraform](#requirement\_terraform) | >= 1.6.0 |
| <a name="requirement_azurerm"></a> [azurerm](#requirement\_azurerm) | >= 4.0.0, < 5.0 |
| <a name="requirement_random"></a> [random](#requirement\_random) | >= 3.0.0, < 4.0 |

## Providers

| Name | Version |
|------|---------|
| <a name="provider_azurerm"></a> [azurerm](#provider\_azurerm) | >= 4.0.0, < 5.0 |
| <a name="provider_random"></a> [random](#provider\_random) | >= 3.0.0, < 4.0 |

## Modules

| Name | Source | Version |
|------|--------|---------|
| <a name="module_nuke_dry_run"></a> [nuke\_dry\_run](#module\_nuke\_dry\_run) | ../../ | n/a |
| <a name="module_test_execution"></a> [test\_execution](#module\_test\_execution) | ./test-execution | n/a |

## Resources

| Name | Type |
|------|------|
| [azurerm_resource_group.test](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/resource_group) | resource |
| [azurerm_resource_group.to_nuke](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/resource_group) | resource |
| [azurerm_user_assigned_identity.to_nuke](https://registry.terraform.io/providers/hashicorp/azurerm/latest/docs/resources/user_assigned_identity) | resource |
| [random_pet.suffix](https://registry.terraform.io/providers/hashicorp/random/latest/docs/resources/pet) | resource |

## Inputs

| Name | Description | Type | Default | Required |
|------|-------------|------|---------|:--------:|
| <a name="input_test_mode"></a> [test\_mode](#input\_test\_mode) | Invoke the function and check that the resource group to nuke still exists | `bool` | `false` | no |

## Outputs

| Name | Description |
|------|-------------|
| <a name="output_function_app_name"></a> [function\_app\_name](#output\_function\_app\_name) | The name of the function app |
| <a name="output_resource_group_to_nuke_name"></a> [resource\_group\_to\_nuke\_name](#output\_resource\_group\_to\_nuke\_name) | The name of the resource group that the dry run must not delete |
<!-- END_TF_DOCS -->
