#!/usr/bin/env python3
"""Gera a cena em pixel art (SVG animado) em quatro versões de tempo.

Uso: python3 gen.py <pasta de saída>
Gera scene-sol.svg, scene-nublado.svg, scene-chuva.svg e scene-noite.svg.
"""
import os
import sys

WALL = ('#6E8A6B', '#4F654D')
W, H, SCALE = 160, 90, 5

PAL = {
    # pessoa
    'H': '#3B3A41', 'h': '#2A2930', 'w': '#4D4C55',  # cabelo preto suave, com leve brilho
    'S': '#E2B48C', 's': '#C08D68',            # pele
    'G': '#26262B', 'L': '#9CCFE0', 'E': '#26262B',  # óculos
    'T': '#2F5D7C', 't': '#244960',            # camiseta
    'P': '#34343F', 'p': '#2A2A33',            # calça
    # cachorro caramelo
    'D': '#D58D42', 'd': '#A8692C', 'X': '#F1E4CC', 'n': '#2A1B12', 'k': '#6B3E18',
    'e': '#9A5A22', 'R': '#C0392B', 'Z': '#F2C14E',
    # nuvens / sol / lua
    'C': '#FFFFFF', 'c': '#DCE6EE', 'g': '#9AA4AE', 'q': '#7D8791',
    'Y': '#FFD95A', 'y': '#FFB938', 'M': '#F2EBC9',
}


def runs(grid, x0, y0, pal=PAL):
    """Converte um sprite em texto em <rect>, unindo pixels vizinhos da mesma cor."""
    out = []
    for r, row in enumerate(grid):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch == '.':
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == ch:
                c += 1
            out.append(rect(x0 + start, y0 + r, c - start, 1, pal[ch]))
    return ''.join(out)


