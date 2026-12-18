# OpenTofu >= 1.8 loads this file instead of versions.tf, so it must declare the
# same required_providers. A pre-commit hook checks that both files stay in sync.
terraform {
  required_version = ">= 1.8"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = ">= 4.0.0, < 5.0"
    }
    archive = {
      source  = "hashicorp/archive"
      version = ">= 2.7.0, < 3.0.0"
    }
    random = {
      source  = "hashicorp/random"
      version = ">= 3.0.0, < 4.0"
    }
  }
}
