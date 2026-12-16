# Entidades, Quebra-Cabeças e Perigos — The Last Hope

Inventário consolidado dos elementos interativos, quebra-cabeças e perigos de cenário implementados em `Assets/Scripts/Puzzles/`, `Assets/Scripts/World/` e `Assets/Scripts/Player/`. Para a visão geral e os sistemas Core, veja [`docs/arquitetura.md`](arquitetura.md) e [`docs/sistemas.md`](sistemas.md).

## Quebra-cabeças e terminais

| Componente | Script (`Assets/Scripts/Puzzles/`) | Comportamento verificado no código |
|---|---|---|
| **Objeto levitável** | `MouseDrag.cs` | Objeto com tag `ObjMover` movido e girado por física via mouse; bloqueia levitação se o jogador estiver apoiado nele ou em objetos acima |
| **Terminal de senha** | `PasswordManager.cs`, `Password.cs` | Conduz sequência bilíngue (*antes → entrada de senha → resposta certa ou errada*) e expõe `rightPassword` para destravar mecanismos |
| **Terminal de escolha (Sim/Não)** | `YesOrNoManager.cs`, `YesOrNoText.cs` | Exibe falas bilíngues com decisão binária (`yes` / `no`) usada por terminais e válvulas |
| **Terminal da usina** | `PlantTerminal.cs`, `PlantTrigger.cs` | Coordena interação no interior da usina: diálogo sem chave, escolha, senha e estado concluído que libera portas e caixas metálicas |
| **Porta da usina / emperrada** | `PlantDoor.cs`, `JammedDoor.cs` | Controla animação e liberação de passagem conforme gatilho do jogador ou estado do quebra-cabeça |
| **Caixa metálica ativa** | `MetalBoxActive.cs` | Ativa/libera a caixa metálica usada nos puzzles da usina |
| **Sistema de válvulas** | `ValveController.cs`, `ValveTrigger.cs` | Permite girar válvulas para esquerda ou direita via escolha; quando a combinação correta é atingida (`valveComplete`), destrói `Broken Plant Wall` |
| **Gatilho da torre** | `TowerTrigger.cs` | Zona de gatilho que detecta o jogador (`Tags.Player` ou layer `Player`) para interações da torre |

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
| **Item coletável** | `Pickup.cs` | Exibe diálogo ao interagir e adiciona o item ao `Inventory`, destruindo o objeto no cenário |
| **Gatilho de destruição única** | `ObjectDestroy.cs` | Destrói a si mesmo quando o jogador entra no trigger (`Tags.Player`) |
| **Checkpoint de troca de cena** | `SceneChangerCheckpoint.cs` | Salva a próxima cena em `SaveSystem` e carrega a fase seguinte (exige `Time Capsule 1` no fim do Capítulo 1) |
| **Cena final** | `TheEnd.cs` | Dispara diálogo final, reproduz o vídeo de encerramento respeitando `PrefsKeys.SoundtrackVolume` e retorna ao `MainMenu` |
