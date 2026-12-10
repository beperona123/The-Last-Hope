# The Last Hope

![Unity](https://img.shields.io/badge/Unity-6000.7.0f1-black?logo=unity)
![C#](https://img.shields.io/badge/C%23-239120?logo=csharp&logoColor=white)
![2D Platformer](https://img.shields.io/badge/genre-2D%20Platformer-8A2BE2)
![Platform](https://img.shields.io/badge/platform-Windows%20PC-0078D6)
![Team](https://img.shields.io/badge/team-4%20developers-orange)

**The Last Hope** is a 2D platform game for PC made with Unity and C#. It was my final project (TCC) in college, developed by a team of four developers. You play Cassius, a scientist who explores planet Domum looking for his ancestors, and runs into puzzles, traps and natural disasters while uncovering the planet's secret.

![Gameplay: Cassius walks, jumps and levitates a log with the mouse](Documentations/media/gameplay-levitacao.gif)

> Cassius walking, jumping and moving a log with the levitation mechanic (mouse to grab, mouse wheel to rotate).

| Main menu | Tutorial |
| :---: | :---: |
| ![Main menu](Documentations/media/01-menu-principal.png) | ![Tutorial level](Documentations/media/02-tutorial.png) |
| **Chapter 2 - Lava** | **Chapter 2 - Power Plant** |
| ![Lava chapter](Documentations/media/03-capitulo2-lava.png) | ![Power plant chapter](Documentations/media/04-capitulo2-usina.png) |

## Summary

The Last Hope explores the effects of human interaction on the environment. Set on the post-apocalyptic planet Domum, the game connects reckless resource exploitation to environmental disasters and highlights the importance of conservation and sustainable use of nature. The game is available in Portuguese and English.

## My role in the team

<!-- TODO(Bernardo): fill in this section. Do not publish it with invented content. Questions:
  1. Which systems/scripts did you personally write (e.g. CharacterControl, levitation/MouseDrag, SaveSystem, puzzles, UI)?
  2. What did the other 3 teammates do (programming, art, music, design)?
  3. Which parts of the documents in Documentations/ (GDD, Test Plan, QGM Metrics) did you author? The Test Plan carries your name.
  4. Which concrete difficulty did you solve and want to talk about in an interview (e.g. slope detection, checkpoint save, puzzle logic)?
  5. How long did the project take and which tools did the team use (Git, Trello, etc.)?
-->

_(Section to be completed by the author.)_

## Main systems

- **Character movement:** walk, jump and ladder climbing with ground and wall detection via `Physics2D.BoxCast`, slope-aware speed (`maxSlopeAngle`) and fall-death handling (`CharacterControl`).
- **Telekinetic levitation:** the player grabs objects with the mouse and moves/rotates them (mouse wheel) to solve puzzles; the object follows the cursor through `Rigidbody2D` velocity (`MouseDrag`).
- **Puzzles:** password terminals, yes/no prompts, valves, plant doors, jammed doors, towers and movable metal boxes (`Puzzles`).
- **Dialogue system:** typed dialogue with speaker portrait, queue of sentences and PT/EN text (`DialogueManager`, `Dialogue`).
- **Inventory and items:** pickups, item descriptions and item checks that gate puzzles (`Inventory`, `Pickup`).
- **Checkpoints and save/load:** the last checkpoint scene is persisted to disk and restored by the Continue/Load buttons (`SaveSystem`, `PlayerData`, `CheckpointLoader`).
- **UI and localization:** main menu, pause, options (language and volume), credits and "how to play" screens, with text swapped by language (`Language`, `TextLanguageChanger`).
- **Audio:** per-chapter themes and a volume controller (`Level1Theme`, `MainTheme`, `VolumeController`).
- **World hazards:** timed geysers, falling lava drops, rising lava and magma rocks thrown when the player crosses a trigger (`GeyserWater`, `LavaDrop`, `LavaClimb`, `MagmaRockTrigger`).

## Architecture

All gameplay code lives in `Assets/Scripts/`, split by domain into folders and C# namespaces (`TheLastHope.<Domain>`):

| Folder / namespace | Responsibility | Examples |
| --- | --- | --- |
| `Player` (`TheLastHope.Player`) | Character control, camera, ladders, kill zones | `CharacterControl`, `CameraFollow`, `LadderZone`, `Kill` |
| `Puzzles` (`TheLastHope.Puzzles`) | Interactive puzzles and movable objects | `MouseDrag`, `PasswordManager`, `ValveController`, `YesOrNoManager` |
| `Dialogues` (`TheLastHope.Dialogues`) | Dialogue data, triggers and presentation | `DialogueManager`, `DialogueTrigger`, `Dialogue` |
| `Items` (`TheLastHope.Items`) | Inventory and item descriptions | `Inventory`, `ItemDescription` |
| `World` (`TheLastHope.World`) | Environment, hazards, scene changes, chapters | `GeyserWater`, `LavaClimb`, `Pickup`, `SceneChange`, `TheEnd` |
| `UI` (`TheLastHope.UI`) | Menus, pause, language, options | `MainMenuButtonController`, `Pause`, `Language`, `Configurar` |
| `Audio` (`TheLastHope.Audio`) | Music and volume | `MainTheme`, `Level1Theme`, `VolumeController` |
| `Save` (`TheLastHope.Save`) | Persistence | `SaveSystem`, `PlayerData` |

`Assets/` also holds the scenes (`Scenes/`: menus, tutorial, chapter 1 parts, chapter 2 - lava and power plant, credits), animations and animator controllers, prefabs, sprites, music and videos. Scripts find each other mostly through `FindObjectOfType`, and the scenes wire UI buttons to public methods through `UnityEvent`s.

### Technical decisions and post-TCC improvements

- **Unity upgrade:** the project was delivered as a TCC on Unity `2018.4.5f1` and has since been upgraded to **Unity `6000.7.0f1`** (obsolete packages removed, compilation errors fixed, all 18 scenes re-checked). The original TCC state is preserved in the tag [`v1.0-tcc-2018.4.5f1`](https://github.com/beperona123/The-Last-Hope/tree/v1.0-tcc-2018.4.5f1).
- **Code organization:** the scripts started flat in one folder; they now live in domain folders with `TheLastHope.*` namespaces. Files were moved together with their `.meta` files, so no GUID changed and no scene or prefab lost a script reference.
- **Large assets:** audio, images and videos are tracked with Git LFS (see `.gitattributes`).

## Controls

| Action | Input |
| --- | --- |
| Move | `A` / `D` or `Left` / `Right` arrows |
| Climb ladder | `W` / `S` or `Up` / `Down` arrows |
| Jump | `Space` |
| Interact / pick up / read | `E` |
| Advance dialogue | `Space` or `Enter` |
| Grab and move an object (levitation) | Left mouse button, then move the mouse |
| Rotate the levitated object | Mouse wheel |
| Release the object | Left mouse button again |
| Inventory | `I` |
| Pause | `Esc` |

Cassius always faces the mouse cursor, so aim with the mouse while you walk.

## Play

Download the latest build from the [**Releases**](https://github.com/beperona123/The-Last-Hope/releases) page and follow `HowToInstall.txt`. The current release (`v1.0.0-alpha`) is the original TCC build (Windows).

## Open the project in Unity

1. Install [Git LFS](https://git-lfs.com/) and run `git lfs install` once.
2. Clone the repository (`git clone https://github.com/beperona123/The-Last-Hope.git`).
3. Install **Unity `6000.7.0f1`** from Unity Hub and add the project folder.
4. Open the scene `Assets/Scenes/MainMenu.unity` (or `FaseTutorial.unity` to start straight at the tutorial) and press **Play**.

## Documentation

The documents below are in `Documentations/` and are written in Brazilian Portuguese:

| Document | Description |
| --- | --- |
| [GDD.pdf](Documentations/GDD.pdf) | Game Design Document: concept, mechanics, story, characters, levels and overall design. |
| [Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf](<Documentations/Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf>) | Test Plan: testing procedures, strategies and expected outcomes. |
| [Métricas de The Last Hope a partir da técnica QGM.pdf](<Documentations/Métricas de The Last Hope a partir da técnica QGM.pdf>) | Testing metrics defined with the QGM technique, used to assess performance, stability and user experience. |

Screenshots and the GIF in this README are in `Documentations/media/`.
