terraform {
  required_version = ">= 1.5.0"
}

variable "environment" {
  type    = string
  default = "dev"
}

output "data_lake_bucket" {
  value = "anass-modern-data-platform-${var.environment}"
}
