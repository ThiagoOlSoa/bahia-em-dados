# Relatório de commits da AV3

## Base verificada na main

| Commit | Entrega |
|---|---|
| [`a4e73e0`](https://github.com/ThiagoOlSoa/bahia-em-dados/commit/a4e73e085d1e0c785c256bb491b59eb3e68bc40b) | Adapta o CRUD de municípios baianos e integra a API do IBGE. |
| [`a27a3cc`](https://github.com/ThiagoOlSoa/bahia-em-dados/commit/a27a3cc8c8af0b979bffbb9ee4adafa3aad2ca16) | Configura Terraform, state remoto e pipelines DevOps. |
| [`25e21db`](https://github.com/ThiagoOlSoa/bahia-em-dados/commit/25e21db0835c1aabf6d4773548a3aa519ffa2e77) | Documenta arquitetura, ADR e roteiro de entrega. É a revisão inicial usada para as execuções verificadas. |

O projeto de referência foi fornecido pelo professor. O [histórico do repositório](https://github.com/ThiagoOlSoa/bahia-em-dados/commits/main/) mantém a autoria e as datas registradas pelo Git; a descrição acima não substitui esse histórico. A revisão `56836277d19d6f5d87cdd6bc27a9f1d180cd5fa0` foi usada nos dois deploys Render e nos dois applies; incorpora a documentação do PR #1 e as proteções do PR #2. A árvore anexada acrescenta as evidências documentais do PR #3, sem modificar o código de runtime ou de infraestrutura.

Validação associada: [CI da aplicação](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623808/job/144802197608) (17 aprovados) e [fmt/validate Terraform](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623650/job/144802196965) (sem autenticação do backend). Consulte [Validação e evidências](validacao.md) para distinguir as evidências de CI das etapas de produção.
