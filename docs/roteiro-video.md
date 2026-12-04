# Roteiro individual de apresentação (até 4min40)

Grave com a própria voz. Abra a [aplicação](https://bahia-em-dados.onrender.com/), o [health check](https://bahia-em-dados.onrender.com/healthz) e o [segundo apply](https://github.com/ThiagoOlSoa/bahia-em-dados/actions/runs/47390169936/job/145241093003) antes de iniciar. Texto de apoio: adapte à sua fala e mostre só o que conseguir verificar. Abra as abas antes de gravar: app, GitHub Actions (plan e apply), diagrama e Aiven sem credenciais. Deixe as páginas carregadas para não perder tempo esperando.

| Tempo | O que mostrar | Sugestão de fala |
|---|---|---|
| 0:00–0:30 | Tela inicial ou README | “Meu projeto é o Bahia em Dados. Adaptei o CRUD de referência para cadastrar e consultar municípios baianos com dados abertos do IBGE. Os campos são código IBGE, município, estado, região e região geográfica imediata.” |
| 0:30–1:30 | Consulta IBGE e cadastro | “A consulta traz os municípios da Bahia. Vou selecionar um município ainda não registrado, revisar os cinco campos, salvar e mostrar na lista. A consulta não altera os dados do IBGE; o registro fica no meu catálogo.” |
| 1:30–2:15 | Editar e excluir o registro recém-criado | “Vou editar este registro de demonstração e conferir a mudança na listagem. A exclusão remove só o item de teste. Os registros que eu não criei nesta demonstração continuam no catálogo.” |
| 2:15–2:45 | Render, `/healthz` e Aiven | “O serviço roda no Render e usa um PostgreSQL gerenciado exclusivo da AV3. Quando há conexão, o health check responde 200. Ele prova conectividade; cadastro e edição mostram que a aplicação também consegue gravar.” |
| 2:45–3:55 | GitHub Actions e evidência do apply | “O GitHub Actions roda os testes e valida o Terraform. O plan de um PR interno previu três criações: serviço, banco e usuário. O apply foi executado na main após aprovação manual e confirmou três criações, sem alterações ou exclusões. Na segunda execução aprovada o Terraform não criou, alterou ou destruiu recursos. O state fica em um projeto GitLab privado e não aparece no vídeo.” |
| 3:55–4:40 | ADR e arquitetura | “Comparei PostgreSQL gerenciado com um banco que eu teria que instalar e manter. Escolhi Aiven para deixar a operação do banco no serviço gerenciado e focar na aplicação e no pipeline. O diagrama mostra o caminho do código até o deploy e como as credenciais ficam fora do repositório.” |

**Dica de gravação:** aqueça o Render Free abrindo a aplicação antes da gravação. Camaçari foi removida após o teste e pode servir de exemplo se ainda estiver livre. Não altere nem exclua registros que você não criar na demonstração. Para demonstrar o caso 503, mostre o teste em CI; não desligue o banco. Não execute destroy.

**Antes de gravar:** feche abas e notificações privadas, esconda tokens e URIs, ensaie uma vez com cronômetro e confirme que o vídeo final tem menos de cinco minutos.
