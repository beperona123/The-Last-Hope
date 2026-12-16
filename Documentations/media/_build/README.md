# Como regenerar os diagramas animados

Os scripts desta pasta geram os SVGs animados em pixel art (PT e EN) usados no `README.md` e no `README.en.md`, salvos em `Documentations/media/`:

- `make_gameloop.py` → `gameloop-pt.svg` e `gameloop-en.svg` (requer Pillow)
- `make_systems.py` → `systems-pt.svg` e `systems-en.svg` (apenas biblioteca padrão do Python)

```
pip install pillow
python Documentations/media/_build/make_gameloop.py
python Documentations/media/_build/make_systems.py
```

- O texto é desenhado com uma fonte bitmap 5x7 definida nos scripts, em retângulos, para os SVGs não dependerem de fontes externas.
- O fundo de espaço (nebulosa pontilhada, lua, planeta rosa e estrelas que piscam) é desenhado pela função `space()`, na paleta da arte de abertura.
- No game loop, o Cassius vem de `Assets/Sprites/Cassius/Walk.png` (os 12 quadros de caminhada, cortados pelo `.meta`) e o braço com a arma vem de `Assets/Sprites/Cassius/Weapon.png` (`WeaponRotate.cs`), girando conforme os ângulos de `AIM`.
- Para mudar etapas, rótulos ou cores, edite `TEXT`, `THEMES`/`C` e as coordenadas no topo de cada script.
- Todos os SVGs usam só CSS e SMIL (sem scripts), então o GitHub os anima dentro de `<img>`.
