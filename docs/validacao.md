# Validação e evidências da AV3

## Verificações concluídas em 04/12/2026

| Verificação | Resultado |
|---|---|
| [CI da aplicação](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623808/job/144802197608) | Lint aprovado e 17 testes passaram em 1,00 s. PostgreSQL 16 descartável; CRUD, duplicidade, validações, health check e IBGE com resposta simulada. |
| [Validação Terraform inicial](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623650/job/144802196965) | `fmt -check`, `init -backend=false` e `validate` aprovados. |
| [Plan autenticado no PR #2](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47269286580/job/145043751194) | 3 adições, 0 alterações, 0 exclusões. |
| [Terraform apply](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47334011940/job/145044635569) | Executado na `main` após aprovação manual, sobre [`5683627`](https://github.com/ThiagoOlSoa/bahia-em-dados/commit/56836277d19d6f5d87cdd6bc27a9f1d180cd5fa0). Resultado: **3 adicionados, 0 alterados e 0 destruídos**. |
| GitLab | Projeto destinado ao state verificado como privado; backend remoto usado no plan e apply. |
| Aiven | Serviço PostgreSQL exclusivo `bahia-em-dados-pg` em `av3-devops`, plano Free-1-1gb, DigitalOcean São Francisco (`do-sfo`), verificado como Running no console, com `bahia_av3` e `bahia_av3_user`. Não foi usado compartilhamento. |

O apply da AV3 não removeu recursos. Separadamente, o antigo serviço da AV2 na Aiven foi removido após autorização para liberar a vaga gratuita, sem alteração no repositório ou no serviço Render da AV2. Isso não comprova que o aplicativo antigo continuou funcional sem o banco anterior.

## Render e testes de produção (04/12/2026)

[Aplicação pública](https://bahia-em-dados.onrender.com/) · [Deploy inicial](https://dashboard.render.com/web/srv-dc9g0bjrjlhs7384hbng/deploys/dep-dc9g0brrjlhs7384hcb0) · [Redeploy](https://dashboard.render.com/web/srv-dc9g0bjrjlhs7384hbng/deploys/dep-dc9g1at9el5s73eivkmg).

| Verificação | Resultado observado |
|---|---|
| [Segundo apply](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47390169936/job/145241093003) | Novo aval no Environment `production`. **0 adicionados, 0 alterados e 0 destruídos** usando o mesmo state remoto. |
| Deploy e configuração | Free, Docker, branch `main` no commit `5683627`, checagem `/healthz` e deploy automático após checks. Banco externo exclusivo AV3; sem uso do usuário administrador. |
| [Health check](https://bahia-em-dados.onrender.com/healthz) | HTTP 200, `database: connected` e `status: ok`. Não foi provocado 503 em produção; o caso de falha foi testado no CI. |
| [IBGE ao vivo](https://bahia-em-dados.onrender.com/api/ibge/municipios) | 417 municípios, com os cinco campos do formulário preenchidos ao selecionar Camaçari. |
| CRUD no navegador | Cadastro de Camaçari, edição temporária do nome, rejeição de duplicidade e exclusão do registro criado para o teste, com confirmação e conferência na lista. O navegador rejeitou o código fora da faixa (123). |
| [API de cadastros](https://bahia-em-dados.onrender.com/api/municipios) | Três registros oficiais de demonstração: Feira de Santana, Lauro de Freitas e Salvador. |
| Persistência | O segundo deploy ficou Live; os mesmos três registros foram conferidos no navegador após a atualização. |
| Interface móvel | Meta viewport, formulário de uma coluna abaixo de 600 px e tabela com rolagem horizontal foram conferidos no código. Não houve homologação visual num aparelho móvel. |

As capturas estão na pasta de evidências do ZIP. O cadastro público faz parte do escopo acadêmico: não inserir dados pessoais. O Render Free pode demorar a responder após um período de inatividade. A gravação do vídeo individual, a conferência visual no celular e o envio ao Canvas ficam com o estudante.
