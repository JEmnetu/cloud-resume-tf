#!/bin/bash
set -e
cd "$(dirname "$0")/../infra"

terraform fmt
terraform validate
terraform plan