# The Last Hope

**Português** | [English](README.en.md)

![Unity](https://img.shields.io/badge/Unity-6000.7.0f1-black?logo=unity)
![C#](https://img.shields.io/badge/C%23-239120?logo=csharp&logoColor=white)
![2D Platformer](https://img.shields.io/badge/gênero-plataforma%202D-8A2BE2)
![Plataforma](https://img.shields.io/badge/plataforma-Windows%20PC-0078D6)
![Equipe](https://img.shields.io/badge/equipe-4%20pessoas-orange)

**The Last Hope** é um jogo de plataforma 2D para PC, feito em Unity e C#. Foi o meu trabalho de conclusão de curso (TCC) na faculdade, desenvolvido por uma equipe de quatro pessoas. Você controla Cassius, um cientista que explora o planeta Domum em busca de seus ancestrais e enfrenta quebra-cabeças, armadilhas e desastres naturais para descobrir o segredo do planeta.

![Jogabilidade: Cassius anda, pula e move um tronco com levitação pelo mouse](Documentations/media/gameplay-levitacao.gif)

> Cassius andando, pulando e movendo um tronco com a mecânica de levitação (mouse para pegar, roda do mouse para girar).

| Menu principal | Tutorial |
| :---: | :---: |
| ![Menu principal](Documentations/media/01-menu-principal.png) | ![Fase tutorial](Documentations/media/02-tutorial.png) |
| **Capítulo 2 - Lava** | **Capítulo 2 - Usina** |
| ![Capítulo da lava](Documentations/media/03-capitulo2-lava.png) | ![Capítulo da usina](Documentations/media/04-capitulo2-usina.png) |

## Resumo

The Last Hope explora os efeitos da interação humana sobre o meio ambiente. Ambientado no planeta pós-apocalíptico Domum, o jogo liga a exploração irresponsável de recursos a desastres ambientais e destaca a importância da conservação e do uso sustentável da natureza. O jogo está disponível em português e em inglês.

## Meu papel na equipe

Eu criei **todos os scripts e diálogos** e montei **todo o level design na Unity** (cenas, quebra-cabeças e layout das fases). O roteiro foi dividido na equipe: **Lucas** e **Alex** escreveram partes diferentes da história, e **Ehlmer** fez o **design de som e a música**. Também sou autor de **todos os documentos** da pasta `Documentations/` (GDD, Plano de Teste e Métricas QGM), que também listam as ferramentas usadas no projeto.

## Principais sistemas

- **Movimento do personagem:** andar, pular e subir escadas, com detecção de chão e paredes via `Physics2D.BoxCast`, velocidade ajustada à inclinação (`maxSlopeAngle`) e morte por queda (`CharacterControl`).
- **Levitação telecinética:** o jogador pega objetos com o mouse e os move/gira (roda do mouse) para resolver quebra-cabeças; o objeto segue o cursor por velocidade do `Rigidbody2D` (`MouseDrag`).
- **Quebra-cabeças:** terminais de senha, perguntas sim/não, válvulas, portas de planta, portas emperradas, torres e caixas de metal móveis (`Puzzles`).
- **Sistema de diálogo:** texto digitado com retrato do personagem, fila de falas e textos em PT/EN (`DialogueManager`, `Dialogue`).
- **Inventário e itens:** coleta de itens, descrições e verificação de itens que liberam puzzles (`Inventory`, `Pickup`).
- **Checkpoints e save/load:** o último checkpoint é gravado em disco e restaurado pelos botões Continuar/Carregar (`SaveSystem`, `PlayerData`, `CheckpointLoader`).
- **UI e localização:** menu principal, pausa, opções (idioma e volume), créditos e tela "como jogar", com troca de texto por idioma (`Language`, `TextLanguageChanger`).
- **Áudio:** trilhas por capítulo e controle de volume (`Level1Theme`, `MainTheme`, `VolumeController`).
- **Perigos do cenário:** gêiseres temporizados, gotas de lava, lava que sobe e rochas de magma lançadas quando o jogador cruza um gatilho (`GeyserWater`, `LavaDrop`, `LavaClimb`, `MagmaRockTrigger`).

## Arquitetura

Todo o código de jogo fica em `Assets/Scripts/`, dividido por domínio em pastas e namespaces C# (`TheLastHope.<Domínio>`):

| Pasta / namespace | Responsabilidade | Exemplos |
| --- | --- | --- |
| `Player` (`TheLastHope.Player`) | Controle do personagem, câmera, escadas, zonas de morte | `CharacterControl`, `CameraFollow`, `LadderZone`, `Kill` |
| `Puzzles` (`TheLastHope.Puzzles`) | Quebra-cabeças e objetos móveis | `MouseDrag`, `PasswordManager`, `ValveController`, `YesOrNoManager` |
| `Dialogues` (`TheLastHope.Dialogues`) | Dados, gatilhos e apresentação dos diálogos | `DialogueManager`, `DialogueTrigger`, `Dialogue` |
| `Items` (`TheLastHope.Items`) | Inventário e descrição de itens | `Inventory`, `ItemDescription` |
| `World` (`TheLastHope.World`) | Cenário, perigos, troca de cenas, capítulos | `GeyserWater`, `LavaClimb`, `Pickup`, `SceneChange`, `TheEnd` |
| `UI` (`TheLastHope.UI`) | Menus, pausa, idioma, opções | `MainMenuButtonController`, `Pause`, `Language`, `Configurar` |
| `Audio` (`TheLastHope.Audio`) | Música e volume | `MainTheme`, `Level1Theme`, `VolumeController` |
| `Save` (`TheLastHope.Save`) | Persistência | `SaveSystem`, `PlayerData` |

`Assets/` também guarda as cenas (`Scenes/`: menus, tutorial, partes do capítulo 1, capítulo 2 - lava e usina, créditos), animações e animators, prefabs, sprites, músicas e vídeos. Os scripts se encontram principalmente por `FindObjectOfType`, e as cenas ligam os botões de UI a métodos públicos por `UnityEvent`.

### Decisões técnicas e melhorias pós-TCC

- **Atualização da Unity:** o projeto foi entregue como TCC na Unity `2018.4.5f1` e depois atualizado para a **Unity `6000.7.0f1`** (pacotes obsoletos removidos, erros de compilação corrigidos e as 18 cenas revisadas). O estado original do TCC está preservado na tag [`v1.0-tcc-2018.4.5f1`](https://github.com/beperona123/The-Last-Hope/tree/v1.0-tcc-2018.4.5f1).
- **Organização do código:** os scripts ficavam soltos em uma única pasta; agora estão em pastas por domínio com namespaces `TheLastHope.*`. Os arquivos foram movidos junto com seus `.meta`, então nenhum GUID mudou e nenhuma cena ou prefab perdeu referência de script.
- **Assets grandes:** áudio, imagens e vídeos são versionados com Git LFS (veja `.gitattributes`).

## Controles

| Ação | Entrada |
| --- | --- |
| Mover | `A` / `D` ou setas `Esquerda` / `Direita` |
| Subir escada | `W` / `S` ou setas `Cima` / `Baixo` |
| Pular | `Espaço` |
| Interagir / pegar / ler | `E` |
| Avançar diálogo | `Espaço` ou `Enter` |
| Pegar e mover objeto (levitação) | Botão esquerdo do mouse, depois mova o mouse |
| Girar o objeto levitando | Roda do mouse |
| Soltar o objeto | Botão esquerdo do mouse novamente |
| Inventário | `I` |
| Pausa | `Esc` |

Cassius sempre olha na direção do cursor do mouse, então mire com o mouse enquanto anda.

## Jogar

Baixe a versão mais recente na página de [**Releases**](https://github.com/beperona123/The-Last-Hope/releases) e siga o `HowToInstall.txt`. A release atual (`v1.0.0-alpha`) é a build original do TCC (Windows).

## Abrir o projeto na Unity

1. Instale o [Git LFS](https://git-lfs.com/) e rode `git lfs install` uma vez.
2. Clone o repositório (`git clone https://github.com/beperona123/The-Last-Hope.git`).
3. Instale a **Unity `6000.7.0f1`** pelo Unity Hub e adicione a pasta do projeto.
4. Abra a cena `Assets/Scenes/MainMenu.unity` (ou `FaseTutorial.unity` para ir direto ao tutorial) e clique em **Play**.

## Documentação

Os documentos abaixo estão em `Documentations/`, em português, e também listam as ferramentas usadas no projeto:

| Documento | Descrição |
| --- | --- |
| [GDD.pdf](Documentations/GDD.pdf) | Game Design Document: conceito, mecânicas, história, personagens, fases e design geral. |
| [Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf](<Documentations/Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf>) | Plano de Teste: procedimentos, estratégias e resultados esperados dos testes. |
| [Métricas de The Last Hope a partir da técnica QGM.pdf](<Documentations/Métricas de The Last Hope a partir da técnica QGM.pdf>) | Métricas de teste definidas com a técnica QGM, usadas para avaliar desempenho, estabilidade e experiência do usuário. |

Os screenshots e o GIF deste README estão em `Documentations/media/`.
