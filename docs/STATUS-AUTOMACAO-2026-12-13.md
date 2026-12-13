# Status report · Automações do GitHub

**Data-base:** 13/12/2026 · 20h30 (Brasília)  
**Responsável pelo portfólio:** Demétrios Alves da Silva  
**Escopo:** oito repositórios públicos com automação, incluindo a documentação do perfil. Os projetos privados mantêm evidências fora desta versão.

## Dashboard

| Indicador | Resultado | Como ler |
| --- | ---: | --- |
| Repositórios públicos com CI de push aprovado | **8 / 8** | Última execução concluída em `main` de cada workflow de push selecionado |
| Testes aprovados na amostra de push | **229** | Contagem dos resultados abaixo; não é cobertura de código |
| Projetos com regressão isolada de serviços públicos | **4** | QA Portal, ServeRest, Cadastro Playwright e Cadastro Selenium |
| Diagnósticos externos amostrados | **3 aprovados / 2 com falha** | Uma execução concluída por projeto, agendada ou manual, separada do CI de push |

```mermaid
pie showData
    title Diagnósticos externos (5 projetos)
    "Aprovados" : 3
    "Com falha ou erro" : 2
```

## CI em `main` · push

| Projeto | Automação | Aprovados | Evidência |
| --- | --- | --- | --- |
| QA Portal · FastAPI | Lint, unitários, integração, API e E2E | 78 sem navegador + 12 Chromium | [CI](https://github.com/Demetrios10/qa-portal-fastapi/actions/runs/49149051254) |
| ServeRest · Playwright/JavaScript | Contrato REST, autenticação, permissões e CRUD | 31 na instância local | [CI](https://github.com/Demetrios10/serverest-api-playwright/actions/runs/49119909364) |
| JSONPlaceholder · Playwright/Python | Cliente HTTP e contrato REST em serviço público | 21 (unitários + API) | [CI](https://github.com/Demetrios10/Automa-o-API/actions/runs/48865144937) |
| SauceDemo · Playwright | Unitários no push; E2E em execução separada | 13 unitários | [CI](https://github.com/Demetrios10/saucedemo-playwright-python/actions/runs/48865477458) |
| Cadastro · Playwright | Unitários e regressão no Chromium, formulário local | 6 unitários + 22 no navegador | [Unitários](https://github.com/Demetrios10/automation-demo-playwright-python/actions/runs/49118794643) · [Navegador](https://github.com/Demetrios10/automation-demo-playwright-python/actions/runs/49118794677) |
| Cadastro · Selenium | Unitários e regressão no Chrome, formulário local | 18 unitários + 11 no navegador | [CI](https://github.com/Demetrios10/Automacao-Selenium-Python/actions/runs/49118790865) |
| Fundamentos de Python | Execução e importação de 33 aulas | 12 por versão (3.12 e 3.14) | [CI](https://github.com/Demetrios10/Fundamentos-Python/actions/runs/48865447050) |
| Documentação do perfil | Links locais e duplicidade de títulos | 5 testes | [CI](https://github.com/Demetrios10/Demetrios10/actions/runs/49118740158) |

## Diagnósticos externos

| Projeto | Horário configurado (Brasília) | Resultado da amostra | Evidência | Observação |
| --- | --- | --- | --- | --- |
| ServeRest | 06h00 | ✅ 31 passaram | [Agendado](https://github.com/Demetrios10/serverest-api-playwright/actions/runs/49047246598) | Diagnóstico público preservado; execução amostrada anterior à separação do CI local. |
| JSONPlaceholder | 06h17 | ✅ 21 passaram | [Agendado](https://github.com/Demetrios10/Automa-o-API/actions/runs/49049755390) | O CI de push também usa o serviço público. Escritas são simuladas e não persistem. |
| SauceDemo | 06h23 | ✅ 20 E2E passaram | [Manual](https://github.com/Demetrios10/saucedemo-playwright-python/actions/runs/49089784113) | 33 no log: 20 E2E + os 13 unitários já contabilizados no CI de push. |
| Cadastro · Playwright | 06h29 | ⚠️ 20 passaram; 2 falharam | [Manual](https://github.com/Demetrios10/automation-demo-playwright-python/actions/runs/49089786211) | Lista de país vazia e prévia de foto sem atualização. Evidência anterior à separação do diagnóstico. |
| Cadastro · Selenium | 06h35 | ⚠️ 10 passaram; 1 erro | [Manual](https://github.com/Demetrios10/Automacao-Selenium-Python/actions/runs/49089788011) | O Chrome não abriu o formulário em um cenário (`ERR_CERT_VERIFIER_CHANGED`). Evidência anterior ao novo workflow separado. |

Os horários acima vêm dos workflows. Não confirmam a hora real dos disparos. Um erro em serviço externo não invalida automaticamente o teste da versão local. O QA Portal também tem um workflow manual de evidências: [relatório histórico de 26/11](https://github.com/Demetrios10/qa-portal-fastapi/blob/main/evidencias/README.md) e [execuções recentes](https://github.com/Demetrios10/qa-portal-fastapi/actions/workflows/tests.yml).

## Pontos de atenção

1. **Cadastro e Selenium:** conferir a primeira execução dos workflows de diagnóstico separados em 14/12. Manter os problemas externos visíveis sem bloquear a regressão local por causa da demo.
2. **JSONPlaceholder:** acompanhar os horários efetivos e avaliar separar os testes do cliente (locais) dos checks do serviço público.
3. **Próximo fechamento:** atualizar os links com execuções de `main`, comparar cada suíte usando o mesmo gatilho e manter evidência específica quando houver falhas.

## Critérios da medição

- Foram selecionados runs concluídos em `main` disponíveis na data-base. Os links apontam para GitHub Actions, não para ZIPs temporários.
- Os **229** somam os testes aprovados no CI público de push. A matriz de Fundamentos entra uma vez, não duas. Testes ignorados e itens desmarcados não entram. Não somamos a suíte externa para evitar duplicar cenários (como os unitários do SauceDemo).
- Aprovação de CI não indica disponibilidade contínua nem percentual de cobertura de código. Este é um retrato datado, não um painel em tempo real.
