# Como regenerar o game loop animado

`make_gameloop.py` gera os dois SVGs do game loop (`gameloop-pt.svg` e `gameloop-en.svg`) em `Documentations/media/`.

```
pip install pillow
python Documentations/media/_build/make_gameloop.py
```

- O texto é desenhado com uma fonte bitmap 5x7 definida no próprio script, em retângulos, para o SVG não depender de fontes externas.
- O fundo de espaço (nebulosa pontilhada, lua, planeta rosa e estrelas que piscam) é desenhado pela função `space()`, na paleta da arte de abertura.
- O Cassius vem de `Assets/Sprites/Cassius/Walk.png` (os 12 quadros de caminhada, cortados pelo `.meta`).
- O braço com a arma vem de `Assets/Sprites/Cassius/Weapon.png`. No jogo é um sprite separado, filho do Cassius, com o pivô no ombro, que gira para o mouse (`WeaponRotate.cs`). No loop ele gira conforme os ângulos de `AIM` no gerador.
- Para mudar etapas, textos ou cores, edite `TEXT`, `THEMES` (cores), `NODE_X`, `YT` e `YB` no topo do script. Cada linha de texto cabe em cerca de 23 caracteres.
- Os SVGs usam só CSS e SMIL (sem scripts), então o GitHub os anima dentro de `<img>`.
