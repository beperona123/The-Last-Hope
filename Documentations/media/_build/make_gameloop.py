#!/usr/bin/env python3
"""Gera os SVGs animados do game loop do The Last Hope (PT/EN) sobre um fundo de espaço.

Visual em pixel art: texto desenhado com uma fonte bitmap 5x7 (retângulos), chão e escadas
em blocos e o próprio Cassius (sprite de Assets/Sprites/Cassius/Walk.png) andando pelo ciclo.
Cada SVG é autocontido (CSS + SMIL, sem scripts, sem fontes externas), então o GitHub o anima
dentro de <img>.

Uso (de qualquer pasta):
    python Documentations/media/_build/make_gameloop.py
Requer Pillow. Saída: Documentations/media/gameloop-{pt,en}.svg
"""
import random
import re
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
MEDIA = HERE.parent
ROOT = HERE.parents[2]
SPRITE = ROOT / "Assets" / "Sprites" / "Cassius" / "Walk.png"
WEAPON = ROOT / "Assets" / "Sprites" / "Cassius" / "Weapon.png"
WEAPON_PIVOT_ROW = 5             # pivô do sprite: x=0 (borda esquerda) e y=0.7 da altura (16 px) = linha ~5 do topo

# ---------------------------------------------------------------- geometria
W, H = 1100, 760
YT, YB = 270, 560                 # chão de cima e de baixo (onde o Cassius pisa)
NODE_X = [250, 540, 830]          # etapas 1-3 em cima; 4-6 embaixo, em ordem inversa
LADDER_R, LADDER_L = 950, 140     # escadas das pontas
FLOOR_X0, FLOOR_X1 = 60, 1040
FLOOR_H = 36
SPRITE_SCALE = 2
DWELL = 1.6                       # s parado em cada etapa
SPEED = 260.0                     # px/s entre etapas

# ---------------------------------------------------------------- paleta
GROUND = ["#cf9e7e", "#b07858", "#4d344d"]      # topo, rachaduras, base (cores do cenário do jogo)
LADDER = "#4a8f96"
THEMES = {
    "dark": dict(
        bg="#081014", title="#d6ae90", sub="#b9a89b", frame="#d6ae90", badge="#0d1a20",
        active="#c0607a", num="#d6ae90", num_on="#ffffff", box_fill="#14090f",
        box_line="#c0607a", retry="#c0607a",
    ),
}

# ---------------------------------------------------------------- textos
TEXT = {
    "pt": dict(
        title="Game loop de The Last Hope",
        desc="Ciclo do jogo: explorar a área, ler o cenário, levitar objetos, resolver "
             "quebra-cabeças, evitar perigos e avançar para a próxima área. Se Cassius morre, "
             "aparece a tela de fim de jogo e ele volta ao último checkpoint salvo.",
        steps=[
            ("EXPLORAR A ÁREA", ["ANDE, PULE E SUBA", "ESCADAS PELO CENÁRIO"]),
            ("LER O CENÁRIO", ["FALAS E DESCRIÇÕES", "CONTAM O QUE ACONTECEU"]),
            ("LEVITAR OBJETOS", ["PEGUE PEDRAS E TRONCOS", "COM O MOUSE E GIRE-OS"]),
            ("QUEBRA-CABEÇAS", ["SENHAS, VÁLVULAS E", "PORTAS QUE PEDEM ITENS"]),
            ("EVITAR PERIGOS", ["LAVA, GÊISERES, ROCHAS", "E QUEDAS ALTAS"]),
            ("AVANÇAR", ["PEGUE ITENS E CÁPSULAS", "ENTRE NA PRÓXIMA ÁREA"]),
        ],
        box=("MORTE", ["FIM DE JOGO: VOLTE AO", "ÚLTIMO CHECKPOINT"]),
        retry=["RECOMEÇA", "A ÁREA"],
    ),
    "en": dict(
        title="The Last Hope game loop",
        desc="Game loop: explore the area, read the scenery, levitate objects, solve puzzles, "
             "avoid hazards and move on to the next area. If Cassius dies, the game over screen "
             "appears and he goes back to the last saved checkpoint.",
        steps=[
            ("EXPLORE", ["WALK, JUMP AND CLIMB", "LADDERS ACROSS THE MAP"]),
            ("READ THE WORLD", ["DIALOGUE AND ITEM", "NOTES TELL THE STORY"]),
            ("LEVITATION", ["GRAB ROCKS AND LOGS", "WITH THE MOUSE, ROTATE"]),
            ("SOLVE PUZZLES", ["PASSWORDS, VALVES AND", "DOORS THAT NEED ITEMS"]),
            ("AVOID HAZARDS", ["LAVA, GEYSERS, ROCKS", "AND HIGH FALLS"]),
            ("MOVE ON", ["GRAB ITEMS AND CAPSULES", "ENTER THE NEXT AREA"]),
        ],
        box=("DEATH", ["GAME OVER: GO BACK TO", "THE LAST CHECKPOINT"]),
        retry=["RESTART", "THE AREA"],
    ),
}

