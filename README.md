# Bahia em Dados — AV3 DevOps

CRUD de municípios baianos, adaptado do Projeto 0 fornecido pelo professor. Fonte de dados abertos: API de Localidades do IBGE (UF 29). Cadastro, listagem, edição e exclusão afetam somente o catálogo local.

![Arquitetura do projeto](docs/arquitetura.svg)

## Campos

| Campo | Tipo |
|---|---|
| Código IBGE | inteiro de sete dígitos, único, prefixo 29 |
| Município | texto |
| Estado | texto, Bahia |
| Região | texto, Nordeste |
| Região geográfica imediata | texto |

Flask, PostgreSQL, Docker, Terraform, GitHub Actions, Render. Sem login conforme escopo acadêmico; não inserir dados pessoais. Fonte: https://servicodados.ibge.gov.br/api/docs/localidades.

## Reprodução pelo navegador

1. Crie repositório GitHub público dedicado, envie o código e habilite Actions. Nunca envie .env, tokens, state ou arquivos de plano.
2. Confirme a elegibilidade do plano Free e a região no console Aiven. A oferta gratuita limita PostgreSQL por organização. Para provisionar serviço novo, use projeto elegível e deixe EXISTING_SERVICE_NAME vazio. Se o limite impedir, utilize o modo compartilhado descrito abaixo, preservando a AV2.
3. Crie projeto GitLab privado exclusivo do state e um token com escopo api. Copie o Project ID. Endereço do state: https://gitlab.com/api/v4/projects/<PROJECT_ID>/terraform/state/av3-bahia. O state contém segredos.
4. GitHub Settings → Secrets and variables → Actions: configure os secrets e variáveis abaixo. Settings → Environments: crie production, exija revisor autorizado, limite deployments à main e desabilite bypass. Só habilite ENABLE_TERRAFORM_APPLY depois de configurar a proteção. Sem esta configuração externa, o workflow não garante revisão obrigatória.
5. Abra PR interno, confira fmt, validate e plan. Faça merge. Dispare Terraform - Apply manualmente na main e obtenha aprovação do revisor. Confira o resumo e os recursos na Aiven. Repita o apply para verificar idempotência. Não altere o modo de infraestrutura no mesmo state.
6. Render: New Blueprint, repositório bahia-em-dados, main, Docker, Free. Defina AIVEN_DB_URL com a URI do banco bahia_av3 e SSL, sem revelar o valor. Prefira usuário dedicado da AV3 com privilégios suficientes para criar a tabela e executar o CRUD; não use o database defaultdb da AV2.
7. Abra o serviço, consulte IBGE, cadastre, liste, edite e exclua um registro de demonstração. Confira /healthz, /api/municipios e persistência após novo deploy. A resposta 503 é testada em CI: não desligue o banco em uso para demonstrá-la.
8. O Render publica após checks aprovados. Deploy hook é opcional: desabilite auto-deploy se utilizar ENABLE_RENDER_DEPLOY=true e configure os secrets do hook. Não use ambos.
9. Destroy é manual, exige confirmação DESTRUIR e revisão. Execute somente após a avaliação ou em infraestrutura descartável autorizada. Nunca destrua AV2 nem importe seu serviço neste state.

### Secrets (Actions)

| Nome | Valor |
|---|---|
| AIVEN_API_TOKEN | token Aiven |
| AIVEN_PROJECT | projeto Aiven |
| TF_STATE_ADDRESS | URL do state privado |
| TF_STATE_USERNAME | usuário GitLab |
| TF_STATE_PASSWORD | token GitLab |
| RENDER_DEPLOY_HOOK_URL | opcional |
| APP_HEALTHCHECK_URL | opcional |

### Variables (Actions)

| Nome | Valor |
|---|---|
| PG_PLAN | plano Free confirmado, ex.: free-1-1gb |
| CLOUD_NAME | cloud confirmada, ex.: digitalocean-sfo |
| SERVICE_NAME | equipe-<número>-pg, conforme professor |
| EXISTING_SERVICE_NAME | vazio para novo serviço |
| ENABLE_TERRAFORM_APPLY | true só após proteger production |
| ENABLE_RENDER_DEPLOY | true só para hook opcional |

### Alternativa compartilhada

Se não houver segundo PostgreSQL Free, configure EXISTING_SERVICE_NAME=brasil-em-dados-pg e AIVEN_PROJECT=av2-devops, após confirmar na conta. O Terraform cria apenas bahia_av3 e bahia_av3_user, em state novo. O plan deve mostrar 2 novos recursos, sem alterar ou remover o serviço existente. A aplicação usa a URI do banco exclusivo (não defaultdb). Isso preserva a AV2, mas atende parcialmente ao requisito de provisionar o serviço desde zero. Não mude de modo depois do apply. Não reutilize recursos de mesmo nome já existentes sem planejamento.

## Estrutura

- app/: CRUD Flask, banco, IBGE, templates, testes e Dockerfile.
- terraform/: provider, backend HTTP, variáveis, recursos e outputs sensíveis.
- .github/workflows/: fmt/validate, plan, apply, destroy e CI da aplicação.
- docs/: ADR, arquitetura, roteiro e validação.
- evidencias/: registro de etapas reais.

Rotas: GET /, POST /municipios, GET /municipios/<id>/editar, POST /municipios/<id>, POST /municipios/<id>/excluir, GET /api/municipios, GET /api/ibge/municipios, GET /healthz.

## Situação

O código está publicado no GitHub. A CI com PostgreSQL descartável aprovou os 17 testes; Terraform fmt e validate passaram sem autenticar o backend. Ainda não há comprovação nessa revisão de plan autenticado, apply aprovado, deploy no Render ou CRUD real pelo navegador. Consulte [checklist](CHECKLIST.md), [evidências de validação](docs/validacao.md) e [relatório de commits](docs/relatorio-commits.md).
