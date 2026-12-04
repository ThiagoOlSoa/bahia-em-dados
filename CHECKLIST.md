# Checklist AV3

- [x] Adaptação do modelo, cinco campos e código CRUD/IBGE.
- [x] README, ADR comparativo, diagrama e roteiro individual.
- [x] Conferir os três commits iniciais e a revisão comprovada pelas execuções.
- [x] [Lint e 17 testes Flask/PostgreSQL descartável](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623808/job/144802197608), incluindo CRUD e casos de `/healthz`.
- [x] [Terraform fmt e validate em push](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623650/job/144802196965), com `init -backend=false`.
- [x] Projeto do GitLab destinado ao state verificado como privado.
- [ ] Aprovação do tema e número de serviço pelo professor, quando aplicável.
- [x] O primeiro apply na `main` passou por aprovação manual do Environment `production`.
- [x] Provisionado PostgreSQL exclusivo da AV3 no plano Free, sem uso do banco da AV2.
- [x] Backend autenticado e `plan` em PR interno: 3 adições, 0 alterações e 0 exclusões.
- [x] [Primeiro apply na main](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47334011940/job/145044635569) com aprovação manual: 3 criados, 0 alterados e 0 destruídos.
- [ ] Segundo apply com nova aprovação; comprovar ausência de recriação e persistência do state.
- [ ] Registrar workflow de destroy com proteção; não destruir recursos da avaliação nem da AV2.
- [ ] Deploy Free no Render, CRUD/IBGE reais, health check, interface móvel e persistência após novo deploy.
- [ ] Conferência final de que os serviços são gratuitos e de que o repositório, o ZIP e as evidências não contêm segredos.
- [ ] Evidências finais, revisão entregue no relatório de commits, vídeo individual de até 5 min e ZIP para Canvas.

Confira [a matriz de validação](docs/validacao.md). Checks de CI não são evidências de produção.
