#!/usr/bin/env python3
"""Gera os SVGs animados de arquitetura de sistemas de The Last Hope (PT/EN).

Mesma identidade visual pixel art do banner e de make_gameloop.py:
- Fundo de espaço (#081014), nebulosa pontilhada, planeta Domum e estrelas piscando
- Fonte bitmap 5x7 em retângulos (zero dependência de fontes externas)
- Molduras pixel art chanfradas (notched) e fluxos ortogonais sem cruzamentos
- Animação leve em CSS + SMIL (sem scripts, compatível com <img> no GitHub)

Uso (de qualquer pasta):
    python Documentations/media/_build/make_systems.py
Saída: Documentations/media/systems-{pt,en}.svg
"""
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
MEDIA = HERE.parent
ROOT = HERE.parents[2]

W, H = 1320, 580

# ---------------------------------------------------------------- paleta (idêntica ao banner / gameloop)
C = dict(
    bg="#081014",
    # Fontes / entradas (teal das escadas do gameloop)
    src_line="#4a8f96",
    src_fill="#0a171c",
    src_title="#8fd2d9",
    src_sub="#89b5bc",
    # Núcleo de gameplay (dourado/areia da arte de abertura)
    core_outer="#d6ae90",
    core_outer_fill="#0a1419",
    core_line="#d6ae90",
    core_fill="#0d1a20",
    core_title="#f0ccb0",
    core_sub="#c2b0a2",
    # Persistência (rosa/carmim da caixa de checkpoint/morte)
    save_line="#c0607a",
    save_fill="#14090f",
    save_title="#ee9bb2",
    save_sub="#ca9ca9",
    # Pulsos de sinal
    pulse_src="#8fd2d9",
    pulse_core="#f6dcc6",
    pulse_save="#f2a2b8",
)

# ---------------------------------------------------------------- textos (PT / EN)
TEXT = {
    "pt": dict(
        title="Como os sistemas conversam em The Last Hope",
        desc="Fluxo entre entradas (Jogador, Cenário e Menus), núcleo da cena "
             "(Levitação, Movimento, Diálogos, Quebra-cabeças e Inventário) "
             "e persistência local (Save JSON e Preferências).",
        core_header="CASSIUS E A CENA",
        nodes=dict(
            player=("JOGADOR", "TECLADO E MOUSE"),
            world=("CENÁRIO", "PERIGOS E GATILHOS"),
            menus=("MENUS", "PAUSA, SOM, IDIOMA"),
            levitation=("LEVITAÇÃO", "FÍSICA PELO MOUSE"),
            movement=("MOVIMENTO", "ANDAR, PULO, ESCADA"),
            dialogue=("DIÁLOGOS", "FILA EM PT / EN"),
            puzzles=("QUEBRA-CABEÇAS", "SENHAS E VÁLVULAS"),
            inventory=("INVENTÁRIO", "ITENS DA ÁREA"),
            save=("SAVE JSON", "ÚLTIMA CENA SALVA"),
            prefs=("PREFERÊNCIAS", "IDIOMA E VOLUMES"),
        ),
        labels=dict(
            grab="PEGAR",
            hazards="PERIGOS",
            pickup="COLETA",
            checkpoint="CHECKPOINT",
            items="USA ITENS",
            cont="CONTINUAR",
            settings="IDIOMA E SOM",
        ),
    ),
    "en": dict(
        title="How systems interact in The Last Hope",
        desc="Flow between inputs (Player, World and Menus), scene core "
             "(Levitation, Movement, Dialogue, Puzzles and Inventory) "
             "and local persistence (JSON Save and Preferences).",
        core_header="CASSIUS AND THE SCENE",
        nodes=dict(
            player=("PLAYER", "KEYBOARD, MOUSE"),
            world=("WORLD", "HAZARDS, TRIGGERS"),
            menus=("MENUS", "PAUSE, AUDIO, LANG"),
            levitation=("LEVITATION", "MOUSE PHYSICS"),
            movement=("MOVEMENT", "WALK, JUMP, CLIMB"),
            dialogue=("DIALOGUE", "BILINGUAL QUEUE"),
            puzzles=("PUZZLES", "PASSWORDS, VALVES"),
            inventory=("INVENTORY", "AREA ITEMS ONLY"),
            save=("JSON SAVE", "LAST SAVED SCENE"),
            prefs=("PREFERENCES", "LANG AND VOLUME"),
        ),
        labels=dict(
            grab="GRAB",
            hazards="HAZARDS",
            pickup="PICKUPS",
            checkpoint="CHECKPOINT",
            items="USES ITEMS",
            cont="CONTINUE",
            settings="LANG AND AUDIO",
        ),
    ),
}