# ---------------------------------------------------------------- fonte bitmap 5x7
_G = {
    "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#",
    "B": "####.|#...#|#...#|####.|#...#|#...#|####.",
    "C": ".###.|#...#|#....|#....|#....|#...#|.###.",
    "D": "####.|#...#|#...#|#...#|#...#|#...#|####.",
    "E": "#####|#....|#....|####.|#....|#....|#####",
    "F": "#####|#....|#....|####.|#....|#....|#....",
    "G": ".###.|#...#|#....|#.###|#...#|#...#|.###.",
    "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#",
    "I": ".###.|..#..|..#..|..#..|..#..|..#..|.###.",
    "J": "..###|...#.|...#.|...#.|...#.|#..#.|.##..",
    "K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#",
    "L": "#....|#....|#....|#....|#....|#....|#####",
    "M": "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#",
    "N": "#...#|##..#|#.#.#|#..##|#...#|#...#|#...#",
    "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.",
    "P": "####.|#...#|#...#|####.|#....|#....|#....",
    "Q": ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#",
    "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
    "S": ".####|#....|#....|.###.|....#|....#|####.",
    "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..",
    "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.",
    "V": "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
    "W": "#...#|#...#|#...#|#.#.#|#.#.#|##.##|#...#",
    "X": "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
    "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..",
    "Z": "#####|....#|...#.|..#..|.#...|#....|#####",
    "0": ".###.|#...#|#..##|#.#.#|##..#|#...#|.###.",
    "1": "..#..|.##..|..#..|..#..|..#..|..#..|.###.",
    "2": ".###.|#...#|....#|...#.|..#..|.#...|#####",
    "3": "####.|....#|....#|.###.|....#|....#|####.",
    "4": "...#.|..##.|.#.#.|#..#.|#####|...#.|...#.",
    "5": "#####|#....|####.|....#|....#|#...#|.###.",
    "6": "..##.|.#...|#....|####.|#...#|#...#|.###.",
    "7": "#####|....#|...#.|..#..|.#...|.#...|.#...",
    "8": ".###.|#...#|#...#|.###.|#...#|#...#|.###.",
    "9": ".###.|#...#|#...#|.####|....#|...#.|.##..",
    ".": ".....|.....|.....|.....|.....|.##..|.##..",
    ",": ".....|.....|.....|.....|.##..|..#..|.#...",
    ":": ".....|.##..|.##..|.....|.##..|.##..|.....",
    "-": ".....|.....|.....|#####|.....|.....|.....",
    "!": "..#..|..#..|..#..|..#..|..#..|.....|..#..",
    "?": ".###.|#...#|....#|...#.|..#..|.....|..#..",
    "/": "....#|....#|...#.|..#..|.#...|#....|#....",
    " ": ".....|.....|.....|.....|.....|.....|.....",
}
GLYPHS = {k: v.split("|") for k, v in _G.items()}
# acentos: duas linhas acima da letra (ou duas abaixo, para a cedilha)
ACCENTS = {
    "Á": ("A", ["...#.", "..#.."]), "À": ("A", [".#...", "..#.."]),
    "Â": ("A", ["..#..", ".#.#."]), "Ã": ("A", [".##.#", "#..#."]),
    "É": ("E", ["...#.", "..#.."]), "Ê": ("E", ["..#..", ".#.#."]),
    "Í": ("I", ["...#.", "..#.."]), "Ó": ("O", ["...#.", "..#.."]),
    "Ô": ("O", ["..#..", ".#.#."]), "Õ": ("O", [".##.#", "#..#."]),
    "Ú": ("U", ["...#.", "..#.."]),
}
CEDILLA = ["..#..", ".##.."]


