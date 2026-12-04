# Validação e evidências da AV3

## O que foi verificado em 04/12/2026

| Verificação | Resultado |
|---|---|
| [CI da aplicação, push da main](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623808/job/144802197608) | Lint aprovado e 17 testes passaram em 1,00 s, sem testes pulados. O banco PostgreSQL 16 é descartável e não usa credenciais da Aiven. |
| CRUD em CI | Criar, listar, editar e excluir, com os cinco campos; código duplicado retorna 409. |
| Saúde em CI | Conexão com banco de teste retorna estado saudável; ausência de configuração retorna 503. |
| IBGE em CI | Payload simulado processado e falha simulada tratada. Não comprova uma consulta da aplicação publicada. |
| [Validação Terraform, push da main](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623650/job/144802196965) | `fmt -check`, `init -backend=false` e `validate` aprovados. O plan autenticado não foi executado nesse push. |
| GitLab | Projeto de state verificado como privado. Autenticação e persistência do state ainda não comprovadas pelo pipeline. |
| Aiven | A oferta Free limita PostgreSQL gratuito por organização. A elegibilidade da conta para serviço exclusivo ainda não foi validada no console. |
| Render | Não foi localizado serviço `bahia-em-dados` no workspace consultado. O job de deploy foi pulado no CI acima. |

Os links registram execuções do commit [`25e21db`](https://github.com/ThiagoOlSoa/bahia-em-dados/commit/25e21db0835c1aabf6d4773548a3aa519ffa2e77). CI aprovado não comprova produção.

## Aceite ainda pendente

1. Confirmar as proteções salvas do Environment `production`. A aprovação do `apply` na `main` é manual; não habilitar o apply antecipadamente nem usar bypass.
2. Executar `plan` autenticado em PR interno. Em serviço novo, conferir exclusivamente os recursos da AV3. Se for necessário compartilhar o servidor, o escopo é somente database e usuário da AV3, sem alterações no serviço nem no database da AV2.
3. Executar o primeiro `apply` com aprovação. Repetir com nova aprovação e verificar que não há recriação, usando o mesmo state remoto. Registrar o workflow de destroy; não executar destroy em recursos de avaliação nem da AV2.
4. Após o deploy Free no Render, verificar `/healthz` (200 com banco), `/api/municipios`, `/api/ibge/municipios`, consulta IBGE, os cinco campos, cadastro, edição, exclusão de item de teste, duplicidade e persistência após novo deploy. Conferir interface móvel.
5. Verificar que o usuário da aplicação pode criar a tabela no database da AV3. `/healthz` testa conexão, não as permissões necessárias ao CRUD. O 503 já é exercício de CI; não desligar o banco para demonstrá-lo.
6. Produzir evidências numeradas e sem credenciais, gravar vídeo individual de até cinco minutos e montar `AV3_THIAGO_SOARES.zip`. A entrega no Canvas não faz parte desta verificação.
