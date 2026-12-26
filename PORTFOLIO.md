# Portfólio técnico de QA

**Demétrios Alves da Silva** · [Perfil](README.md) · [Experiência e formação](docs/EXPERIENCIA.md) · [LinkedIn](https://www.linkedin.com/in/demetriosalvess)

Estes são projetos pessoais de estudo e desenvolvimento. Não são sistemas nem entregas de clientes.

## Desenvolvimento e testes de aplicações

| Projeto | O que foi implementado e validado | Evidências |
| --- | --- | --- |
| [QA Portal · FastAPI](https://github.com/Demetrios10/qa-portal-fastapi) | Aplicação e API de tarefas com SQLite e Jinja2. Regras de prioridade, prazo e transição de status verificadas em testes unitários, de repositório, HTTP e navegador. | [Relatórios e capturas](https://github.com/Demetrios10/qa-portal-fastapi/blob/main/evidencias/README.md) · [CI](https://github.com/Demetrios10/qa-portal-fastapi/actions/workflows/tests.yml) |

## Automação de API

| Projeto | O que foi implementado e validado | Evidências |
| --- | --- | --- |
| [Seguro Vida API Tests · FastAPI, Playwright e Python](https://github.com/Demetrios10/seguro-vida-api-tests) | API REST fictícia de propostas de seguro de vida: tabela de decisão, limites de idade e capital, transições de estado e validação de POST, GET, PATCH e DELETE. 36 cenários aprovados na CI. | [Evidências](https://github.com/Demetrios10/seguro-vida-api-tests/tree/main/evidencias) · [CI](https://github.com/Demetrios10/seguro-vida-api-tests/actions/runs/51225942678) |
| [ServeRest · Playwright e JavaScript](https://github.com/Demetrios10/serverest-api-playwright) | Autenticação, permissões de administrador e usuário comum e operações de usuários e produtos. Aceita instância local para isolamento. | [CI e relatórios](https://github.com/Demetrios10/serverest-api-playwright/actions/workflows/playwright.yml) |
| [JSONPlaceholder · Playwright e Python](https://github.com/Demetrios10/Automa-o-API) | Cliente HTTP, testes unitários e testes de contrato REST para posts. Escritas são simuladas pela API e não persistem. | [CI e relatórios](https://github.com/Demetrios10/Automa-o-API/actions/workflows/api-tests.yml) |

## Automação de navegador

| Projeto | O que foi implementado e validado | Evidências |
| --- | --- | --- |
| [SauceDemo · Playwright](https://github.com/Demetrios10/saucedemo-playwright-python) | Login, carrinho e compra de 1 a 5 itens, com Page Objects e validação de valores em centavos. | [Relatório E2E](https://github.com/Demetrios10/saucedemo-playwright-python/blob/main/evidencias/REVISAO-2026-11-16.md) · [CI](https://github.com/Demetrios10/saucedemo-playwright-python/actions/workflows/tests.yml) |
| [Cadastro · Playwright](https://github.com/Demetrios10/automation-demo-playwright-python) | Validação de campos, seleção de país, upload, prévia de foto e navegação em formulário de teste. 22 cenários passaram no Chromium local em 13/12/2026. | [Execução local](https://github.com/Demetrios10/automation-demo-playwright-python/actions/runs/49099616425) · [Defeitos na demo pública](https://github.com/Demetrios10/automation-demo-playwright-python/blob/main/docs/DEFEITOS.md) |
| [Cadastro · Selenium](https://github.com/Demetrios10/Automacao-Selenium-Python) | Page Object, esperas explícitas e evidência por cenário. 11 casos passaram no Chrome local em 13/12/2026. | [Execução local](https://github.com/Demetrios10/Automacao-Selenium-Python/actions/runs/49099551777) · [Diagnóstico externo](https://github.com/Demetrios10/Automacao-Selenium-Python/actions/workflows/demo-externo.yml) |

Playwright e Selenium são implementações independentes, mantidas para demonstrar as duas ferramentas. Resultados locais do formulário não validam o backend da demonstração pública. Na demo externa, as falhas de país e prévia de foto foram reproduzidas e permanecem documentadas.

## Fundamentos

[Fundamentos de Python](https://github.com/Demetrios10/Fundamentos-Python) reúne 33 aulas em seis temas. Os testes verificam a execução e a importação das aulas sem efeitos inesperados. Veja o [índice](https://github.com/Demetrios10/Fundamentos-Python/blob/main/curso_python/README.md) e o [CI](https://github.com/Demetrios10/Fundamentos-Python/actions/workflows/tests.yml).

## Projeto privado: API Monitor

Aplicação com FastAPI, SQLite e Jinja2 para acompanhar APIs, incidentes e alertas. A suíte Playwright usa uma instância local descartável; os serviços externos são simulados. Os resultados não comprovam entrega real de alertas nem operação em produção. Código e evidências permanecem privados.

[Revisão histórica do GitHub](docs/REVISAO-GITHUB.md)
