<div align="center">

![The Last Hope](Documentations/media/banner.png)

**Jogo de plataforma 2D em pixel art: um cientista, um planeta extinto e quebra-cabeças de telecinese.**

**Português** | [English](README.en.md)

![Unity](https://img.shields.io/badge/Unity-6000.7.0f1-d6ae90?style=flat-square&logo=unity&logoColor=d6ae90&labelColor=081014)
![C#](https://img.shields.io/badge/C%23-linguagem-d6ae90?style=flat-square&logo=csharp&logoColor=d6ae90&labelColor=081014)
![Gênero](https://img.shields.io/badge/gênero-plataforma%202D-c0607a?style=flat-square&labelColor=081014)
![Plataforma](https://img.shields.io/badge/plataforma-Windows-d6ae90?style=flat-square&labelColor=081014)
![Equipe](https://img.shields.io/badge/equipe-4%20pessoas-c0607a?style=flat-square&labelColor=081014)

[**Baixar o jogo**](https://github.com/beperona123/The-Last-Hope/releases) · [Documentação](#documentação) · [Abrir no Unity](#abrir-o-projeto-na-unity)

</div>

## Índice

- [Sobre o jogo](#sobre-o-jogo)
- [Demonstração](#demonstração)
- [Principais sistemas](#principais-sistemas)
- [Como jogar](#como-jogar)
- [Arquitetura e decisões técnicas](#arquitetura-e-decisões-técnicas)
- [Abrir o projeto na Unity](#abrir-o-projeto-na-unity)
- [Documentação](#documentação)
- [Equipe e créditos](#equipe-e-créditos)

## Sobre o jogo

**The Last Hope** é um jogo de plataforma 2D para PC, feito em Unity e C#. Você controla Cassius, um cientista de outro planeta que explora Domum, um mundo pós-apocalíptico cujos habitantes foram extintos, para descobrir o que aconteceu. No caminho enfrenta quebra-cabeças, armadilhas e desastres naturais.

O jogo liga a exploração irresponsável dos recursos naturais aos desastres ambientais que destruíram o planeta, e destaca a importância da conservação e do uso sustentável da natureza. Está disponível em **português e inglês**.

Foi o trabalho de conclusão de curso (TCC) de Tecnologia em Jogos Digitais na Faculdade Impacta de Tecnologia (2019), desenvolvido por uma equipe de quatro pessoas.

**Status:** projeto concluído. Depois do TCC, foi atualizado da Unity 2018.4.5f1 para a **Unity 6000.7.0f1** e teve o código reorganizado (veja [Arquitetura](#arquitetura-e-decisões-técnicas)). A build original do TCC está na [release `v1.0.0-alpha`](https://github.com/beperona123/The-Last-Hope/releases).

## Demonstração

![Jogabilidade: Cassius anda, pula e move um tronco com levitação pelo mouse](Documentations/media/gameplay-levitacao.gif)

*Cassius andando, pulando e movendo um tronco com a levitação (mouse para pegar, roda do mouse para girar).*

| Menu principal | Tutorial |
| :---: | :---: |
| ![Menu principal](Documentations/media/01-menu-principal.png) | ![Fase tutorial](Documentations/media/02-tutorial.png) |
| **Capítulo 2: Lava** | **Capítulo 2: Usina** |
| ![Capítulo da lava](Documentations/media/03-capitulo2-lava.png) | ![Capítulo da usina](Documentations/media/04-capitulo2-usina.png) |

## Principais sistemas

- **Movimento do personagem:** andar, pular e subir escadas, com detecção de chão e paredes via `Physics2D.BoxCast`, velocidade ajustada à inclinação (`maxSlopeAngle`) e morte por queda (`CharacterControl`).
- **Levitação telecinética:** o jogador pega objetos com o mouse e os move e gira (roda do mouse) para resolver quebra-cabeças; o objeto segue o cursor pela velocidade do `Rigidbody2D` (`MouseDrag`).
- **Quebra-cabeças:** terminais de senha, perguntas sim/não, válvulas, portas de planta, portas emperradas, torres e caixas de metal móveis (`Puzzles`).
- **Diálogos:** texto digitado com retrato do personagem, fila de falas e textos em PT/EN (`DialogueManager`, `Dialogue`).
- **Inventário e itens:** coleta de itens, descrições e verificação de itens que liberam puzzles (`Inventory`, `Pickup`).
- **Checkpoints e save/load:** o último checkpoint é gravado em disco e restaurado pelos botões Continuar/Carregar (`SaveSystem`, `PlayerData`, `CheckpointLoader`).
- **UI e localização:** menu principal, pausa, opções (idioma e volume), créditos e tela "como jogar", com troca de texto por idioma (`Language`, `TextLanguageChanger`).
- **Áudio:** trilhas por capítulo e controle de volume (`Level1Theme`, `MainTheme`, `VolumeController`).
- **Perigos do cenário:** gêiseres temporizados, gotas de lava, lava que sobe e rochas de magma lançadas quando o jogador cruza um gatilho (`GeyserWater`, `LavaDrop`, `LavaClimb`, `MagmaRockTrigger`).

## Como jogar

Baixe a versão mais recente na página de [**Releases**](https://github.com/beperona123/The-Last-Hope/releases) e siga o `HowToInstall.txt`. Requer Windows.

### Controles

| Ação | Entrada |
| --- | --- |
| Mover | `A` / `D` ou setas `←` / `→` |
| Subir escada | `W` / `S` ou setas `↑` / `↓` |
| Pular | `Espaço` |
| Interagir / pegar / ler | `E` |
| Avançar diálogo | `Espaço` ou `Enter` |
| Pegar e mover objeto (levitação) | Botão esquerdo do mouse, depois mova o mouse |
| Girar o objeto levitando | Roda do mouse |
| Soltar o objeto | Botão esquerdo do mouse novamente |
| Inventário | `I` |
| Pausa | `Esc` |

Cassius sempre olha na direção do cursor, então mire com o mouse enquanto anda.

## Arquitetura e decisões técnicas

Todo o código de jogo fica em `Assets/Scripts/`, dividido por domínio em pastas e namespaces C# (`TheLastHope.<Domínio>`):

| Pasta / namespace | Responsabilidade | Exemplos |
| --- | --- | --- |
| `Player` | Controle do personagem, câmera, escadas, zonas de morte | `CharacterControl`, `CameraFollow`, `LadderZone`, `Kill` |
| `Puzzles` | Quebra-cabeças e objetos móveis | `MouseDrag`, `PasswordManager`, `ValveController`, `YesOrNoManager` |
| `Dialogues` | Dados, gatilhos e apresentação dos diálogos | `DialogueManager`, `DialogueTrigger`, `Dialogue` |
| `Items` | Inventário e descrição de itens | `Inventory`, `ItemDescription` |
| `World` | Cenário, perigos, troca de cenas, capítulos | `GeyserWater`, `LavaClimb`, `Pickup`, `SceneChange`, `TheEnd` |
| `UI` | Menus, pausa, idioma, opções | `MainMenuButtonController`, `Pause`, `Language`, `Configurar` |
| `Audio` | Música e volume | `MainTheme`, `Level1Theme`, `VolumeController` |
| `Save` | Persistência | `SaveSystem`, `PlayerData` |

`Assets/` também guarda as cenas (`Scenes/`: menus, tutorial, partes do capítulo 1, capítulo 2 com lava e usina, créditos), animações e animators, prefabs, sprites, músicas e vídeos. Os scripts se encontram principalmente por `FindObjectOfType`, e as cenas ligam os botões de UI a métodos públicos por `UnityEvent`.

**Melhorias depois do TCC:**

- **Unity 6000.7.0f1:** o projeto foi entregue na Unity `2018.4.5f1` e depois atualizado (pacotes obsoletos removidos, erros de compilação corrigidos e as 18 cenas revisadas). O estado original do TCC está na tag [`v1.0-tcc-2018.4.5f1`](https://github.com/beperona123/The-Last-Hope/tree/v1.0-tcc-2018.4.5f1).
- **Organização do código:** os scripts ficavam soltos em uma única pasta; agora estão em pastas por domínio, com namespaces `TheLastHope.*`. Os arquivos foram movidos junto com seus `.meta`, então nenhum GUID mudou e nenhuma cena ou prefab perdeu referência de script.
- **Assets grandes:** áudio, imagens e vídeos são versionados com Git LFS (veja `.gitattributes`).

## Abrir o projeto na Unity

1. Instale o [Git LFS](https://git-lfs.com/) e rode `git lfs install` uma vez.
2. Clone o repositório: `git clone https://github.com/beperona123/The-Last-Hope.git`
3. Instale a **Unity `6000.7.0f1`** pelo Unity Hub e adicione a pasta do projeto.
4. Abra a cena `Assets/Scenes/MainMenu.unity` (ou `FaseTutorial.unity` para ir direto ao tutorial) e clique em **Play**.

## Documentação

Os documentos estão em `Documentations/`, em português. Eles também listam as ferramentas usadas no projeto.

| Documento | Descrição |
| --- | --- |
| [GDD.pdf](Documentations/GDD.pdf) | Game Design Document: conceito, mecânicas, história, personagens, fases e design geral. |
| [Plano de Teste](<Documentations/Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf>) | Procedimentos, estratégias e resultados esperados dos testes. |
| [Métricas QGM](<Documentations/Métricas de The Last Hope a partir da técnica QGM.pdf>) | Métricas de teste definidas com a técnica QGM, usadas para avaliar desempenho, estabilidade e experiência do usuário. |

## Equipe e créditos

| Integrante | Contribuição |
| --- | --- |
| **Bernardo Gara Perona** ([@beperona123](https://github.com/beperona123)) | Scripts (C#), diálogos, level design e implementação na Unity. Autor de todos os documentos em `Documentations/`. |
| **Alex Ferreira Macedo** | Arte 2D e parte do roteiro. |
| **Lucas de Oliveira Fernandes** | Arte 2D e parte do roteiro. |
| **Ehlmer Gustavo Correa Moraes da Silva** | Design de som e música. |

<!-- TODO(Bernardo): adicionar a seção "Licença" quando o arquivo LICENSE for definido (subissue #2). -->
