# Arquitetura — The Last Hope

Documentação técnica da arquitetura do projeto **The Last Hope** (Unity `6000.7.0f1`, C#), refletindo a implementação atual em `Assets/Scripts/` e `ProjectSettings/EditorBuildSettings.asset`.

- Sistemas centrais (movimento, levitação, save, diálogos, áudio e inventário): [`docs/sistemas.md`](sistemas.md)
- Quebra-cabeças, perigos e objetos interativos: [`docs/entidades.md`](entidades.md)

## Visão geral

O jogo é estruturado em **cenas independentes da Unity**, com scripts C# organizados por domínio sob o namespace raiz `TheLastHope` (`Assets/Scripts/`). Não há contêiner de injeção de dependência nem gerenciador global único: os componentes se comunicam por referências configuradas no Inspector, busca de cena (`GameObject.Find`, `FindAnyObjectByType`), tags centralizadas (`Tags`) e persistência local (`SaveSystem` e `PlayerPrefs`).

### Domínios em `Assets/Scripts/`

| Pasta / Namespace | Responsabilidade | Scripts principais |
|---|---|---|
| `Common/` (`TheLastHope`) | Constantes compartilhadas de tags, nomes de cenas, chaves de `PlayerPrefs` e idiomas | `Constants.cs` |
| `Player/` (`TheLastHope.Player`) | Movimento 2D, rampas, escadas, câmera limitada e destruição de objetos movíveis fora de limite | `CharacterControl.cs`, `LadderZone.cs`, `CameraFollow.cs`, `Kill.cs` |
| `Puzzles/` (`TheLastHope.Puzzles`) | Levitação por física e mecânicas de quebra-cabeça (senhas, escolhas, válvulas, portas, terminal) | `MouseDrag.cs`, `PasswordManager.cs`, `YesOrNoManager.cs`, `ValveController.cs`, `PlantTerminal.cs` |
| `Dialogues/` (`TheLastHope.Dialogues`) | Fila de falas bilíngue com efeito de digitação e retrato do falante | `DialogueManager.cs`, `DialogueTrigger.cs`, `Dialogue.cs` |
| `Items/` (`TheLastHope.Items`) | Inventário efêmero por cena e descrição de itens | `Inventory.cs`, `ItemDescription.cs` |
| `Save/` (`TheLastHope.Save`) | Persistência do último checkpoint em JSON local | `SaveSystem.cs`, `PlayerData.cs` |
| `World/` (`TheLastHope.World`) | Transição de cenas, checkpoints, coleta de itens, perigos do cenário, mira da arma e cena final | `SceneChangerCheckpoint.cs`, `CheckpointLoader.cs`, `Pickup.cs`, `WeaponRotate.cs`, `TheEnd.cs` |
| `UI/` (`TheLastHope.UI`) | Menus, pausa, alternância de idioma e estado dos botões de continuar/carregar | `MainMenuButtonController.cs`, `Pause.cs`, `Language.cs`, `DisableContinueButton.cs`, `DisableLoadButton.cs` |
| `Audio/` (`TheLastHope.Audio`) | Trilha persistente entre cenas e controle de volume de música e efeitos | `MusicTheme.cs`, `Volume.cs`, `VolumeController.cs` |

## Fluxo entre subsistemas

```mermaid
flowchart LR
    Input["Entrada (Teclado / Mouse)"]
    Mundo["Cenário e Gatilhos (World)"]
    UI["Menus e Pausa (UI)"]

    subgraph CORE["Núcleo de Gameplay"]
        Player["CharacterControl + LadderZone"]
        Levitacao["MouseDrag + WeaponRotate"]
        Puzzles["Terminais, Válvulas e Portas"]
        Inventario["Inventory"]
        Dialogos["DialogueManager"]
    end

    Save["SaveSystem (JSON)"]
    Audio["MusicTheme + PlayerPrefs"]

    Input --> Player
    Input --> Levitacao
    Levitacao --> Puzzles
    Puzzles --> Inventario
    Mundo --> Player
    Mundo --> Dialogos
    Mundo --> Inventario
    Mundo --> Save
    UI --> Save
    UI --> Audio
```

## Fluxo de cenas e game loop

As 18 cenas habilitadas em `ProjectSettings/EditorBuildSettings.asset` dividem-se em **menus** e **progressão linear** gerenciada por `SceneChangerCheckpoint.NextScene` (`Assets/Scripts/World/SceneChangerCheckpoint.cs`):

### Cenas de menu e interface

`TitleScreen` → `MainMenu` ↔ (`Load`, `Opcoes`, `Configurations`, `Sobreojogo`, `Comojogar`, `Credits`).

### Progressão de fases (Capítulos 1 e 2)

```mermaid
flowchart LR
    T["FaseTutorial"] --> F1["Fase1parte1"]
    F1 --> F2["Fase1parte2"]
    F2 --> F3["Fase1parte3"]
    F3 --> F4["Fase1parte4"]
    F4 --> FF["Fase1final"]
    FF --> FF1["Fase1final1"]
    FF1 --> FF2["Fase1final2"]
    FF2 -->|"requer Time Capsule 1"| C2L["Chapter 2 - Lava"]
    C2L --> C2P["Chapter 2 - Power Plant"]
    C2P -->|"TheEnd"| Menu["MainMenu"]
```

- **Avanço e checkpoint:** ao encostar no gatilho `SceneChangerCheckpoint`, o jogo grava o nome da próxima cena em `playerCheckpoints.save` via `SaveSystem.SaveLastCheckpointData` e carrega a cena seguinte. Além disso, `CharacterControl.Start()` grava checkpoint automaticamente ao entrar em `FaseTutorial`, `Fase1parte1` e `Chapter 2 - Lava`.
- **Trava do Capítulo 1:** em `Fase1final2`, a transição para `Chapter 2 - Lava` exige que o jogador tenha o item `Time Capsule 1` no inventário (`CharacterControl.HasItem`).
- **Morte e recarga:** ao morrer (queda, lava, perigos ou impacto pesado), o jogador retorna ao menu ou recarrega a última cena salva (`CheckpointLoader`). Como apenas o nome da cena é persistido, a área reinicia do início com inventário vazio.

## Contratos e acoplamentos importantes

- **Constantes centrais (`Assets/Scripts/Common/Constants.cs`):** tags (`Player`, `ObjMover`, `Floor`, `Lava`, `Death`, `Text Item`, `Music`), nomes de cenas (`Scenes`), chaves de `PlayerPrefs` (`language`, `sTVolume`, `fXVolume`) e strings de idioma (`Portuguese`, `English`).
- **Acoplamentos por nome/hierarquia na cena:** `DialogueManager` busca `Box`, `ID`, `Dialogue Box` e `Player` por nome; `Inventory` busca `Inventory` e `In-Game`; `Pause` busca `PauseMenu` e `In-Game`; `CharacterControl` busca `GameOver` e depende do filho de índice `1` do `Player` ser o ícone de interação (`eIcon`, também acessado por `LadderZone`, `DialogueTrigger`, `Pickup`, `PlantDoor`, `PlantTerminal`, `ValveTrigger` e `TheEnd`); `Pickup` busca `Game Manager`; `JammedDoor` e `MetalBoxActive` buscam `Plant Terminal`; `PlantTerminal` destrói `Water`; `ValveController` busca `Steam Pipe` e destrói `Broken Plant Wall`; `TheEnd` busca `Video UI`. Alterar nomes ou ordem de filhos nos prefabs/cenas quebra essas referências.
- **Preservação de `.meta`:** todos os scripts e prefabs em `Assets/` dependem dos GUIDs nos arquivos `.meta` para manter referências intactas nas cenas.
