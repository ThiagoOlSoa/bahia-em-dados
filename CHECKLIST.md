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
- [x] [Segundo apply](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47390169936/job/145241093003) com aprovação; 0 adições, 0 alterações, 0 exclusões.
- [x] Workflow de destroy limitado a plan; não foi executado. Nenhum recurso da AV3 foi destruído.
- [x] [Deploy Free no Render](https://bahia-em-dados.onrender.com/), CRUD/IBGE reais, health check e persistência após redeploy.
- [ ] Homologação visual em aparelho móvel; layout responsivo presente no código.
- [ ] Conferência final de que os serviços são gratuitos e de que o repositório, o ZIP e as evidências não contêm segredos.
- [x] Evidências, relatório, roteiro e ZIP técnico preparados.
- [ ] Estudante: gravar vídeo individual de até 5 min e enviar a entrega ao Canvas.

Confira [a matriz de validação](docs/validacao.md). Checks de CI não são evidências de produção.