def _rows(ch):
    """Linhas (y relativo, string de 5 colunas) de um caractere, com acento."""
    if ch == "Ç":
        return [(i, r) for i, r in enumerate(GLYPHS["C"])] + [(7 + i, r) for i, r in enumerate(CEDILLA)]
    if ch in ACCENTS:
        base, mark = ACCENTS[ch]
        return [(i - 2, r) for i, r in enumerate(mark)] + [(i, r) for i, r in enumerate(GLYPHS[base])]
    return [(i, r) for i, r in enumerate(GLYPHS[ch])]


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def text_path(s, x, y, scale, anchor="middle"):
    """Caminho (d) com um retângulo por trecho horizontal de pixels. (x, y) = topo das maiúsculas."""
    s = s.upper()
    if anchor == "middle":
        x -= text_width(s, scale) // 2
    elif anchor == "end":
        x -= text_width(s, scale)
    out = []
    for ci, ch in enumerate(s):
        gx = x + ci * 6 * scale
        for ry, row in _rows(ch):
            c = 0
            while c < 5:
                if row[c] == "#":
                    e = c
                    while e < 5 and row[e] == "#":
                        e += 1
                    out.append(f"M{gx + c * scale} {y + ry * scale}h{(e - c) * scale}v{scale}h-{(e - c) * scale}z")
                    c = e
                else:
                    c += 1
    return "".join(out)


def text(s, x, y, scale, fill, anchor="middle"):
    return f'<path fill="{fill}" d="{text_path(s, x, y, scale, anchor)}"/>'


# ---------------------------------------------------------------- formas em pixel
def notched(x, y, w, h, c=4):
    """Retângulo com cantos cortados em degrau (moldura de pixel art)."""
    return (f"M{x + c} {y}h{w - 2 * c}v{c}h{c}v{h - 2 * c}h-{c}v{c}h-{w - 2 * c}v-{c}h-{c}v-{h - 2 * c}h{c}z")


def arrow_up(x, y_tip, color):
    """Ponta de seta em blocos apontando para cima."""
    return (f'<path fill="{color}" d="M{x - 2} {y_tip}h4v4h-4z M{x - 6} {y_tip + 4}h12v4h-12z '
            f'M{x - 10} {y_tip + 8}h20v4h-20z"/>')