# ---------------------------------------------------------------- fonte bitmap 5x7 (mesma do gameloop)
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
    if ch == "Ç":
        return [(i, r) for i, r in enumerate(GLYPHS["C"])] + [(7 + i, r) for i, r in enumerate(CEDILLA)]
    if ch in ACCENTS:
        base, mark = ACCENTS[ch]
        return [(i - 2, r) for i, r in enumerate(mark)] + [(i, r) for i, r in enumerate(GLYPHS[base])]
    return [(i, r) for i, r in enumerate(GLYPHS[ch])]


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def text_path(s, x, y, scale, anchor="middle"):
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


# ---------------------------------------------------------------- primitivas pixel art
def notched(x, y, w, h, c=4):
    return f"M{x + c} {y}h{w - 2 * c}v{c}h{c}v{h - 2 * c}h-{c}v{c}h-{w - 2 * c}v-{c}h-{c}v-{h - 2 * c}h{c}z"


def box(x, y, w, h, title, sub, line, fill, tcol, scol, border=4):
    cx = x + w // 2
    # Centraliza verticalmente título (21px) + espaço (11px) + subtítulo (14px) = 46px
    ty = y + (h - 46) // 2 + 2
    out = [
        f'<path fill="{line}" d="{notched(x, y, w, h, border)}"/>',
        f'<path fill="{fill}" d="{notched(x + border, y + border, w - 2 * border, h - 2 * border, border)}"/>',
        text(title, cx, ty, 3, tcol),
        text(sub, cx, ty + 32, 2, scol),
    ]
    return "".join(out)


def arrow_right(x_tip, y, color):
    return (f'<path fill="{color}" d="M{x_tip - 4} {y - 2}h4v4h-4z '
            f'M{x_tip - 8} {y - 6}h4v12h-4z M{x_tip - 12} {y - 10}h4v20h-4z"/>')


def arrow_up(x, y_tip, color):
    return (f'<path fill="{color}" d="M{x - 2} {y_tip}h4v4h-4z '
            f'M{x - 6} {y_tip + 4}h12v4h-12z M{x - 10} {y_tip + 8}h20v4h-20z"/>')


def wire(pts, color):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" opacity=".28"/>'
            f'<path class="march" d="{d}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="4 8"/>')


def pulse(pts, color, dur=3.2, begin=0.0):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    return (f'<rect class="pulse" x="-4" y="-4" width="8" height="8" fill="{color}">'
            f'<animateMotion dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite" '
            f'path="{d}" calcMode="linear"/></rect>')


# ---------------------------------------------------------------- fundo de espaço (planeta Domum + nebulosa)
def _disc(cx, cy, r, cell, colors_fn):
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
    rnd = random.Random(29)
    out = [
        '<defs><pattern id="dither" width="8" height="8" patternUnits="userSpaceOnUse">'
        '<path fill="#2a2228" d="M0 0h4v4h-4zM4 4h4v4h-4z"/></pattern>'
        '<pattern id="dither2" width="8" height="8" patternUnits="userSpaceOnUse">'
        '<path fill="#3a2f36" d="M0 0h4v4h-4zM4 4h4v4h-4z"/></pattern></defs>',
        '<path fill="url(#dither)" opacity=".42" d="M440 0H890L690 580H220Z"/>',
        '<path fill="url(#dither2)" opacity=".42" d="M570 0H760L560 580H390Z"/>',
        '<path fill="#1a1419" opacity=".38" d="M630 0H710L510 580H440Z"/>',
    ]

    # Planeta rosa Domum no céu superior direito (equilibra a coluna de persistência)
    def planet(gx, gy, nx, ny):
        shade = nx * -0.6 + ny * -0.8
        n = (gx * 31 + gy * 17 + (gx * gy) % 7) % 9
        if n == 0:
            return "#3a1a2a"
        if n in (1, 2):
            return "#a8506c" if shade > 0 else "#6a2f45"
        return "#c0607a" if shade > 0.35 else ("#8a3f58" if shade > -0.2 else "#5a2a3c")
    out.append(f'<g opacity=".48">{_disc(1174, 176, 82, 6, planet)}</g>')

    # Estrelas piscando fora das zonas de conteúdo
    groups = {0: [], 1: [], 2: []}
    colors = ["#d6ae90", "#c0607a", "#8a6a9a", "#4a8f96"]
    tries = 0
    count = 0
    while count < 58 and tries < 4000:
        tries += 1
        sx, sy = rnd.randrange(8, W - 8, 4), rnd.randrange(8, H - 8, 4)
        if any(a <= sx <= a + w and b <= sy <= b + h for a, b, w, h in keep_out):
            continue
        big = rnd.random() < 0.18
        d = f"M{sx} {sy}h4v4h-4z"
        if big:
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


