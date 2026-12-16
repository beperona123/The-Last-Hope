# Sistemas Core — The Last Hope

Detalhamento técnico dos subsistemas centrais em `Assets/Scripts/`. Para visão geral e fluxo de cenas, veja [`docs/arquitetura.md`](arquitetura.md); para a lista de puzzles e perigos, veja [`docs/entidades.md`](entidades.md).

## 1. Movimento do jogador, escadas e câmera

**Arquivos:** `Assets/Scripts/Player/CharacterControl.cs`, `LadderZone.cs`, `CameraFollow.cs`, `Assets/Scripts/World/WeaponRotate.cs`

- **Movimento e rampas (`CharacterControl`):** controla deslocamento horizontal, pulo, detecção de chão, subida/descida em rampas (até `maxSlopeAngle = 45°`), checagem de altura de queda fatal e estados de bloqueio (`talking`, `isClimbingLadder`).
- **Escadas (`LadderZone`):** detecta entrada/saída do jogador na zona de escada (`Tags.Player`) e coordena o engate/desengate com `E` e movimentação vertical com `W`/`S`.
- **Mira da arma (`WeaponRotate`):** rotaciona suavemente o sprite filho da arma gravitacional em direção ao cursor (enquanto o jogador não está morrendo nem bloqueado por `talking`) e executa *boxcast* (`WeaponBoxcast`) nas camadas `Floor` e `ObjMover`, restringindo o movimento horizontal do jogador (`canMove`, `canMoveLeft`, `canMoveRight`) quando a arma encosta em paredes ou rampas íngremes que não sejam `Tags.ObjMover`.
- **Câmera (`CameraFollow`):** acompanha o jogador restringindo a posição aos limites configurados por cena (`minX`, `maxX`, `minY`, `maxY`).

## 2. Levitação por física

**Arquivo:** `Assets/Scripts/Puzzles/MouseDrag.cs`

- **Movimento por velocidade:** em vez de teleportar o objeto para o cursor, ajusta a velocidade do `Rigidbody2D` proporcionalmente à distância até o mouse, mantendo colisões com o cenário e com outros objetos.
- **Rotação controlada:** trava rotação livre durante a levitação e gira o objeto em passos discretos pela roda do mouse; ao soltar, zera a velocidade para devolver o objeto à física normal.
- **Proteção contra exploração de puzzles:** verifica com raios ao redor/acima se o jogador está apoiado sobre o objeto (ou em objetos empilhados acima dele) e propaga `levitable` de cima para baixo (`UpdateLevitableFromObjectsAbove`) para impedir levitar o próprio apoio.
- **Bloqueios e feedback:** só permite levitar com Cassius em chão firme e fora de diálogos/inventário; muda a cor do sprite (`levitatingColor`) e oculta o cursor enquanto ativo.

## 3. Persistência e checkpoints

**Arquivos:** `Assets/Scripts/Save/SaveSystem.cs`, `PlayerData.cs`, `Assets/Scripts/World/CheckpointLoader.cs`, `SceneChangerCheckpoint.cs`

- **Formato:** grava `PlayerData` (`lastCheckpoint`: nome da cena) em JSON via `JsonUtility` no caminho `Path.Combine(Application.persistentDataPath, "playerCheckpoints.save")`.
- **Compatibilidade com saves legados:** `ReadSave()` captura `ArgumentException` caso encontre um arquivo antigo em `BinaryFormatter` (JSON inválido) e o trata como ausência de save (`null`), evitando travamentos.
- **Reset e botões de menu:** `ResetCheckpointData()` limpa o arquivo ao iniciar novo jogo (`CheckpointLoader.NewGame`); `DisableContinueButton` e `DisableLoadButton` consultam `SaveSystem` para habilitar ou desabilitar botões nos menus conforme a existência do save e o capítulo alcançado (`Scenes.Chapter1`, `Scenes.Chapter2`).

## 4. Diálogos e localização (PT / EN)

**Arquivos:** `Assets/Scripts/Dialogues/DialogueManager.cs`, `DialogueTrigger.cs`, `Dialogue.cs`, `Assets/Scripts/UI/Language.cs`, `LanguageVerifier.cs`, `TextLanguageChanger.cs`

- **Fila de falas (`DialogueManager`):** enfileira `names` e falas no idioma ativo (`PlayerPrefs` chave `language`, padrão `Portuguese`), trava o movimento do jogador (`CharacterControl.talking = true`), atualiza o retrato (`Cassius` / `Manibus` ou caixa de texto genérica) e digita caractere por caractere respeitando `delay` (padrão `0.2f` no script, serializado como `0.05` nas cenas).
- **Avanço:** `Space`, `Enter` ou `KeypadEnter` chamam `DisplayNextSentence()` enquanto a caixa está aberta (`animator.GetBool("isOpen")`).
- **Idioma persistido:** `Language` salva `Portuguese` ou `English` em `PlayerPrefs` (`PrefsKeys.Language`). `LanguageVerifier` e `TextLanguageChanger` sincronizam elementos de UI com a preferência salva.

## 5. Inventário e itens

**Arquivos:** `Assets/Scripts/Items/Inventory.cs`, `ItemDescription.cs`, `Assets/Scripts/World/Pickup.cs`, `DropItem.cs`

- **Ciclo de vida:** o inventário não é persistido entre cenas nem no arquivo de save; cada área começa com os slots limpos.
- **Coleta e uso:** `Pickup` detecta o jogador, registra o item em `CharacterControl.AddItem`, instancia o botão do item (`itemButton`) no primeiro slot livre do `Inventory` e, especificamente para `Time Capsule 1`, dispara o diálogo associado. Abrir/fechar com `I` alterna `Inventory` / `In-Game` e trava o personagem (`player.talking`).
- **Remoção:** `Inventory.RemoveItem(name)` localiza e destrói o filho `<name> Inventory(Clone)` quando um puzzle consome o item; `DropItem.Drop()` limpa itens descartados.

## 6. Áudio e interface de pausa

**Arquivos:** `Assets/Scripts/Audio/MusicTheme.cs`, `Volume.cs`, `VolumeController.cs`, `Assets/Scripts/UI/Pause.cs`

- **Trilha contínua (`MusicTheme`):** usa `DontDestroyOnLoad` para manter a música tocando entre cenas; ao encontrar outro objeto com `Tags.Music`, mantém o atual se tiver o mesmo `name` do GameObject (destruindo a cópia nova) ou substitui o anterior caso o `name` seja diferente. Atualiza o volume em `Update()` a partir de `PlayerPrefs` (`sTVolume`).
- **Controles de volume (`Volume`, `VolumeController`):** sincronizam sliders da tela de configurações com `PlayerPrefs` (`sTVolume` para trilha sonora, `fXVolume` para efeitos).
- **Pausa (`Pause`):** controla o menu de pausa (`Esc`, ignorado enquanto o inventário está aberto), alternando `PauseMenu` / `In-Game`, travando o jogador via `player.talking` (sem alterar `Time.timeScale`) e permitindo retornar ao `MainMenu`.