def floor(y, theme_stars=False):
    """Chão em blocos de 12 px (topo claro, rachaduras e base escura)."""
    rnd = random.Random(y)
    parts = []
    w = FLOOR_X1 - FLOOR_X0
    parts.append(f'<path fill="{GROUND[0]}" d="M{FLOOR_X0} {y}h{w}v12h-{w}z"/>')
    parts.append(f'<path fill="{GROUND[2]}" d="M{FLOOR_X0} {y + 12}h{w}v{FLOOR_H - 12}h-{w}z"/>')
    cracks, tile = [], 12
    for i in range((FLOOR_X1 - FLOOR_X0) // tile):
        if rnd.random() < 0.55:
            cx = FLOOR_X0 + i * tile
            cw = min(rnd.choice([12, 24]), FLOOR_X1 - cx)
            cracks.append(f"M{cx} {y + 12}h{cw}v12h-{cw}z")
    parts.append(f'<path fill="{GROUND[1]}" d="{"".join(cracks)}"/>')
    return "".join(parts)


def ladder(x, y0, y1):
    d = [f"M{x - 16} {y0}h4v{y1 - y0}h-4z", f"M{x + 12} {y0}h4v{y1 - y0}h-4z"]
    for ry in range(y0 + 10, y1, 22):
        d.append(f"M{x - 12} {ry}h24v4h-24z")
    return f'<path fill="{LADDER}" d="{"".join(d)}"/>'



# ---------------------------------------------------------------- fundo de espaço
def _disc(cx, cy, r, cell, colors_fn):
    """Disco em blocos de `cell` px; colors_fn(dx, dy, nx, ny) devolve a cor (ou None) de cada bloco."""
    by_color = {}
    n = int(r // cell) + 1
    for gy in range(-n, n + 1):
        for gx in range(-n, n + 1):
            x, y = gx * cell, gy * cell
            if (x + cell / 2) ** 2 + (y + cell / 2) ** 2 > r * r:
                continue
            col = colors_fn(gx, gy, x / r, y / r)
            if col:
                by_color.setdefault(col, []).append(f"M{cx + x} {cy + y}h{cell}v{cell}h-{cell}z")
    return "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by_color.items())


def space(keep_out):
    """Fundo da arte de abertura: nebulosa pontilhada, lua escura, planeta rosa e estrelas piscando."""
    rnd = random.Random(11)
    out = [
        # nebulosa: faixa diagonal em xadrez (pontilhado) com um núcleo mais sólido
        '<defs><pattern id="dither" width="8" height="8" patternUnits="userSpaceOnUse">'
        '<path fill="#2a2228" d="M0 0h4v4h-4zM4 4h4v4h-4z"/></pattern>'
        '<pattern id="dither2" width="8" height="8" patternUnits="userSpaceOnUse">'
        '<path fill="#3a2f36" d="M0 0h4v4h-4zM4 4h4v4h-4z"/></pattern></defs>',
        '<path fill="url(#dither)" opacity=".55" d="M330 0H760L560 760H100Z"/>',
        '<path fill="url(#dither2)" opacity=".55" d="M470 0H640L440 760H290Z"/>',
        '<path fill="#1a1419" opacity=".5" d="M520 0H590L400 760H340Z"/>',
    ]
    # lua escura à esquerda (cortada pela borda), com crateras
    def moon(gx, gy, nx, ny):
        if (gx * 7 + gy * 13) % 11 == 0 or (gx + gy * 5) % 17 == 0:
            return "#0b1519"
        return "#14232a" if nx + ny < 0.2 else "#101d23"
    out.append(_disc(18, 440, 96, 6, moon))
    # planeta rosa (cores da arte de abertura), mais apagado para não competir com o texto
    def planet(gx, gy, nx, ny):
        shade = nx * -0.6 + ny * -0.8              # luz vinda do alto à esquerda
        n = (gx * 31 + gy * 17 + (gx * gy) % 7) % 9
        if n == 0:
            return "#3a1a2a"
        if n in (1, 2):
            return "#a8506c" if shade > 0 else "#6a2f45"
        return "#c0607a" if shade > 0.35 else ("#8a3f58" if shade > -0.2 else "#5a2a3c")
    out.append(f'<g opacity=".55">{_disc(815, 450, 86, 6, planet)}</g>')
    # estrelas: três grupos que piscam em ritmos diferentes
    groups = {0: [], 1: [], 2: []}
    colors = ["#d6ae90", "#c0607a", "#8a6a9a", "#d6ae90"]
    tries = 0
    count = 0
    while count < 70 and tries < 4000:
        tries += 1
        sx, sy = rnd.randrange(8, W - 8, 4), rnd.randrange(8, H - 8, 4)
        if any(a <= sx <= a + w and b <= sy <= b + h for a, b, w, h in keep_out):
            continue
        big = rnd.random() < 0.2
        d = f"M{sx} {sy}h4v4h-4z"
        if big:                                    # estrela em cruz
            d = f"M{sx} {sy - 4}h4v4h4v4h-4v4h-4v-4h-4v-4h4z"
        groups[count % 3].append((colors[rnd.randrange(len(colors))], d))
        count += 1
    for gi, items in groups.items():
        by_color = {}
        for col, d in items:
            by_color.setdefault(col, []).append(d)
        paths = "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by_color.items())
        out.append(f'<g class="tw tw{gi}">{paths}</g>')
    return "".join(out)


# ---------------------------------------------------------------- sprite do Cassius
def load_frames():
    """Lê os 12 quadros de caminhada (cortes definidos no .meta) e devolve retângulos por cor."""
    sheet = Image.open(SPRITE).convert("RGBA")
    meta = SPRITE.with_name(SPRITE.name + ".meta").read_text(encoding="utf-8")
    found = re.findall(
        r"name: Walk_(\d+)\s+rect:\s+serializedVersion: 2\s+x: (\d+)\s+y: (\d+)\s+width: (\d+)\s+height: (\d+)", meta)
    frames = []
    for idx, x, y, w, h in sorted(found, key=lambda t: int(t[0])):
        x, y, w, h = int(x), int(y), int(w), int(h)
        top = sheet.height - y - h
        img = sheet.crop((x, top, x + w, top + h))
        frames.append((w, h, img))
    return frames


def frame_group(fid, w, h, img, ox=None, oy=None):
    """<g> com o sprite; por padrão a origem fica nos pés, no centro horizontal (ox, oy = pixel da origem)."""
    ox = w // 2 if ox is None else ox
    oy = h if oy is None else oy
    by_color = {}
    for yy in range(h):
        xx = 0
        while xx < w:
            r, g, b, a = img.getpixel((xx, yy))
            if a < 128:
                xx += 1
                continue
            col = f"#{r:02x}{g:02x}{b:02x}"
            e = xx
            while e < w and img.getpixel((e, yy))[3] >= 128 and img.getpixel((e, yy))[:3] == (r, g, b):
                e += 1
            by_color.setdefault(col, []).append(f"M{xx - ox} {yy - oy}h{e - xx}v1h-{e - xx}z")
            xx = e
    paths = "".join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by_color.items())
    return f'<g id="{fid}">{paths}</g>'


def load_weapon():
    """Braço com a arma gravitacional (Weapon.png). No jogo é um sprite separado, filho do Cassius,
    com o pivô no ombro, que gira para o mouse. Aqui o pivô fica na origem do grupo."""
    img = Image.open(WEAPON).convert("RGBA")
    return frame_group("wp", img.width, img.height, img, ox=0, oy=WEAPON_PIVOT_ROW)


# Ângulos da mira (graus; negativo = para cima) enquanto Cassius está parado em cada etapa.
# Ao andar entre etapas a arma volta para a frente (0).
AIM = {1: [-8], 2: [0, -6], 3: [-40, -24, -40], 4: [-18, 8], 5: [14], 6: [-6]}
AIM_EASE = 0.4                    # s para a arma ir e voltar


def aim_keys(dwell, T):
    keys = [(0.0, 0.0)]
    for i in sorted(dwell):
        a, b = dwell[i]
        angles = AIM[i]
        span = max(b - a - AIM_EASE - 0.1, 0.1)
        for j, ang in enumerate(angles):
            keys.append((a + AIM_EASE + span * j / max(len(angles) - 1, 1), ang))
        if b + AIM_EASE < T:
            keys.append((b + AIM_EASE, 0.0))
    keys.append((T, 0.0))
    out = []
    for t, ang in keys:
        if out and t <= out[-1][0]:
            t = out[-1][0] + 0.01
        out.append((t, ang))
    out[-1] = (T, 0.0)
    return out


# ---------------------------------------------------------------- linha do tempo
def timeline():
    pts = [(NODE_X[0], YT, 1), (NODE_X[1], YT, 2), (NODE_X[2], YT, 3), (LADDER_R, YT, 0),
           (LADDER_R, YB, 0), (NODE_X[2], YB, 4), (NODE_X[1], YB, 5), (NODE_X[0], YB, 6),
           (LADDER_L, YB, 0), (LADDER_L, YT, 0)]
    n = len(pts)
    legs = []
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        legs.append(abs(a[0] - b[0]) + abs(a[1] - b[1]))
    total = sum(legs)
    t, dist = 0.0, 0.0
    kp, kt, dwell, arrive = [0.0], [0.0], {}, {}
    dwell[1] = (0.0, DWELL)
    t = DWELL
    kp.append(0.0)
    kt.append(t)
    for i in range(n):
        dist += legs[i]
        t += legs[i] / SPEED
        nxt = (i + 1) % n
        arrive[nxt] = t
        kp.append(dist / total)
        kt.append(t)
        if nxt != 0 and pts[nxt][2]:
            dwell[pts[nxt][2]] = (t, t + DWELL)
            t += DWELL
            kp.append(dist / total)
            kt.append(t)
    path = "M" + " L".join(f"{p[0]} {p[1]}" for p in pts) + f" L{pts[0][0]} {pts[0][1]}"
    return pts, path, kp, kt, dwell, arrive, t


def discrete(attr, changes, T, extra=""):
    """<animate> discreto: changes = [(t, valor)] começando em t=0."""
    kts = ";".join(f"{c[0] / T:.5f}" for c in changes)
    vals = ";".join(str(c[1]) for c in changes)
    return (f'<animate attributeName="{attr}" calcMode="discrete" dur="{T:.2f}s" repeatCount="indefinite" '
            f'keyTimes="{kts}" values="{vals}"{extra}/>')


# ---------------------------------------------------------------- montagem
def build(lang, theme, frames, weapon):
    c, tx = THEMES[theme], TEXT[lang]
    pts, path, kp, kt, dwell, arrive, T = timeline()
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="ttl desc" shape-rendering="crispEdges">',
        f'<title id="ttl">{tx["title"]}</title><desc id="desc">{tx["desc"]}</desc>',
        "<style>.march{animation:march 1.2s linear infinite}@keyframes march{to{stroke-dashoffset:-12}}"
        ".tw{animation:tw 3.2s steps(1) infinite}.tw1{animation-duration:4.4s;animation-delay:-1.1s}"
        ".tw2{animation-duration:5.6s;animation-delay:-2.7s}@keyframes tw{0%{opacity:1}50%{opacity:.25}75%{opacity:.7}}"
        "@media (prefers-reduced-motion:reduce){.march,.tw{animation:none}}</style>",
        "<defs>" + "".join(frame_group(f"w{i}", *fr) for i, fr in enumerate(frames)) + weapon + "</defs>",
        f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>',
    ]

    # fundo de espaço (estrelas fora de textos, caixa, escadas e planeta)
    keep_out = [(100, 12, 900, 150), (100, 600, 900, 150), (385, 315, 330, 120), (250, 355, 140, 70),
                (120, 270, 60, 330), (920, 270, 60, 330), (715, 345, 200, 200)]
    out.append(space(keep_out))

    # escadas (atrás do chão) e chão
    out.append(ladder(LADDER_R, YT, YB))
    out.append(ladder(LADDER_L, YT, YB))
    out.append(floor(YT))
    out.append(floor(YB))

    # caixa de morte e setas
    bw, bh, bx, by = 300, 92, 550, 322
    out.append(f'<path fill="{c["box_line"]}" d="{notched(bx - bw // 2, by, bw, bh)}"/>')
    out.append(f'<path fill="{c["box_fill"]}" d="{notched(bx - bw // 2 + 4, by + 4, bw - 8, bh - 8)}"/>')
    box_title, box_lines = tx["box"]
    out.append(text(box_title, bx, by + 12, 3, c["retry"]))
    out.append(text(box_lines[0], bx, by + 40, 2, c["sub"]))
    out.append(text(box_lines[1], bx, by + 62, 2, c["sub"]))
    out.append(f'<path class="march" d="M{bx} {YB - 98} V{by + bh + 14}" fill="none" stroke="{c["retry"]}" '
               f'stroke-width="4" stroke-dasharray="4 8"/>')
    out.append(arrow_up(bx, by + bh + 2, c["retry"]))
    rx = NODE_X[0]
    out.append(f'<path class="march" d="M{bx - bw // 2} {by + bh // 2} H{rx} V{YT + FLOOR_H + 18}" fill="none" '
               f'stroke="{c["retry"]}" stroke-width="4" stroke-dasharray="4 8"/>')
    out.append(arrow_up(rx, YT + FLOOR_H + 4, c["retry"]))
    out.append(text(tx["retry"][0], rx + 14, by + bh // 2 + 8, 2, c["retry"], "start"))
    out.append(text(tx["retry"][1], rx + 14, by + bh // 2 + 30, 2, c["retry"], "start"))

    # etapas: selo numerado + textos
    for i, ((x, y, num), (title, lines)) in enumerate(zip([p for p in pts if p[2]], tx["steps"]), start=1):
        top = y == YT
        by0 = 20 if top else YB + FLOOR_H + 14
        ty = by0 + 60
        t0, t1 = dwell[i]
        changes = [(0.0, c["badge"])] if t0 > 0 else []
        changes += [(t0, c["active"]), (t1, c["badge"])]
        if t1 >= T:
            changes = changes[:-1]
        nchanges = [(a, (c["num_on"] if v == c["active"] else c["num"])) for a, v in changes]
        out.append(f'<path fill="{c["frame"]}" d="{notched(x - 22, by0, 44, 44)}"/>')
        out.append(f'<path fill="{c["badge"]}" d="{notched(x - 18, by0 + 4, 36, 36)}">'
                   f'{discrete("fill", changes, T)}</path>')
        out.append(f'<path fill="{c["num"]}" d="{text_path(str(i), x, by0 + 12, 3)}">'
                   f'{discrete("fill", nchanges, T)}</path>')
        out.append(text(title, x, ty, 3, c["title"]))
        out.append(text(lines[0], x, ty + 32, 2, c["sub"]))
        out.append(text(lines[1], x, ty + 54, 2, c["sub"]))

    # Cassius: anda pelo ciclo, parado nas etapas (pose 0) e com passos entre elas
    out.append(f'<g><animateMotion dur="{T:.2f}s" repeatCount="indefinite" path="{path}" calcMode="linear" '
               f'keyPoints="{";".join(f"{k:.5f}" for k in kp)}" keyTimes="{";".join(f"{k / T:.5f}" for k in kt)}"/>')
    # troca de lado: vira para a esquerda no chão de baixo
    flip = [(0.0, "1 1"), (arrive[4], "-1 1"), (arrive[8], "1 1")]
    out.append(f'<g transform="scale({SPRITE_SCALE})"><g>'
               f'<animateTransform attributeName="transform" type="scale" calcMode="discrete" dur="{T:.2f}s" '
               f'repeatCount="indefinite" keyTimes="{";".join(f"{a / T:.5f}" for a, _ in flip)}" '
               f'values="{";".join(v for _, v in flip)}"/>')
    # alternância parado/andando
    dw = sorted(dwell.values())
    moving, still = [], []
    for a, b in dw:
        still.append((a, "inline"))
        moving.append((a, "none"))
        if b < T:
            still.append((b, "none"))
            moving.append((b, "inline"))
    out.append(f'<g display="none">{discrete("display", moving, T)}<g>')
    n = len(frames)
    for i in range(n):
        kts = ";".join(f"{j / n:.5f}" for j in range(n))
        vals = ";".join("visible" if j == i else "hidden" for j in range(n))
        out.append(f'<use href="#w{i}" visibility="hidden"><animate attributeName="visibility" calcMode="discrete" '
                   f'dur="1s" repeatCount="indefinite" keyTimes="{kts}" values="{vals}"/></use>')
    out.append("</g></g>")
    out.append(f'<g display="inline">{discrete("display", still, T)}<use href="#w0"/></g>')
    # braço com a arma: preso ao centro do corpo, gira para onde "o mouse" aponta em cada etapa
    keys = aim_keys(dwell, T)
    body_h = frames[0][1]
    out.append(f'<g transform="translate(0 {-(body_h // 2)})"><g><animateTransform attributeName="transform" '
               f'type="rotate" calcMode="linear" dur="{T:.2f}s" repeatCount="indefinite" '
               f'keyTimes="{";".join(f"{t / T:.5f}" for t, _ in keys)}" '
               f'values="{";".join(f"{a:g} 0 0" for _, a in keys)}"/><use href="#wp"/></g></g>')
    out.append("</g></g></g>")
    out.append("</svg>")
    return "\n".join(out)


def main():
    frames = load_frames()
    weapon = load_weapon()
    for lang in TEXT:
        for theme in THEMES:
            p = MEDIA / f"gameloop-{lang}.svg"
            p.write_text(build(lang, theme, frames, weapon), encoding="utf-8")
            print(p.relative_to(ROOT), p.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
