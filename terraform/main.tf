terraform {
  required_version = ">= 1.6"

  required_providers {
    aiven = {
      source  = "aiven/aiven"
      version = "~> 4.0"
    }
  }
}

provider "aiven" {
  api_token = var.aiven_api_token
}

# Serviço PostgreSQL gerenciado (somente plano gratuito).
resource "aiven_pg" "db" {
  count        = var.existing_service_name == "" ? 1 : 0
  project      = var.aiven_project
  cloud_name   = var.cloud_name
  plan         = var.pg_plan
  service_name = var.service_name
}

locals {
  service_name = var.existing_service_name != "" ? var.existing_service_name : aiven_pg.db[0].service_name
}

# Database exclusivo da AV3.
resource "aiven_pg_database" "app" {
  project       = var.aiven_project
  service_name  = local.service_name
  database_name = var.database_name
}

# Usuário adicional; conceder privilégios mínimos antes de usá-lo na aplicação.
resource "aiven_pg_user" "extra" {
  project      = var.aiven_project
  service_name = local.service_name
  username     = var.db_username
}
