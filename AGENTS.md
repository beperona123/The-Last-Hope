# AGENTS.md
# Toda mudança de planejamento (aqui ou no planejamento geral) deve atualizar a issue de planejamento (mãe) e suas subissues no GitHub Issues.

## Planejamento e Issues
- **Fonte única de verdade do planejamento:** issue mãe [#1 — Planejamento Go Public](https://github.com/beperona123/The-Last-Hope/issues/1) e suas subissues no GitHub Issues.
- Ao alterar escopo, estimativa (h), prazo ou critérios de aceite, atualize imediatamente a subissue correspondente e o resumo na issue `#1`.
- **Fluxo de trabalho:** trabalhe com no máximo **1 branch e 1 PR por subissue**, mantendo cada entrega restrita aos critérios de aceite (escopo enxuto de portfólio — prazo geral `04/01/2027`).

## Regras específicas do projeto (Unity 2018.4.5f1)
- **Preservação de `.meta`:** ao mover, renomear ou remover scripts/assets em `Assets/`, preserve os arquivos `.meta` (GUIDs) ou faça a operação pelo Unity Editor para evitar `Missing Script` em cenas e prefabs.
- **Visibilidade do repositório:** mantenha o repositório **privado** até confirmação explícita do usuário na etapa de Go Public.
- **Decisões ambíguas:** pergunte ao usuário antes de mudar escopo, arquitetura ou visibilidade do repositório.