# ---------------------------------------------------------------- montagem
def build(lang):
    tx = TEXT[lang]
    nd = tx["nodes"]
    lb = tx["labels"]

    # Col 1: Fontes (x=28..272, w=244)
    sx, sw = 28, 244
    b_player = (sx, 86, sw, 78)       # y=86..164
    b_world = (sx, 224, sw, 78)       # y=224..302
    b_menus = (sx, 464, sw, 82)       # y=464..546

    # Col 2: Núcleo da Cena (x=384..996, w=612, y=42..392)
    core_rect = (384, 42, 612, 350)
    b_levit = (406, 86, 248, 78)      # x=406..654, y=86..164
    b_move = (406, 192, 248, 78)      # x=406..654, y=192..270
    b_dial = (406, 298, 248, 78)      # x=406..654, y=298..376
    b_puzz = (696, 120, 278, 78)      # x=696..974, y=120..198
    b_inv = (696, 276, 278, 78)       # x=696..974, y=276..354

    # Col 3: Persistência (x=1046..1292, w=246)
    px, pw = 1046, 246
    b_save = (px, 342, pw, 84)        # y=342..426
    b_prefs = (px, 464, pw, 82)       # y=464..546

    # Fios ortogonais (terminando 12px antes da seta, zero cruzamentos)
    w_player_lev = [(272, 114), (394, 114)]
    w_player_mov = [(272, 140), (316, 140), (316, 214), (394, 214)]
    w_world_mov = [(272, 248), (394, 248)]
    w_world_dial = [(272, 282), (332, 282), (332, 337), (394, 337)]
    w_world_inv = [(150, 302), (150, 424), (835, 424), (835, 366)]
    w_world_save = [(835, 424), (1012, 424), (1012, 372), (1034, 372)]
    w_lev_puzz = [(654, 125), (674, 125), (674, 159), (684, 159)]
    w_inv_puzz = [(835, 276), (835, 210)]
    w_menus_save = [(272, 484), (1026, 484), (1026, 412), (1034, 412)]
    w_menus_prefs = [(272, 526), (1034, 526)]

    # Zonas livres de estrelas (caixas, fios com rótulos e planeta)
    keep_out = [
        (16, 70, 370, 290),
        (16, 452, 270, 108),
        (372, 24, 636, 380),
        (136, 400, 916, 160),
        (1030, 330, 276, 232),
        (1078, 80, 192, 192),
    ]

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="ttl desc" shape-rendering="crispEdges">',
        f'<title id="ttl">{tx["title"]}</title><desc id="desc">{tx["desc"]}</desc>',
        "<style>"
        ".march{animation:march 1.4s linear infinite}"
        "@keyframes march{to{stroke-dashoffset:-12}}"
        ".tw{animation:tw 3.2s steps(1) infinite}"
        ".tw1{animation-duration:4.4s;animation-delay:-1.1s}"
        ".tw2{animation-duration:5.6s;animation-delay:-2.7s}"
        "@keyframes tw{0%{opacity:1}50%{opacity:.25}75%{opacity:.7}}"
        "@media (prefers-reduced-motion:reduce){.march,.tw,.pulse{animation:none;display:none}}"
        "</style>",
        f'<rect width="{W}" height="{H}" fill="{C["bg"]}"/>',
        space(keep_out),
    ]

    # Moldura externa do núcleo da cena + aba de título integrada na borda superior
    cx0, cy0, cw, ch = core_rect
    out.append(f'<path fill="{C["core_outer"]}" d="{notched(cx0, cy0, cw, ch, 6)}"/>')
    out.append(f'<path fill="{C["core_outer_fill"]}" d="{notched(cx0 + 4, cy0 + 4, cw - 8, ch - 8, 6)}"/>')
    hdr = tx["core_header"]
    hw = text_width(hdr, 2) + 28
    hx = cx0 + cw // 2 - hw // 2
    out.append(f'<path fill="{C["core_outer"]}" d="{notched(hx, cy0 - 12, hw, 28, 4)}"/>')
    out.append(f'<path fill="{C["bg"]}" d="{notched(hx + 4, cy0 - 8, hw - 8, 20, 4)}"/>')
    out.append(text(hdr, cx0 + cw // 2, cy0 - 5, 2, C["core_title"]))

    # Fios animados
    out.append(wire(w_player_lev, C["src_line"]))
    out.append(wire(w_player_mov, C["src_line"]))
    out.append(wire(w_world_mov, C["src_line"]))
    out.append(wire(w_world_dial, C["src_line"]))
    out.append(wire(w_world_inv, C["src_line"]))
    out.append(wire(w_world_save, C["save_line"]))
    out.append(wire(w_lev_puzz, C["core_line"]))
    out.append(wire(w_inv_puzz, C["core_line"]))
    out.append(wire(w_menus_save, C["save_line"]))
    out.append(wire(w_menus_prefs, C["save_line"]))

    # Setas pixel art
    out.append(arrow_right(406, 114, C["src_line"]))
    out.append(arrow_right(406, 214, C["src_line"]))
    out.append(arrow_right(406, 248, C["src_line"]))
    out.append(arrow_right(406, 337, C["src_line"]))
    out.append(arrow_up(835, 354, C["src_line"]))
    out.append(arrow_right(696, 159, C["core_line"]))
    out.append(arrow_up(835, 198, C["core_line"]))
    out.append(arrow_right(1046, 372, C["save_line"]))
    out.append(arrow_right(1046, 412, C["save_line"]))
    out.append(arrow_right(1046, 526, C["save_line"]))

    # Pulsos de sinal
    out.append(pulse([(272, 114), (402, 114)], C["pulse_src"], dur=2.4, begin=0.0))
    out.append(pulse([(654, 125), (674, 125), (674, 159), (692, 159)], C["pulse_core"], dur=2.0, begin=0.8))
    out.append(pulse([(835, 276), (835, 202)], C["pulse_core"], dur=2.0, begin=1.4))
    out.append(pulse([(150, 302), (150, 424), (1012, 424), (1012, 372), (1042, 372)], C["pulse_save"], dur=5.0, begin=0.4))
    out.append(pulse([(272, 526), (1042, 526)], C["pulse_save"], dur=4.2, begin=1.8))

    # Caixas — Coluna 1 (Fontes)
    out.append(box(*b_player, *nd["player"], C["src_line"], C["src_fill"], C["src_title"], C["src_sub"]))
    out.append(box(*b_world, *nd["world"], C["src_line"], C["src_fill"], C["src_title"], C["src_sub"]))
    out.append(box(*b_menus, *nd["menus"], C["src_line"], C["src_fill"], C["src_title"], C["src_sub"]))

    # Caixas — Coluna 2 (Núcleo)
    out.append(box(*b_levit, *nd["levitation"], C["core_line"], C["core_fill"], C["core_title"], C["core_sub"]))
    out.append(box(*b_move, *nd["movement"], C["core_line"], C["core_fill"], C["core_title"], C["core_sub"]))
    out.append(box(*b_dial, *nd["dialogue"], C["core_line"], C["core_fill"], C["core_title"], C["core_sub"]))
    out.append(box(*b_puzz, *nd["puzzles"], C["core_line"], C["core_fill"], C["core_title"], C["core_sub"]))
    out.append(box(*b_inv, *nd["inventory"], C["core_line"], C["core_fill"], C["core_title"], C["core_sub"]))

    # Caixas — Coluna 3 (Persistência)
    out.append(box(*b_save, *nd["save"], C["save_line"], C["save_fill"], C["save_title"], C["save_sub"]))
    out.append(box(*b_prefs, *nd["prefs"], C["save_line"], C["save_fill"], C["save_title"], C["save_sub"]))

    # Rótulos limpos flutuando acima/ao lado dos fios (mesmo estilo de RECOMEÇA A ÁREA no gameloop)
    out.append(text(lb["grab"], 328, 92, 2, C["src_title"]))
    out.append(text(lb["hazards"], 328, 226, 2, C["src_title"]))
    out.append(text(lb["items"], 850, 232, 2, C["core_title"], anchor="start"))
    out.append(text(lb["pickup"], 550, 402, 2, C["src_title"]))
    out.append(text(lb["checkpoint"], 924, 402, 2, C["save_title"]))
    out.append(text(lb["cont"], 640, 462, 2, C["save_title"]))
    out.append(text(lb["settings"], 640, 504, 2, C["save_title"]))

    out.append("</svg>")
    return "\n".join(out)


def main():
    for lang in TEXT:
        p = MEDIA / f"systems-{lang}.svg"
        p.write_text(build(lang), encoding="utf-8")
        print(p.relative_to(ROOT), p.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
