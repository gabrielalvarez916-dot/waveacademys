"""Mayúsculas de un solo trazo (caja 60x100) para repasar. Los acentos y la virgulilla se agregan arriba."""
import unicodedata
T = {
 'A':'M30 8 L6 92 M30 8 L54 92 M15 62 H45','B':'M10 8 V92 M10 8 H32 C54 8 54 48 32 48 H10 M32 48 C58 48 58 92 32 92 H10',
 'C':'M52 22 C40 0 6 6 6 50 C6 94 40 100 52 78','D':'M10 8 V92 M10 8 H24 C62 8 62 92 24 92 H10','E':'M12 8 V92 M12 8 H52 M12 50 H44 M12 92 H52',
 'F':'M12 8 V92 M12 8 H52 M12 50 H44','G':'M52 22 C40 0 6 6 6 50 C6 96 48 102 53 74 V54 H34','H':'M10 8 V92 M50 8 V92 M10 50 H50','I':'M30 8 V92',
 'J':'M46 8 V68 C46 100 10 100 10 72','K':'M12 8 V92 M50 8 L12 56 M26 42 L52 92','L':'M12 8 V92 H52','M':'M7 92 V8 L30 58 L53 8 V92',
 'N':'M10 92 V8 L50 92 V8','O':'M30 8 C12 8 5 28 5 50 C5 72 12 92 30 92 C48 92 55 72 55 50 C55 28 48 8 30 8','P':'M11 92 V8 H32 C58 8 58 52 32 52 H11',
 'Q':'M30 8 C12 8 5 28 5 50 C5 72 12 92 30 92 C48 92 55 72 55 50 C55 28 48 8 30 8 M36 70 L55 94','R':'M11 92 V8 H32 C58 8 58 50 32 50 H11 M30 50 L52 92',
 'S':'M50 20 C38 2 8 6 10 28 C12 46 50 48 51 70 C52 96 18 100 8 80','T':'M6 8 H54 M30 8 V92','U':'M8 8 V62 C8 82 18 92 30 92 C42 92 52 82 52 62 V8',
 'V':'M6 8 L30 92 L54 8','W':'M3 8 L17 92 L30 40 L43 92 L57 8','X':'M8 8 L52 92 M52 8 L8 92','Y':'M6 8 L30 48 L54 8 M30 48 V92','Z':'M9 8 H52 L8 92 H53',
}
INICIO = {'A':(30,8),'B':(10,8),'C':(52,22),'D':(10,8),'E':(12,8),'F':(12,8),'G':(52,22),'H':(10,8),'I':(30,8),'J':(46,8),'K':(12,8),'L':(12,8),'M':(7,92),
 'N':(10,92),'O':(30,8),'P':(11,92),'Q':(30,8),'R':(11,92),'S':(50,20),'T':(6,8),'U':(8,8),'V':(6,8),'W':(3,8),'X':(8,8),'Y':(6,8),'Z':(9,8)}
MARCAS = {'́':'M26 1 L38 -12', '̃':'M16 -4 C22 -14 30 2 44 -8', '̈':'M20 -6 h1 M40 -6 h1'}
def _partes(c):
    d = unicodedata.normalize('NFD', c.upper()); return d[0], d[1:]
def se_puede(palabra):
    return all(c == ' ' or _partes(c)[0] in T for c in palabra)
def glifo(c, x, y, escala, modelo=False, punto=True):
    base, marcas = _partes(c); d = T[base] + ''.join(' ' + MARCAS[m] for m in marcas if m in MARCAS)
    cl = 'modelo' if modelo else 'punteada'; ix, iy = INICIO[base]
    return f'<g transform="translate({x},{y}) scale({escala})"><path d="{d}" class="{cl}"/>' + ('' if modelo or not punto else f'<circle cx="{ix}" cy="{iy}" r="5"/>') + '</g>'
