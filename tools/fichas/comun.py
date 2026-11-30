"""Ayudas compartidas por los recursos nuevos."""
import re
from base import *
from datos import sin_marcas, dibujo_de, EMO
import letras

VOCAB_MATE = r'^(SUMA|SUMAR|RESTA|RESTAR|NÚMERO|CIFRA|DECENA|CENTENA|UNIDAD|MIL|RECTA|SALTAR|SALTO|CONTAR|MAYOR|MENOR|ANTERIOR|SIGUIENTE|DOBLE|MITAD|MONEDA|BILLETE|PRECIO|VUELTO|TABLA|RESULTADO|MULTIPLICAR|DIVIDIR|REPARTIR|GRUPO|FILA|COLUMNA|TOTAL|IGUAL|MÁS|MENOS|FALTAR|SOBRAR|ORDEN|SERIE|DIEZ|CIEN|REAGRUPAR|CAMBIAR|CUENTA|MITAD|PARTE|FRACCIÓN|DECIMAL|ÁNGULO|FIGURA|LADO|VÉRTICE|ÁREA|PERÍMETRO|MEDIDA|METRO|GRÁFICO|DATO)(S|ES)?$'

def plano_txt(t): return sin_marcas(EMO.sub(' ', str(t))).strip()

def vocab(L, maxlen=10, minimo=3):
    """Palabras sueltas de la lección que se pueden trabajar en papel (vocabulario y respuestas de una palabra)."""
    ps = []
    for w, _ in L.glos:
        t = w.strip().upper()
        if ' ' in t: t = max(t.split(), key=len)
        ps.append(t)
    if L.materia != 'matematica':
        for a in L.acts('multiple_choice'):
            c = plano_txt(a['r'].get('correcta', '')).upper().strip(' .')
            ps.append(c)
    out = [p for p in dict.fromkeys(ps) if p.isalpha() and minimo <= len(p) <= maxlen and letras.se_puede(p)
           and p not in ('VERDADERO', 'FALSO', 'SI', 'SÍ', 'ESTÁ', 'BIEN', 'MAL', 'NINGUNA', 'TODAS')]
    if L.materia == 'matematica': out = [p for p in out if re.match(VOCAB_MATE, p)]
    return out

def correcta(a):
    c = a['r'].get('correcta')
    return c if isinstance(c, str) and c in a.get('o', []) else None

def caja(x, y, w, h, r=8, punteada=False, g=2.5, relleno='#fff'):
    return rect(x, y, w, h, r, relleno, g, 'stroke-dasharray="7 6"' if punteada else '')

def texto_fit(x, y, s, ancho, t=20, peso=700):
    t2 = min(t, ancho / max(len(s), 1) / .68)
    return txt(x, y, s, round(t2, 1), False, peso)

def partir(s, n):
    out, cur = [], ''
    for p in s.split():
        if cur and len(cur) + len(p) + 1 > n: out.append(cur); cur = p
        else: cur = (cur + ' ' + p).strip()
    return out + ([cur] if cur else [])

def parrafo(x, y, s, n, t=15, peso=700, alto=None, ancla='middle'):
    alto = alto or t * 1.25
    return ''.join(txt(x, y + i * alto, l, t, False, peso, ancla) for i, l in enumerate(partir(s, n)))

def trazar(palabra, x, y, escala=.42, paso=31, modelo=False):
    return ''.join(letras.glifo(c, x + i * paso, y, escala, modelo, punto=False) for i, c in enumerate(palabra) if c != ' ')

def hueca(palabra, x, y, escala, paso):
    """Letras grandes huecas para pintar."""
    h = ''
    for i, c in enumerate(palabra):
        g = letras.glifo(c, x + i * paso, y, escala, True, punto=False)
        h += g.replace('class="modelo"', 'fill="none" stroke="#111" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"')
        h += g.replace('class="modelo"', 'fill="none" stroke="#fff" stroke-width="12.5" stroke-linecap="round" stroke-linejoin="round"')
    return h

def renglon(x1, y, x2): return linea(x1, y, x2, y, 1.5, '#777')

def desordenar(L, xs):
    m = list(xs)
    for _ in range(20):
        L.rng.shuffle(m)
        if m != list(xs): break
    return m
