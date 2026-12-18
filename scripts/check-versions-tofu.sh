#!/usr/bin/env bash
# OpenTofu >= 1.8 loads versions.tofu instead of versions.tf. Both files must
# declare the same providers: only required_version may differ.
set -euo pipefail

strip() {
  grep -vE '^[[:space:]]*(#|required_version[[:space:]]*=)' "$1"
}

if ! diff -u <(strip versions.tf) <(strip versions.tofu); then
  echo "versions.tf and versions.tofu must declare the same required_providers." >&2
  exit 1
fi