def rect(x, y, w, h, color, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"{extra}/>'


HEAD = [
    "...hHHHHh....",
    ".hHHwwwHHHh..",
    "hHwwHHHHwwHh.",
    "hHHHHwwwHHHH.",
    "hwwHHHHHSSSS.",
    "hHHwwHSSSSSS.",
    "hHHHHSSSGGGG.",
    "hwwHsGGGGLEG.",
    "hHHHssSSGLLGS",
    ".hwHHSSSGGGGS",
    ".hHHSSSSSSSS.",
    "..hSSSSSSSSs.",
    "...sSSSSSSS..",
    "....sSSSSs...",
    ".....sSSs....",
]

DOG = [
    "...dDDDd..........................",
    "..dDDDDDd.......ddDDDDDDdd........",
    "XXDDnnDDee....dDDDDDDDDDDDDd......",
    "nXXDDDDeeeRdDDDDDDDDDDDDDDDDDd....",
    "XXXXDDDeeeRDDDDDDDDDDDDDDDDDDDd...",
    ".XXXDDDDeeRDDDDDDDDDDDDDDDDDDDDd..",
    "..XXXDDDDZRDDDDDDDDDDDDDDDDDDDDd..",
    ".XXXXXXDDDDDDDDDDDDDDDDDDdXXDDd...",
    "XXXXXXXXXddDDDDDDDDDDDDDdXXXXd....",
]
TAIL = [
    "..dd",
    ".dDd",
    "dDd.",
]

CLOUD = [
    "....CCC.....",
    "..CCCCCCC...",
    ".CCCCCCCCCC.",
    "ccccccccccc.",
]
CLOUD_GRAY = [row.replace('C', 'g').replace('c', 'q') for row in CLOUD]
SUN = [
    "..YYY..",
    ".YYYYY.",
    "YYYYYYY",
    "YYYYYYY",
    "YYYYYYy",
    ".YYYYy.",
    "..yyy..",
]
MOON = [
    ".MMM.",
    "MMM..",
    "MM...",
    "MMM..",
    ".MMM.",
]

# Janela: área do vidro
WX, WY, WW, WH = 10, 12, 40, 30

CSS = """
.type{animation:type .36s steps(1) infinite}
@keyframes type{50%{transform:translateY(-1px)}}
.code{animation:code 14s steps(40) infinite}
@keyframes code{to{transform:translateY(-40px)}}
.cursor{animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.steam{animation:steam 3s linear infinite;opacity:0}
.steam.b{animation-delay:1s}.steam.c{animation-delay:2s}
@keyframes steam{0%{opacity:0;transform:translateY(0)}20%{opacity:.8}100%{opacity:0;transform:translateY(-7px)}}
.breath{transform-box:fill-box;transform-origin:50% 100%;animation:breath 3.2s ease-in-out infinite}
@keyframes breath{50%{transform:scaleY(1.06)}}
.tail{animation:tail 4s steps(1) infinite}
@keyframes tail{80%{transform:translateY(0)}84%{transform:translateY(-1px)}88%{transform:translateY(0)}92%{transform:translateY(-1px)}96%{transform:translateY(0)}}
.drift1{animation:drift 38s linear infinite}
.drift2{animation:drift 52s linear infinite -20s}
.drift3{animation:drift 45s linear infinite -33s}
@keyframes drift{from{transform:translateX(-16px)}to{transform:translateX(44px)}}
.rain{animation:rain .5s steps(6) infinite}
@keyframes rain{to{transform:translateY(12px)}}
.tw{animation:tw 2.4s steps(1) infinite}.tw.b{animation-delay:.8s}.tw.c{animation-delay:1.6s}
@keyframes tw{50%{opacity:.25}}
.zz{animation:zz 4s linear infinite;opacity:0}
@keyframes zz{0%{opacity:0;transform:translate(0,0)}25%{opacity:1}100%{opacity:0;transform:translate(3px,-6px)}}
"""

SKY = {
    'sol': ('#79BEEB', '#A9D8F5', '#5E9152', '#7DAF6B'),
    'nublado': ('#9EADBB', '#B9C5D0', '#52764C', '#6B8E60'),
    'chuva': ('#5E6B79', '#6F7C8A', '#3F5A3D', '#506E4B'),
    'noite': ('#0C1730', '#16254A', '#16301F', '#1E3D29'),
}


def window(weather):
    sky, sky2, hill, hill2 = SKY[weather]
    p = [f'<clipPath id="win"><rect x="{WX}" y="{WY}" width="{WW}" height="{WH}"/></clipPath>',
         '<g clip-path="url(#win)">',
         rect(WX, WY, WW, WH, sky), rect(WX, WY + 18, WW, 12, sky2)]
    if weather == 'sol':
        p.append(runs(SUN, 38, 15))
        p.append(f'<g class="drift1">{runs(CLOUD, 4, 17)}</g>')
        p.append(f'<g class="drift2">{runs(CLOUD, 0, 24)}</g>')
    elif weather == 'nublado':
        for cls, x, y in (('drift1', 2, 14), ('drift2', 6, 20), ('drift3', -2, 22)):
            p.append(f'<g class="{cls}">{runs(CLOUD_GRAY if y != 20 else CLOUD, x, y)}</g>')
    elif weather == 'chuva':
        p.append(f'<g class="drift1">{runs(CLOUD_GRAY, 2, 13)}</g>')
        p.append(f'<g class="drift3">{runs(CLOUD_GRAY, 0, 17)}</g>')
        drops = []
        for i in range(14):
            x = WX + 1 + (i * 7) % WW
            y = WY - 12 + (i * 5) % 24
            drops.append(rect(x, y, 1, 2, '#A9C3DA'))
            drops.append(rect(x, y + 12, 1, 2, '#A9C3DA'))
            drops.append(rect(x, y + 24, 1, 2, '#A9C3DA'))
        p.append(f'<g class="rain">{"".join(drops)}</g>')
    elif weather == 'noite':
        p.append(runs(MOON, 40, 15))
        for i, (x, y) in enumerate(((14, 15), (22, 19), (30, 14), (18, 24), (34, 22), (45, 26), (26, 27))):
            cls = 'tw ' + 'abc'[i % 3]
            p.append(f'<g class="{cls}">{rect(x, y, 1, 1, "#F5F0D8")}</g>')
    # colinas e igrejinha
    p.append(f'<path d="M{WX} {WY+24} q10 -6 22 -2 q10 -5 18 1 V{WY+WH} H{WX}Z" fill="{hill2}"/>')
    p.append(f'<path d="M{WX} {WY+27} q14 -5 26 0 q8 -3 14 1 V{WY+WH} H{WX}Z" fill="{hill}"/>')
    church = '#EDE6D8' if weather != 'noite' else '#8C93A6'
    p.append(rect(18, WY + 21, 4, 3, church) + rect(19, WY + 19, 2, 2, church) + rect(19, WY + 18, 2, 1, '#C9A54E'))
    if weather == 'noite':
        p.append(rect(19, WY + 22, 1, 1, '#FFD27A'))
    p.append('</g>')
    # moldura, travessas e peitoril
    p.append(f'<path d="M{WX-2} {WY-2}h{WW+4}v{WH+4}h-{WW+4}Z M{WX} {WY}v{WH}h{WW}v-{WH}Z" fill="#6E4C2F" fill-rule="evenodd"/>')
    p.append(rect(WX + WW // 2 - 1, WY, 2, WH, '#6E4C2F') + rect(WX, WY + 14, WW, 2, '#6E4C2F'))
    p.append(rect(WX - 4, WY + WH + 2, WW + 8, 2, '#8A6040') + rect(WX - 3, WY + WH + 4, WW + 6, 1, '#5A3D25'))
    return ''.join(p)


def code_lines():
    colors = ['#E7CB82', '#2EE6C8', '#B38BFF', '#7C8792', '#D8D2C4', '#E7CB82', '#7C8792']
    widths = [(0, 9), (2, 14), (2, 7), (4, 12), (4, 6), (2, 10), (0, 4), (0, 0),
              (0, 11), (2, 8), (4, 15), (4, 9), (2, 5), (0, 3), (0, 0), (0, 13),
              (2, 10), (2, 6), (4, 13), (0, 5)]
    out = []
    for block in (0, 40):
        for i, (ind, w) in enumerate(widths):
            if not w:
                continue
            y = block + i * 2
            x = 0
            # cada linha com duas cores, como palavras
            first = max(2, w // 3)
            out.append(rect(ind, y, first, 1, colors[i % len(colors)]))
            out.append(rect(ind + first + 1, y, max(1, w - first - 1), 1, colors[(i + 3) % len(colors)]))
    return ''.join(out)


def screen():
    return (rect(108, 30, 28, 20, '#0E1A1F')
            + '<clipPath id="scr"><rect x="109" y="31" width="26" height="18"/></clipPath>'
            f'<g clip-path="url(#scr)"><g transform="translate(110 32)"><g class="code">{code_lines()}</g></g></g>'
            f'<g class="cursor">{rect(131, 47, 2, 1, "#2EE6C8")}</g>')


def scene(weather):
    night = weather == 'noite'
    p = []
    # parede, rodapé e chão
    p.append(rect(0, 0, W, 72, WALL[0]) + rect(0, 70, W, 2, WALL[1]))
    p.append(rect(0, 72, W, 18, '#3D2F23') + rect(0, 79, W, 1, '#35291E') + rect(0, 86, W, 1, '#35291E'))
    p.append(window(weather))
    # quadro com a Órbita
    p.append(rect(58, 8, 14, 14, '#C9A54E') + rect(59, 9, 12, 12, '#17130E'))
    p.append('<g fill="none" stroke="#C9A54E" stroke-width="1" shape-rendering="crispEdges">'
             '<circle cx="65" cy="15" r="4.5"/></g>'
             + runs(['BB.', 'B.B', 'BB.', 'B.B', 'BB.'], 64, 13, {'B': '#F1E4CC'})
             + rect(68, 12, 1, 1, '#E7CB82'))
    # porta-retrato da família: Flávio, esposa, filha, filho e o cachorro
    FP = {'H': '#3B3A41', 'G': '#26262B', 'S': '#E2B48C', 'T': '#2F5D7C', 'L': '#BFE3EE', 'P': '#34343F',
          'h': '#5A3A22', 'V': '#B0476A', 'k': '#2B2A2E', 'O': '#4E8F52', 'U': '#7A5A8C',
          'D': '#D58D42', 'R': '#C0392B', 'n': '#2A1B12', 'm': '#B5615A',
          'e': '#9A5A22', 'X': '#F1E4CC', 'Z': '#F2C14E'}
    p.append(rect(76, 4, 38, 20, '#6E4C2F') + rect(77, 5, 36, 18, '#EDE6D8'))
    p.append(rect(78, 6, 34, 10, '#9CCBEA') + rect(78, 16, 34, 6, '#7DAF6B'))
    p.append(runs([".HHHHH.", ".HHHHH.", ".HSSSH.", ".GLGLG.", ".SSSSS.", ".SSmSS.", "..SSS..",
                   "TTTTTTT", "TTTTTTT", "TTTTTTT", "TTTTTTT", "TTTTTTT", "TTTTTTT"], 78, 9, FP))
    p.append(runs([".hhhhh.", "hhhhhhh", "hSSSSSh", "hSnSnSh", "hSSSSSh", "hSSmSSh", "hhSSShh",
                   "VVVVVVV", "VVVVVVV", "VVVVVVV", "VVVVVVV", "VVVVVVV", "VVVVVVV"], 85, 9, FP))
    p.append(runs([".hhhhhR", "hhhhhhh", "hSSSSSh", "hSnSnSh", "hSSmSSh", ".hSSSh.",
                   "UUUUUUU", "UUUUUUU", "UUUUUUU", "UUUUUUU"], 92, 12, FP))
    p.append(runs([".kkkkk.", ".kkkkk.", ".SSSSS.", ".SnSnS.", ".SSmSS.", "..SSS..",
                   "OOOOOOO", "OOOOOOO", "OOOOOOO", "OOOOOOO"], 99, 12, FP))
    p.append(runs(["ee..ee", "eDDDDe", "DnDDnD", "DDXXDD", "DXnnXD", "DXXXXD", "RRZRRR", "DDDDDD"], 106, 14, FP))
    # prateleira com livros
    p.append(rect(140, 24, 18, 2, '#7D5735'))
    books = [(141, 4, 10, '#7A3B3B'), (143, 3, 9, '#2F5D7C'), (146, 4, 11, '#C9A54E'),
             (148, 3, 8, '#4E7A4A'), (153, 3, 6, '#D8D2C4')]
    for x, w, h, col in books:
        p.append(rect(x, 24 - h, w - 1, h, col))
    p.append(rect(152, 20, 1, 4, '#8A6040'))
    # caminha e cachorro
    p.append(rect(13, 73, 40, 6, '#6A3232') + rect(12, 74, 42, 5, '#6A3232'))
    p.append(rect(15, 76, 36, 4, '#C9A99A'))
    p.append(f'<g class="breath">{runs(DOG, 16, 68)}</g>')
    p.append(f'<g class="tail">{runs(TAIL, 47, 72)}</g>')
    p.append(rect(11, 79, 44, 7, '#8A4242') + rect(12, 86, 42, 1, '#6A3232') + rect(12, 79, 42, 1, '#A55252'))
    p.append('<g class="zz" fill="#F1E4CC">' + runs(['ZZZ', '..Z', '.Z.', 'Z..', 'ZZZ'], 20, 62, {'Z': '#F1E4CC'}) + '</g>')
    # mesa
    p.append(rect(88, 58, 66, 2, '#8E5D36') + rect(88, 60, 66, 1, '#6B4426'))
    p.append(rect(90, 61, 3, 25, '#6B4426') + rect(149, 61, 3, 25, '#6B4426'))
    # monitor
    p.append(rect(120, 51, 4, 5, '#2A2A30') + rect(115, 56, 14, 2, '#2A2A30'))
    p.append(rect(106, 28, 32, 24, '#1C1C22') + rect(108, 30, 28, 20, '#0E1A1F'))
    p.append(screen())
    # teclado
    p.append(rect(93, 56, 14, 2, '#3A3A44') + rect(94, 56, 12, 1, '#5C5C68'))
    # caneca e vapor
    p.append(rect(140, 52, 6, 6, '#EDE6D8') + rect(141, 52, 4, 1, '#5A3A22') + rect(140, 57, 6, 1, '#C9BFAE'))
    p.append(rect(146, 53, 2, 1, '#EDE6D8') + rect(147, 54, 1, 2, '#EDE6D8') + rect(146, 56, 2, 1, '#EDE6D8'))
    for cls, x in (('a', 141), ('b', 143), ('c', 142)):
        p.append(f'<g class="steam {cls}">{rect(x, 49, 1, 2, "#D9D9D9")}</g>')
    # cadeira (encosto atrás da pessoa)
    p.append(rect(67, 42, 4, 24, '#3E3E48') + rect(68, 43, 2, 22, '#4C4C58'))
    # pessoa
    p.append(runs(HEAD, 74, 27))
    p.append(rect(76, 42, 9, 1, '#2F5D7C') + rect(75, 43, 11, 16, '#2F5D7C') + rect(75, 43, 2, 16, '#244960'))
    p.append(rect(80, 44, 5, 9, '#244960'))
    p.append(rect(74, 58, 13, 4, '#34343F') + rect(74, 61, 26, 4, '#34343F') + rect(74, 64, 26, 1, '#2A2A33'))
    p.append(rect(95, 65, 5, 19, '#34343F') + rect(95, 65, 1, 19, '#2A2A33'))
    p.append(rect(95, 84, 8, 2, '#1E1E24') + rect(95, 86, 9, 1, '#111114'))
    p.append(f'<g class="type">{rect(82, 52, 12, 3, "#2F5D7C") + rect(82, 54, 12, 1, "#244960") + rect(94, 52, 4, 3, "#E2B48C") + rect(97, 54, 1, 1, "#C08D68")}</g>')
    # assento e base da cadeira
    p.append(rect(68, 64, 20, 2, '#4C4C58') + rect(68, 66, 20, 1, '#3E3E48'))
    p.append(rect(77, 67, 2, 15, '#2A2A30') + rect(70, 82, 16, 2, '#2A2A30'))
    p.append(rect(70, 84, 2, 2, '#111114') + rect(84, 84, 2, 2, '#111114') + rect(77, 84, 2, 2, '#111114'))
    if night:
        p.append(f'<rect width="{W}" height="{H}" fill="#050A1E" opacity=".42"/>')
        p.append('<radialGradient id="glow"><stop offset="0" stop-color="#7FE8DA" stop-opacity=".22"/>'
                 '<stop offset="1" stop-color="#7FE8DA" stop-opacity="0"/></radialGradient>'
                 '<ellipse cx="118" cy="42" rx="36" ry="26" fill="url(#glow)"/>')
        p.append(screen())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*SCALE}" height="{H*SCALE}" '
            f'shape-rendering="crispEdges"><style>{CSS}</style>{"".join(p)}</svg>')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for wthr in SKY:
        with open(os.path.join(out, f'scene-{wthr}.svg'), 'w') as f:
            f.write(scene(wthr))
    print('ok')
