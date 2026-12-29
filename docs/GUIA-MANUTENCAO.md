# Guia de manutenção e qualidade

## Responsabilidades e arquitetura

`README.md` apresenta o perfil; `PORTFOLIO.md` detalha projetos públicos; `docs/` preserva contexto e histórico; `.github/scripts/` mantém a verificação dos links Markdown.

## Verificação antes de enviar alterações

Execute na raiz do projeto, em um ambiente isolado. Consulte o README para a instalação e a suíte completa.

```bash
python -m unittest discover -s .github/scripts -v
python .github/scripts/check_links.py
```

A execução rápida não substitui os testes de integração/E2E definidos nos workflows. Confira o resultado e os artefatos da revisão no GitHub Actions.

## Riscos específicos

Não apresente resultados históricos de CI como atuais. Confirme links e visibilidade; não publique detalhes de código ou credenciais de repositórios privados.

## Checklist de revisão

- [ ] Nomes claros e funções com uma responsabilidade; preservar contratos públicos e a arquitetura existente.
- [ ] Cobrir o comportamento alterado com testes determinísticos, incluindo caso negativo ou de fronteira quando aplicável.
- [ ] Evitar código duplicado, dependências desnecessárias e dados sensíveis em código, logs ou relatórios.
- [ ] Atualizar configuração/documentação quando a execução mudar; preservar evidências históricas.
- [ ] Revisar o diff e verificar todos os checks aplicáveis antes do merge. Não tratar validação parcial como aprovação da suíte completa.
