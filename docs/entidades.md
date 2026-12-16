# Entidades, Quebra-Cabeças e Perigos — The Last Hope

Inventário consolidado dos elementos interativos, quebra-cabeças e perigos de cenário implementados em `Assets/Scripts/Puzzles/`, `Assets/Scripts/World/` e `Assets/Scripts/Player/`. Para a visão geral e os sistemas Core, veja [`docs/arquitetura.md`](arquitetura.md) e [`docs/sistemas.md`](sistemas.md).

## Quebra-cabeças e terminais

| Componente | Script (`Assets/Scripts/Puzzles/`) | Comportamento verificado no código |
|---|---|---|
| **Objeto levitável** | `MouseDrag.cs` | Objeto com tag `ObjMover` movido e girado por física via mouse; bloqueia levitação se o jogador estiver apoiado nele ou em objetos acima |
| **Terminal de senha** | `PasswordManager.cs`, `Password.cs` | Conduz sequência bilíngue (*antes → entrada de senha → resposta certa ou errada*) e expõe `rightPassword` para destravar mecanismos |
| **Terminal de escolha (Sim/Não)** | `YesOrNoManager.cs`, `YesOrNoText.cs` | Exibe falas bilíngues com decisão binária (`yes` / `no`) usada por terminais e válvulas |
| **Terminal da usina** | `PlantTerminal.cs` | Coordena interação no interior da usina: diálogo sem chave, escolha que consome `Key`, entrada de senha que define `passwordCorrect` e destrói `Water`, além de diálogo de estado concluído |
| **Porta da usina / emperrada** | `PlantDoor.cs`, `JammedDoor.cs` | Controla animação de abrir/fechar (`doorOpen`) com `E`; `JammedDoor` mantém a porta travada com diálogo até `Plant Terminal` marcar `passwordCorrect` |
| **Caixa metálica ativa** | `MetalBoxActive.cs` | Aplica a tag `ObjMover` (tornando a caixa levitável) quando `Plant Terminal` marca `passwordCorrect` |
| **Sistema de válvulas** | `ValveController.cs`, `ValveTrigger.cs` | Permite girar 6 válvulas para esquerda ou direita via escolha (liberado após `passwordCorrect`); na combinação certa (`valveComplete`), aciona `Steam Pipe` por 5 s e destrói `Broken Plant Wall` |
| **Gatilhos de fachada (usina / torre)** | `PlantTrigger.cs`, `TowerTrigger.cs` | Alternam o parâmetro `visible` do `Animator` (`false` ao entrar, `true` ao sair) quando o jogador cruza a área interna da usina ou da torre |

## Perigos do cenário

| Perigo | Script | Comportamento verificado no código |
|---|---|---|
| **Gêiser de água** | `World/GeyserWater.cs` | Sincroniza ativação/colisão de água com a duração dos clipes de animação (`UpdateGeyserAnimClipTimes`) |
| **Gotas de lava** | `World/LavaDrop.cs` | Controla ciclo de queda de lava sincronizado com os clipes de animação (`UpdateDropAnimClipTimes`) |
| **Lava ascendente** | `World/LavaClimb.cs` | Dispara subida da lava quando o jogador entra no gatilho (`Tags.Player`) no Capítulo 2 |
| **Rochas de magma** | `Puzzles/MagmaRockTrigger.cs` | Lança um conjunto de rochas médias e pequenas (`numberOfRocks`, padrão `8`) uma única vez quando o jogador cruza o gatilho |
| **Zona de destruição de objetos** | `Player/Kill.cs` | Em colisão 2D, destrói objetos com tag `ObjMover` que caem fora da área jogável |

## Objetos de mundo e progressão

| Elemento | Script (`Assets/Scripts/World/`) | Comportamento verificado no código |
|---|---|---|
| **Item coletável** | `Pickup.cs` | Ao pressionar `E`, registra o item em `CharacterControl.AddItem`, adiciona o botão ao `Inventory`, destrói o objeto no cenário e (para `Time Capsule 1`) dispara diálogo |
| **Gatilho de destruição única** | `ObjectDestroy.cs` | Destrói a si mesmo quando o jogador entra no trigger (`Tags.Player`) |
| **Checkpoint de troca de cena** | `SceneChangerCheckpoint.cs` | Salva a próxima cena em `SaveSystem` e carrega a fase seguinte (exige `Time Capsule 1` no fim do Capítulo 1) |
| **Cena final** | `TheEnd.cs` | Dispara diálogo final, reproduz o vídeo de encerramento respeitando `PrefsKeys.SoundtrackVolume` e retorna ao `MainMenu` |
