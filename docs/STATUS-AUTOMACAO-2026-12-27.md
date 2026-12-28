# Status report · Portfólio público de QA

**Data-base:** 27/12/2026 · São Paulo (Brasília)  
**Escopo:** seis projetos públicos de código e o repositório de perfil. Resultados dos projetos privados não fazem parte desta seleção.

## Dashboard

| Indicador | Resultado |
| --- | ---: |
| Projetos públicos de código | **6** |
| Repositórios do portfólio e perfil com últimas suítes aprovadas | **7 / 7** |
| Testes aprovados nos resultados selecionados | **228** |
| Diagnósticos externos mais recentes na seleção pública | **3 / 3 aprovados** |

```mermaid
pie showData
    title Testes aprovados por projeto (execuções selecionadas)
    "QA Portal" : 90
    "Seguro Vida API Tests" : 36
    "ServeRest" : 31
    "JSONPlaceholder" : 21
    "SauceDemo" : 33
    "Fundamentos" : 12
    "Documentação" : 5
```

## Evidências verificadas em GitHub Actions

| Projeto | Testes aprovados | Execução |
| --- | ---: | --- |
| QA Portal · FastAPI | 90 (78 backend + 12 E2E) | [CI main](https://github.com/Demetrios10/qa-portal-fastapi/actions/runs/51226874690) |
| Seguro Vida API Tests | 36 | [CI main](https://github.com/Demetrios10/seguro-vida-api-tests/actions/runs/51958389996) |
| ServeRest · Playwright / JavaScript | 31 | [Execução agendada](https://github.com/Demetrios10/serverest-api-playwright/actions/runs/52132514040) |
| JSONPlaceholder · Playwright / Python | 21 | [Execução agendada](https://github.com/Demetrios10/Automa-o-API/actions/runs/52135681356) |
| SauceDemo · Playwright | 33 (13 unitários + 20 E2E) | [Execução agendada](https://github.com/Demetrios10/saucedemo-playwright-python/actions/runs/52137271873) |
| Fundamentos de Python | 12 por versão | [CI main](https://github.com/Demetrios10/Fundamentos-Python/actions/runs/51226730571) |
| Documentação do perfil | 5 | [CI main](https://github.com/Demetrios10/Demetrios10/actions/runs/51958063617) |

## Critérios

Os números são uma amostra das últimas execuções verificadas dos projetos atualmente selecionados para apresentação pública. Contabilizamos cada cenário uma vez, inclusive na matriz Python de Fundamentos. Não representam percentual de cobertura nem garantia de disponibilidade de serviços externos. Testes unitários e regressões locais são mantidos separadamente dos diagnósticos que dependem de APIs e sites públicos quando previsto pelos projetos. Nenhum teste foi desabilitado para produzir estes indicadores.

[Voltar ao portfólio técnico](../PORTFOLIO.md)
