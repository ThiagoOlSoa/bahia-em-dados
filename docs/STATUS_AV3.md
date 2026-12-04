# Status de retomada da AV3

Atualização de 04/12/2026. Projeto acadêmico individual; prazo de envio ao Canvas: 23h59 (horário da Bahia).

- **Código:** CRUD/IBGE implementado; [CI](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623808/job/144802197608) com 17 testes aprovados, PostgreSQL descartável.
- **Terraform:** [plan autenticado do PR #2](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47269286580/job/145043751194) com 3 adições, 0 alterações e 0 exclusões. [Apply](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47334011940/job/145044635569) executado na `main` após aprovação manual sobre a [revisão](https://github.com/ThiagoOlSoa/bahia-em-dados/commit/56836277d19d6f5d87cdd6bc27a9f1d180cd5fa0); 3 criados, 0 alterados e 0 destruídos.
- **Aiven:** projeto `av3-devops`, PostgreSQL dedicado `bahia-em-dados-pg` (Running, Free-1-1gb, DigitalOcean São Francisco `do-sfo`), database `bahia_av3`, usuário `bahia_av3_user`. O antigo serviço PostgreSQL da AV2 na Aiven foi removido com autorização para liberar a cota Free; GitHub e Render da AV2 não foram alterados. Não foi usado modo compartilhado e não houve destroy da AV3.
- **State:** backend HTTP no GitLab privado, usado no plan e no apply. Idempotência ainda não comprovada por segundo apply; um novo apply requer aprovação manual.
- **Render:** sem deploy. Login pelo GitHub foi recusado porque o vínculo é apenas para deploys; é necessário outro método de autenticação. CRUD, IBGE ao vivo, `/healthz` e persistência em produção continuam pendentes.
- **Entrega:** montar o ZIP técnico a partir da revisão comprovada; estudante grava vídeo individual com o [roteiro](roteiro-video.md). Envio ao Canvas somente com autorização.

Não guardar tokens, credenciais, URI, state ou planos neste documento, nas capturas ou no ZIP. Veja [validação](validacao.md) e [checklist](../CHECKLIST.md).
