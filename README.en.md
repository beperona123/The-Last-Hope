<div align="center">

![The Last Hope](Documentations/media/banner.png)

**A 2D pixel-art platformer: a scientist, an extinct planet and telekinesis puzzles.**

[Português](README.md) | **English**

![Unity](https://img.shields.io/badge/Unity-6000.7.0f1-d6ae90?style=flat-square&logo=unity&logoColor=d6ae90&labelColor=081014)
![C#](https://img.shields.io/badge/C%23-language-d6ae90?style=flat-square&logo=csharp&logoColor=d6ae90&labelColor=081014)
![Genre](https://img.shields.io/badge/genre-2D%20platformer-c0607a?style=flat-square&labelColor=081014)
![Platform](https://img.shields.io/badge/platform-Windows-d6ae90?style=flat-square&labelColor=081014)
![Team](https://img.shields.io/badge/team-4%20people-c0607a?style=flat-square&labelColor=081014)

[**Download the game**](https://github.com/beperona123/The-Last-Hope/releases) · [Documentation](#documentation) · [Open in Unity](#open-the-project-in-unity)

</div>

## Table of contents

- [About the game](#about-the-game)
- [Demo](#demo)
- [Main systems](#main-systems)
- [How to play](#how-to-play)
- [Architecture and technical decisions](#architecture-and-technical-decisions)
- [Open the project in Unity](#open-the-project-in-unity)
- [Documentation](#documentation)
- [Team and credits](#team-and-credits)

## About the game

**The Last Hope** is a 2D platform game for PC made with Unity and C#. You play Cassius, a scientist from another planet who explores Domum, a post-apocalyptic world whose inhabitants were wiped out, to find out what happened. Along the way he faces puzzles, traps and natural disasters.

The game links the reckless exploitation of natural resources to the environmental disasters that destroyed the planet, and highlights the importance of conservation and sustainable use of nature. It is available in **Portuguese and English**.

It was the final project (TCC) of the Digital Games technology degree at Faculdade Impacta de Tecnologia (2019), developed by a team of four.

**Status:** finished project. After the TCC it was upgraded from Unity 2018.4.5f1 to **Unity 6000.7.0f1** and had its code reorganized (see [Architecture](#architecture-and-technical-decisions)). The original TCC build is in the [`v1.0.0-alpha` release](https://github.com/beperona123/The-Last-Hope/releases).

## Demo

![Gameplay: Cassius walks, jumps and levitates a log with the mouse](Documentations/media/gameplay-levitacao.gif)

*Cassius walking, jumping and moving a log with levitation (mouse to grab, mouse wheel to rotate).*

| Main menu | Tutorial |
| :---: | :---: |
| ![Main menu](Documentations/media/01-menu-principal.png) | ![Tutorial level](Documentations/media/02-tutorial.png) |
| **Chapter 2: Lava** | **Chapter 2: Power Plant** |
| ![Lava chapter](Documentations/media/03-capitulo2-lava.png) | ![Power plant chapter](Documentations/media/04-capitulo2-usina.png) |

## Main systems

- **Character movement:** walk, jump and ladder climbing with ground and wall detection via `Physics2D.BoxCast`, slope-aware speed (`maxSlopeAngle`) and fall-death handling (`CharacterControl`).
- **Telekinetic levitation:** the player grabs objects with the mouse and moves and rotates them (mouse wheel) to solve puzzles; the object follows the cursor through `Rigidbody2D` velocity (`MouseDrag`).
- **Puzzles:** password terminals, yes/no prompts, valves, plant doors, jammed doors, towers and movable metal boxes (`Puzzles`).
- **Dialogue:** typed text with speaker portrait, a queue of sentences and PT/EN text (`DialogueManager`, `Dialogue`).
- **Inventory and items:** pickups, item descriptions and item checks that gate puzzles (`Inventory`, `Pickup`).
- **Checkpoints and save/load:** the last checkpoint is written to disk and restored by the Continue/Load buttons (`SaveSystem`, `PlayerData`, `CheckpointLoader`).
- **UI and localization:** main menu, pause, options (language and volume), credits and "how to play" screens, with text swapped by language (`Language`, `TextLanguageChanger`).
- **Audio:** per-chapter themes and a volume controller (`Level1Theme`, `MainTheme`, `VolumeController`).
- **World hazards:** timed geysers, falling lava drops, rising lava and magma rocks thrown when the player crosses a trigger (`GeyserWater`, `LavaDrop`, `LavaClimb`, `MagmaRockTrigger`).

## How to play

Download the latest build from the [**Releases**](https://github.com/beperona123/The-Last-Hope/releases) page and follow `HowToInstall.txt`. Requires Windows.

### Controls

| Action | Input |
| --- | --- |
| Move | `A` / `D` or `←` / `→` arrows |
| Climb ladder | `W` / `S` or `↑` / `↓` arrows |
| Jump | `Space` |
| Interact / pick up / read | `E` |
| Advance dialogue | `Space` or `Enter` |
| Grab and move an object (levitation) | Left mouse button, then move the mouse |
| Rotate the levitated object | Mouse wheel |
| Release the object | Left mouse button again |
| Inventory | `I` |
| Pause | `Esc` |

Cassius always faces the mouse cursor, so aim with the mouse while you walk.

## Architecture and technical decisions

All gameplay code lives in `Assets/Scripts/`, split by domain into folders and C# namespaces (`TheLastHope.<Domain>`):

| Folder / namespace | Responsibility | Examples |
| --- | --- | --- |
| `Player` | Character control, camera, ladders, kill zones | `CharacterControl`, `CameraFollow`, `LadderZone`, `Kill` |
| `Puzzles` | Interactive puzzles and movable objects | `MouseDrag`, `PasswordManager`, `ValveController`, `YesOrNoManager` |
| `Dialogues` | Dialogue data, triggers and presentation | `DialogueManager`, `DialogueTrigger`, `Dialogue` |
| `Items` | Inventory and item descriptions | `Inventory`, `ItemDescription` |
| `World` | Environment, hazards, scene changes, chapters | `GeyserWater`, `LavaClimb`, `Pickup`, `SceneChange`, `TheEnd` |
| `UI` | Menus, pause, language, options | `MainMenuButtonController`, `Pause`, `Language`, `Configurar` |
| `Audio` | Music and volume | `MainTheme`, `Level1Theme`, `VolumeController` |
| `Save` | Persistence | `SaveSystem`, `PlayerData` |

`Assets/` also holds the scenes (`Scenes/`: menus, tutorial, chapter 1 parts, chapter 2 with lava and power plant, credits), animations and animator controllers, prefabs, sprites, music and videos. Scripts find each other mostly through `FindObjectOfType`, and the scenes wire UI buttons to public methods through `UnityEvent`s.

**Post-TCC improvements:**

- **Unity 6000.7.0f1:** the project was delivered on Unity `2018.4.5f1` and later upgraded (obsolete packages removed, compilation errors fixed, all 18 scenes re-checked). The original TCC state is preserved in the tag [`v1.0-tcc-2018.4.5f1`](https://github.com/beperona123/The-Last-Hope/tree/v1.0-tcc-2018.4.5f1).
- **Code organization:** the scripts started flat in one folder; they now live in domain folders with `TheLastHope.*` namespaces. Files were moved together with their `.meta` files, so no GUID changed and no scene or prefab lost a script reference.
- **Large assets:** audio, images and videos are tracked with Git LFS (see `.gitattributes`).

## Open the project in Unity

1. Install [Git LFS](https://git-lfs.com/) and run `git lfs install` once.
2. Clone the repository: `git clone https://github.com/beperona123/The-Last-Hope.git`
3. Install **Unity `6000.7.0f1`** from Unity Hub and add the project folder.
4. Open the scene `Assets/Scenes/MainMenu.unity` (or `FaseTutorial.unity` to start straight at the tutorial) and press **Play**.

## Documentation

The documents are in `Documentations/`, written in Brazilian Portuguese. They also list the tools used in the project.

| Document | Description |
| --- | --- |
| [GDD.pdf](Documentations/GDD.pdf) | Game Design Document: concept, mechanics, story, characters, levels and overall design. |
| [Test Plan](<Documentations/Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf>) | Testing procedures, strategies and expected outcomes. |
| [QGM Metrics](<Documentations/Métricas de The Last Hope a partir da técnica QGM.pdf>) | Testing metrics defined with the QGM technique, used to assess performance, stability and user experience. |

## Team and credits

| Member | Contribution |
| --- | --- |
| **Bernardo Gara Perona** ([@beperona123](https://github.com/beperona123)) | Scripts (C#), dialogues, level design and Unity implementation. Author of all documents in `Documentations/`. |
| **Alex Ferreira Macedo** | 2D art and part of the script. |
| **Lucas de Oliveira Fernandes** | 2D art and part of the script. |
| **Ehlmer Gustavo Correa Moraes da Silva** | Sound design and music. |

<!-- TODO(Bernardo): add a "License" section once the LICENSE file is defined (subissue #2). -->
