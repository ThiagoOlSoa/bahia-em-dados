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

## Render: bloqueio de acesso

O GitHub está vinculado ao Render para deploys, mas não serve como login nessa conta. A autenticação em outro método é necessária para criar o serviço. Não houve deploy nem teste de produção nesta rodada.

## Aceite ainda pendente

1. Executar segundo apply, com nova aprovação manual, para provar persistência do state e zero recriações. Não executar destroy da AV3.
2. Após o deploy Free no Render, verificar `/healthz` 200, `/api/municipios`, `/api/ibge/municipios`, consulta IBGE, os cinco campos, cadastro, edição, exclusão de item de teste, duplicidade e persistência após novo deploy. Conferir interface móvel.
3. Confirmar permissões do usuário no banco exclusivo. `/healthz` testa conexão, não as permissões do CRUD. O 503 já é verificado em CI; não desligar banco em uso para demonstrá-lo.
4. Incluir apenas evidências reais e sem credenciais, gravar vídeo individual de até cinco minutos e montar `AV3_THIAGO_SOARES.zip`.
