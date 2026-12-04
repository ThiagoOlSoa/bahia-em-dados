# Arquitetura
GitHub Actions valida e planeja a infraestrutura; o Environment production exige aprovação. Terraform usa state HTTP privado no GitLab e API da Aiven. Render Free executa Flask em Docker, consulta IBGE e usa PostgreSQL por TLS. Tokens ficam nos secrets GitHub; URI fica no Render. Consulte arquitetura.svg.
