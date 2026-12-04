# Evidências da AV3

## Links de verificação

- [CI da aplicação](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623808/job/144802197608): lint e 17 testes com PostgreSQL descartável.
- [fmt e validate Terraform](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47261623650/job/144802196965): execução inicial em push, sem backend.
- [Plan autenticado no PR #2](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47269286580/job/145043751194): 3 adições, 0 alterações, 0 exclusões.
- [Run do apply e registro de aprovação](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47334011940): revisão manual, após o merge na main.
- [Job do apply](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47334011940/job/145044635569): 3 criados, 0 alterados, 0 destruídos.

Inclua capturas numeradas correspondentes ao que realmente foi executado. Para Aiven, capture apenas o nome, status e plano do serviço. Para o GitLab, não abra o state na captura. Nunca inclua tokens, senhas, URIs de banco, state ou arquivos de plano neste repositório ou no ZIP.

Aiven verificada no console: serviço Running, Free-1-1gb, DigitalOcean São Francisco (`do-sfo`), no projeto `av3-devops`.

Deploy, CRUD em produção, persistência e segundo apply só devem receber evidência depois de verificações reais. Não reutilize capturas da AV2.

As evidências do pacote de entrega estão na pasta `evidencias/` ao lado da pasta do repositório. O relatório [Validação](../docs/validacao.md) associa cada evidência à verificação correspondente.
