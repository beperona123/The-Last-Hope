<div align="center">

![The Last Hope](Documentations/media/banner.png)

**A 2D pixel-art platformer: a scientist, an extinct planet and levitation puzzles.**

[Português](README.md) | **English**

![Unity](https://img.shields.io/badge/Unity-6000.7.0f1-d6ae90?style=flat-square&logo=unity&logoColor=d6ae90&labelColor=081014)
![C#](https://img.shields.io/badge/C%23-language-d6ae90?style=flat-square&logo=csharp&logoColor=d6ae90&labelColor=081014)
![Platform](https://img.shields.io/badge/platform-Windows-d6ae90?style=flat-square&labelColor=081014)
![Genre](https://img.shields.io/badge/genre-2D%20platformer-c0607a?style=flat-square&labelColor=081014)
![Players](https://img.shields.io/badge/players-1-c0607a?style=flat-square&labelColor=081014)

[**Download the game**](https://github.com/beperona123/The-Last-Hope/releases) · [Architecture](#architecture) · [Levitation](#physics-based-levitation) · [Improvements](#project-improvements) · [Documentation](#documentation)

</div>

## Table of contents

- [About the game](#about-the-game)
- [Gallery](#gallery)
- [Main systems](#main-systems)
- [How to play](#how-to-play)
- [Architecture](#architecture)
- [Physics-based levitation](#physics-based-levitation)
- [Project improvements](#project-improvements)
- [Open the project in Unity](#open-the-project-in-unity)
- [Documentation](#documentation)
- [License](#license)
- [Team and credits](#team-and-credits)

## About the game

**The Last Hope** is a single-player 2D platformer made with Unity and C#, available in **Portuguese and English**. You play Cassius, a scientist from another planet who explores Domum, a post-apocalyptic world whose inhabitants were wiped out, to find out what happened. Along the way he faces puzzles, traps and natural disasters.

The game links the reckless exploitation of natural resources to the environmental disasters that destroyed the planet, and highlights the importance of conservation and sustainable use of nature.

It was the final project (TCC) of the Digital Games technology degree at Faculdade Impacta de Tecnologia (2019), developed by a team of four. After graduation, I upgraded the project from Unity 2018.4.5f1 to **Unity 6000.7.0f1** and reorganized the code. The original college build is still available in the [`v1.0.0-alpha` release](https://github.com/beperona123/The-Last-Hope/releases).

## Gallery

<div align="center">

<img src="Documentations/media/gameplay-levitacao.gif" width="100%" alt="Cassius walks, jumps and moves a log with levitation">

<img src="Documentations/media/01-menu-principal.png" width="49%" alt="Main menu"> <img src="Documentations/media/02-tutorial.png" width="49%" alt="Tutorial level">
<img src="Documentations/media/03-capitulo2-lava.png" width="49%" alt="Chapter 2, lava area"> <img src="Documentations/media/04-capitulo2-usina.png" width="49%" alt="Chapter 2, inside the power plant">

</div>

## Main systems

- **Character movement:** walking, jumping and climbing ladders, with smooth ramps and death from a long fall.
- **Levitation:** the player grabs objects in the scenery with the mouse, then moves and rotates them to solve puzzles.
- **Puzzles:** combine levitation, items and environmental mechanisms.
  - password terminals and yes or no questions
  - valves that open a path when turned in the right combination
  - a power plant terminal that unlocks jammed doors and metal boxes
- **Dialogue:** typed text with the speaker's portrait, a queue of lines and text in both languages.
- **Inventory and items:** item pickup with `E`, a description for each one and items that unlock doors and puzzles in the same area. The inventory is not saved: it starts empty in each area.
- **Checkpoints and saved progress:** the game records only the name of the last area reached, and the Continue and Load buttons go back to it.
- **Menus and language:** main menu, pause, language and volume options, credits and a how-to-play screen.
- **Audio:** music that carries on between areas and adjustable volume.
- **World hazards:** timed geysers, falling lava drops, rising lava and magma rocks thrown when the player passes a certain point.

## How to play

The original college build (Unity 2018.4.5f1, Windows) is available under [**Releases**](https://github.com/beperona123/The-Last-Hope/releases); follow `HowToInstall.txt` to install it. Post-graduation fixes and upgrades live in this repository's source (Unity `6000.7.0f1`) and can be run directly in the editor via [Open the project in Unity](#open-the-project-in-unity).

| Action | Input |
| --- | --- |
| Move | `A` / `D` or arrow keys `←` / `→` |
| Grab or let go of a ladder | `E`, next to the ladder |
| Climb up or down a ladder | `W` / `S` or arrow keys `↑` / `↓` |
| Jump | `Space` |
| Interact, pick up or read | `E` |
| Advance dialogue | `Space` or `Enter` |
| Grab and move an object (levitation) | Left mouse button, then move the mouse |
| Rotate the levitating object | Mouse wheel |
| Drop the object | Left mouse button again |
| Inventory | `I` |
| Pause | `Esc` |

Cassius's gravitational weapon turns toward the cursor, so aim with the mouse while you walk.

## Architecture

Unity splits the game into scenes: each area is a scene with its own objects and C# scripts, organized in folders by theme (character, puzzles, dialogue, items, world, interface, audio and saved progress). Components communicate through Inspector references, scene lookups and local persistence for progress and settings.

### Game loop

In each area, Cassius **explores** the scenery, **reads** the lines and descriptions that tell what happened, **levitates** objects, **solves puzzles** and **avoids hazards**, until he gets what he is after and enters the next area, which records the progress.

<div align="center">

<img src="Documentations/media/gameloop-en.svg" alt="Game loop: explore the area, read the scenery, levitate objects, solve puzzles, avoid hazards and move on to the next area. If Cassius dies, he goes back to the last checkpoint." width="100%">

</div>

If Cassius dies (a long fall, lava or another deadly obstacle), a game over screen appears with the option to go back to the last saved checkpoint or to the main menu. The game only stores the name of the area, so the area is loaded again from the start, with the items back in the scenery and the inventory empty.

### How the systems talk to each other

```mermaid
flowchart LR
    Jogador["Keyboard and mouse"]
    Cenario["Scenery"]
    Menus["Menus"]
    subgraph NUCLEO["Cassius and the world"]
        Movimento["Movement"]
        Levitacao["Levitation"]
        Puzzles["Puzzles"]
        Inventario["Inventory"]
        Dialogos["Dialogue"]
    end
    Save["Saved progress"]
    Jogador -->|"walk and jump"| Movimento
    Jogador -->|"grab and rotate"| Levitacao
    Levitacao -->|"moves objects"| Puzzles
    Puzzles -->|"require items"| Inventario
    Cenario -->|"hazards"| Movimento
    Cenario -->|"triggers"| Dialogos
    Cenario -->|"items"| Inventario
    Cenario -->|"checkpoint"| Save
    Menus -->|"Continue"| Save
```

## Physics-based levitation

Levitation uses Unity physics instead of moving the object straight to the cursor:

- **Velocity proportional to distance:** every frame the object gets a velocity equal to its distance to the cursor times 2. Far from the cursor it speeds up, close to it it slows down, so the movement is smooth, with no teleporting.
- **Collision kept:** because the physics engine is what moves the object, it keeps colliding with the scenery and with other objects.
- **Controlled rotation:** while levitating, the object does not spin on its own; it only rotates in 5° steps with the mouse wheel. On release, its velocity is zeroed and it goes back to normal physics.
- **Smooth aim:** Cassius's gravitational weapon turns toward the cursor through interpolation instead of jumping from one position to another.
- **Rules that protect the puzzles:** you can only levitate while Cassius is on solid ground and not in a dialogue. An object Cassius is standing on cannot be levitated (each object casts short rays above and to the sides to check what is resting on it). And a heavy, fast object that hits Cassius kills him; the speed limit depends on the object's mass.
- **Visual feedback:** the levitating object turns bluish and the cursor disappears until you drop it.

## Project improvements

Changes made after the college project, recorded in pull requests in the repository:

- **Engine upgrade, with history:** the project went from Unity 2018.4.5f1 to 6000.7.0f1, and the original college state is still in the tag [`v1.0-tcc-2018.4.5f1`](https://github.com/beperona123/The-Last-Hope/tree/v1.0-tcc-2018.4.5f1).
- **Code organized by theme:** the scripts went from a single folder to folders and namespaces by domain, moved together with their `.meta` files, so no scene or prefab lost a reference.
- **Progress saved as JSON:** the old save was binary (`BinaryFormatter`); it is now a readable text file, and an old incompatible save is treated as "no save" instead of crashing the game.
- **Stability fixes:** the death and video routines do not fire twice, the inventory buttons are wired only once, scenes and build settings point to the right screens and unused scripts were removed.
- **Cleaner repository:** license added, editor folder out of version control, old sprites and debug logs removed.

## Open the project in Unity

1. Install [Git LFS](https://git-lfs.com/) and run `git lfs install` once; audio, images and videos are stored with it.
2. Clone the repository: `git clone https://github.com/beperona123/The-Last-Hope.git`
3. Install **Unity `6000.7.0f1`** through Unity Hub and add the project folder.
4. Open the scene `Assets/Scenes/MainMenu.unity` (or `FaseTutorial.unity` to go straight to the tutorial) and press **Play**.

## Documentation

Up-to-date technical documentation of the codebase is in `docs/` (in Portuguese), and the original college project documents are in `Documentations/` (also in Portuguese; they reflect the original plan).

| Document | Description |
| --- | --- |
| [Architecture](docs/arquitetura.md) | Module overview, scene progression, game loop and Unity scene couplings (in Portuguese). |
| [Core systems](docs/sistemas.md) | Movement, physics levitation, JSON save, dialogue, inventory, audio and pause (in Portuguese). |
| [Entities and hazards](docs/entidades.md) | Puzzles, terminals, valves, level hazards and progression triggers (in Portuguese). |
| [GDD.pdf](Documentations/GDD.pdf) | College game design document: concept, mechanics, story, characters, levels and references. |
| [Test plan](<Documentations/Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf>) | How the game was tested during the college project and expected results. |
| [QGM metrics](<Documentations/Métricas de The Last Hope a partir da técnica QGM.pdf>) | Test metrics defined with the QGM technique during the college project. |

## License

This repository is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0). The full text is in [LICENSE.txt](LICENSE.txt).

## Team and credits

| Member | Contribution |
| --- | --- |
| **Bernardo Gará Perona** ([@beperona123](https://github.com/beperona123)) | Scripts (C#), dialogue, level design and Unity implementation. Author of all documents in `Documentations/`. |
| **Alex Ferreira Macedo** | 2D art and part of the script. |
| **Lucas de Oliveira Fernandes** | 2D art and part of the script. |
| **Ehlmer Gustavo Correa Moraes da Silva** | Sound design and music. |
