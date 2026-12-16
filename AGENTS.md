# AGENTS.md
# Toda mudança de planejamento (aqui ou no planejamento geral) deve atualizar a issue de planejamento (mãe) e suas subissues no GitHub Issues.

## Planejamento e Issues
- **Fonte única de verdade do planejamento:** issue mãe [#1 — Planejamento Go Public](https://github.com/beperona123/The-Last-Hope/issues/1) e suas subissues no GitHub Issues.
- Ao alterar escopo, estimativa (h), prazo ou critérios de aceite, atualize imediatamente a subissue correspondente e o resumo na issue `#1`.
- **Fluxo de trabalho:** trabalhe com no máximo **1 branch e 1 PR por subissue**, mantendo cada entrega restrita aos critérios de aceite (escopo enxuto de portfólio — prazo geral `04/01/2027`).

## Regras específicas do projeto (Unity 6000.7.0f1)
- **Preservação de `.meta`:** ao mover, renomear ou remover scripts/assets em `Assets/`, preserve os arquivos `.meta` (GUIDs) ou faça a operação pelo Unity Editor para evitar `Missing Script` em cenas e prefabs.
- **Visibilidade do repositório:** mantenha o repositório **privado** até confirmação explícita do usuário na etapa de Go Public.
- **Decisões ambíguas:** pergunte ao usuário antes de mudar escopo, arquitetura ou visibilidade do repositório.

## Documentação Viva (PT-BR)

Toda documentação técnica deste repositório segue padrão PT-BR (exceto exceções intencionais como `README.en.md` e `LICENSE.txt`).

| Área alterada no código | Documentação a atualizar |
|---|---|
| `ProjectSettings/EditorBuildSettings.asset`, `Assets/Scripts/Common/`, estrutura de pastas | [`docs/arquitetura.md`](docs/arquitetura.md) |
| `Assets/Scripts/Player/`, `Save/`, `Dialogues/`, `Items/`, `Audio/`, `UI/`, `Puzzles/MouseDrag.cs` | [`docs/sistemas.md`](docs/sistemas.md) |
| `Assets/Scripts/Puzzles/`, `Assets/Scripts/World/` (puzzles, perigos e interativos) | [`docs/entidades.md`](docs/entidades.md) |

- **Ao entregar feature ou mudança arquitetural:** atualize no mesmo PR os documentos mapeados acima.
- **Manutenção contínua:** se notar divergência entre documentação e código durante qualquer tarefa, corrija o documento junto.
- **Sem excesso de arquivos:** mantenha a documentação agrupada por domínio em `docs/`; não crie um `.md` por cena, puzzle ou inimigo.
