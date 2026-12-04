output "pg_host" {
  description = "Host do serviço novo (modo compartilhado: consulte o console)."
  value       = var.existing_service_name == "" ? aiven_pg.db[0].service_host : null
}

output "pg_port" {
  description = "Porta do serviço novo (modo compartilhado: consulte o console)."
  value       = var.existing_service_name == "" ? aiven_pg.db[0].service_port : null
}

output "app_db_uri" {
  description = "URI do banco novo; no modo compartilhado, copie a URI do serviço e altere o database."
  value       = var.existing_service_name == "" ? "postgres://${urlencode(aiven_pg.db[0].service_username)}:${urlencode(aiven_pg.db[0].service_password)}@${aiven_pg.db[0].service_host}:${aiven_pg.db[0].service_port}/${aiven_pg_database.app.database_name}?sslmode=require" : null
  sensitive   = true
}

output "database_name" {
  description = "Database exclusivo da AV3."
  value       = aiven_pg_database.app.database_name
}
