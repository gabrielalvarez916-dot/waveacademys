"""Inglés de primer ciclo: saludos, cómo estás, edad, preguntas de sí o no, juguetes y tamaños."""
import re
from base import *
from registro import recurso
from comun import *
import letras

ING = ['ingles']
def es(L, patron): return bool(re.search(patron, f'{L.titulo} {L.objetivo} {L.nombre} ' + ' '.join(w for w, _ in L.glos), re.I))
NUM = {'ONE': 1, 'TWO': 2, 'THREE': 3, 'FOUR': 4, 'FIVE': 5, 'SIX': 6, 'SEVEN': 7, 'EIGHT': 8, 'NINE': 9, 'TEN': 10}
SALUDO = r'hello|goodbye|saludar|how are|happy|sad|good morning|good night|my name|name'

@recurso('en-saludos-en-globos', ING, (1, 2), 'dialogar', 3)
def saludos(L):
    if not es(L, r'hello|goodbye|saludar|good morning|name'): return None
    h = ''
    for i, (w, e) in enumerate([('HELLO', '👋'), ('GOODBYE', '🚪')]):
        x = 4 + i * 346
        h += caja(x, 4, 336, 92, 40) + trazar(w, x + 168 - len(w) * 16, 28, .42, 32) + f'<path d="M{x+80} 96 L{x+70} 128 L{x+116} 96" fill="#fff" stroke="#111" stroke-width="2.5"/>'
        h += caja(x, 134, 336, 180, 12, True) + dibujo_svg(e, x + 266, 142, 58)
    return Act('en-saludos-en-globos', 'dibujar', L.M('Repasá y dibujá.'), 'a la izquierda alguien que llega y a la derecha alguien que se va. Digan «hello» y «goodbye».', svg(690, 320, h))

@recurso('en-actuar-saludos', ING, (1, 2), 'actuar', 2)
def actuar_saludos(L):
    if not es(L, SALUDO): return None
    its = [('👋', 'HELLO'), ('🚪', 'GOODBYE'), ('😀', 'HAPPY'), ('😢', 'SAD'), ('🌞', 'MORNING'), ('🌙', 'NIGHT')]
    h = ''
    for i, (e, w) in enumerate(its):
        x, y = 4 + (i % 3) * 229, 4 + (i // 3) * 148
        h += caja(x, y, 223, 142, 0, True, 1.8) + dibujo_svg(e, x + 74, y + 12, 76) + txt(x + 111, y + 122, w, 21)
    return Act('en-actuar-saludos', 'recortar', L.M('Recortá, actuá y adiviná.'), 'dé vuelta las tarjetas; el chico saca una, la actúa y dice la palabra en inglés.', svg(690, 300, h))

@recurso('en-how-are-you', ING, (1, 2), 'expresar', 3)
def como_estas(L):
    if not es(L, r'how are|happy|sad|cómo estás'): return None
    h = ''
    for i, (e, w) in enumerate([('😀', 'HAPPY'), ('😢', 'SAD'), ('😠', 'ANGRY'), ('😴', 'SLEEPY')][:4]):
        x = 4 + i * 172; h += caja(x, 4, 166, 150, 12) + dibujo_svg(e, x + 38, 12, 90) + txt(x + 83, 136, w, 21)
    h += txt(20, 200, 'HOW ARE YOU?', 24, False, 700, 'start') + circ(180, 320, 100) + caja(340, 230, 330, 180, 14, True) + txt(505, 258, "I'M …", 21)
    return Act('en-how-are-you', 'dibujar', L.M('¿Cómo estás? Dibujá.'), 'pregúntele «How are you?». Que dibuje su cara y conteste en voz alta.', svg(690, 424, h))

def numero_de(L):
    ns = [NUM[w] for a in L.A for w in re.findall(r'\b(ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN)\b', str(a))]
    return list(dict.fromkeys(ns))

@recurso('en-torta-de-velitas', ING, (1, 2), 'completar-dibujo', 3)
def torta(L):
    if not es(L, r'\bold\b|años|edad|i am'): return None
    nombres = {v: k for k, v in NUM.items()}; ns = L.alguna([3, 5, 6, 7, 8, 10], 3)
    h = ''
    for i, n in enumerate(ns):
        x = 4 + i * 231
        h += caja(x, 4, 222, 270, 12) + txt(x + 111, 40, f'I AM {nombres[n]}', 23) + caja(x + 24, 168, 174, 72, 10) + linea(x + 24, 196, x + 198, 196, 2) + linea(x + 10, 244, x + 212, 244, 4)
    return Act('en-torta-de-velitas', 'dibujar', L.M('Dibujá las velitas.'), 'lean el cartel en inglés; que dibuje esa cantidad de velitas en cada torta.', svg(690, 280, h))

@recurso('en-mi-torta', ING, (1, 2), 'sobre-mi', 3)
def mi_torta(L):
    if not es(L, r'\bold\b|años|edad'): return None
    h = ''.join(txt(52 + i * 65, 40, w, 17) + caja(22 + i * 65, 52, 60, 46, 8) + txt(52 + i * 65, 84, NUM[w], 22) for i, w in enumerate(NUM))
    h += txt(20, 150, 'HOW OLD', 24, False, 700, 'start') + txt(20, 182, 'ARE YOU?', 24, False, 700, 'start') + caja(170, 250, 350, 100, 14) + linea(170, 290, 520, 290, 2) + linea(140, 356, 550, 356, 5)
    return Act('en-mi-torta', 'dibujar', L.M('Pintá tu número.'), 'pinta el número de su edad, dibuja esas velitas y dice «I am …».', svg(690, 362, h))

COSAS = [('✏️', 'PENCIL'), ('📖', 'BOOK'), ('🖊️', 'PEN'), ('🎒', 'BAG'), ('📏', 'RULER'), ('⚽', 'BALL'), ('🧸', 'TEDDY'), ('🚗', 'CAR'), ('🪁', 'KITE')]

@recurso('en-yes-or-no', ING, (1, 2), 'decidir', 3)
def yes_no(L):
    if not es(L, r'\bis it\b|\byes\b|what is|pregunta'): return None
    if es(L, r'\bold\b|how are'): return None
    sel = L.alguna([c for c in COSAS if archivo(c[0])], 4); h = ''
    nombres = [w for _, w in sel]
    for i, (e, w) in enumerate(sel):
        y = 4 + i * 86; preg = w if i % 2 == 0 else nombres[(i + 1) % 4]
        h += dibujo_svg(e, 8, y + 6, 68) + txt(96, y + 50, f'IS IT A {preg}?', 21, False, 700, 'start')
        for j, r in enumerate(['YES', 'NO']): h += caja(450 + j * 120, y + 16, 105, 48, 24) + txt(502 + j * 120, y + 48, r, 22)
        h += linea(0, y + 82, 690, y + 82, 1, '#bbb')
    return Act('en-yes-or-no', 'encerrar', L.M('Encerrá YES o NO.'), 'lea la pregunta en voz alta y que mire el dibujo antes de contestar.', svg(690, 350, h))

JUGUETES = [('⚽', 'BALL'), ('🧸', 'TEDDY'), ('🚗', 'CAR'), ('🪁', 'KITE'), ('🤖', 'ROBOT'), ('🚂', 'TRAIN'), ('🪀', 'YO-YO')]

def es_juguetes(L): return es(L, r'\btoys?\b|ball|teddy|juguete|\bbig\b|\bsmall\b')

@recurso('en-caja-de-juguetes', ING, (1, 2), 'ubicar', 3)
def caja_juguetes(L):
    if not es_juguetes(L): return None
    sel = L.alguna([j for j in JUGUETES if archivo(j[0])], 4); h = ''
    for i, (e, w) in enumerate(sel):
        x = 4 + i * 172; h += caja(x, 4, 166, 150, 12) + dibujo_svg(e, x + 38, 14, 90) + (trazar(w, x + 83 - len(w) * 12, 112, .3, 24) if '-' not in w else txt(x + 83, 140, w, 21))
    colores = ['RED', 'BLUE', 'GREEN', 'YELLOW']
    h += ''.join(txt(40, 210 + i * 40, w, 22, False, 700, 'start') + txt(240, 210 + i * 40, '→', 24) + txt(280, 210 + i * 40, c, 22, False, 700, 'start') for i, ((_, w), c) in enumerate(zip(sel, L.alguna(colores, 4))))
    return Act('en-caja-de-juguetes', 'pintar', L.M('Repasá y pintá.'), 'lea cada renglón en inglés («the ball is red»); que pinte cada juguete de ese color.', svg(690, 340, h))

@recurso('en-big-or-small', ING, (1, 2), 'comparar', 3)
def big_small(L):
    if not es(L, r'\bbig\b|\bsmall\b|grande|chico|toys'): return None
    sel = L.alguna([j for j in JUGUETES if archivo(j[0])], 3); h = ''
    for i, (e, _) in enumerate(sel):
        y = 4 + i * 100; grande = L.rng.randint(0, 1)
        for j in range(2):
            t = 88 if j == grande else 44; h += caja(80 + j * 300, y, 230, 94, 10) + dibujo_svg(e, 195 + j * 300 - t / 2, y + 47 - t / 2, t)
    h = txt(20, 28, 'BIG → RED', 22, False, 700, 'start') + txt(400, 28, 'SMALL → BLUE', 22, False, 700, 'start') + f'<g transform="translate(0,44)">{h}</g>'
    return Act('en-big-or-small', 'pintar', L.M('Pintá: BIG y SMALL.'), 'el juguete grande va de rojo y el chico de azul.', svg(690, 346, h))

@recurso('en-dibuja-big-small', ING, (1, 2), 'dibujar-contraste', 2)
def dibuja_bs(L):
    if not es(L, r'\bbig\b|\bsmall\b'): return None
    h = ''
    for i, (t, w) in enumerate([('A BIG BALL', 'BIG'), ('A SMALL BALL', 'SMALL'), ('A BIG TEDDY', 'BIG'), ('A SMALL CAR', 'SMALL')]):
        x, y = 4 + (i % 2) * 346, 4 + (i // 2) * 172; h += caja(x, y, 336, 164, 12) + txt(x + 168, y + 30, t, 21)
    return Act('en-dibuja-big-small', 'dibujar', L.M('Dibujá grande o chico.'), 'lea cada cartel en inglés antes de que dibuje.', svg(690, 346, h))

@recurso('en-listen-and-draw', ING, (1, 2), 'escuchar', 1)
def escucha(L):
    ws = [w for w, _ in L.glos]
    if len(ws) < 2: return None
    h = ''.join(caja(4 + (i % 2) * 346, 4 + (i // 2) * 152, 336, 144, 12) + txt(28 + (i % 2) * 346, 34 + (i // 2) * 152, i + 1, 20) for i in range(4))
    return Act('en-listen-and-draw', 'dibujar', L.M('Escuchá y dibujá.'), 'diga en inglés una de estas palabras por casillero y no la traduzca: ' + ', '.join(w.lower() for w in ws) + ' (puede repetirlas).', svg(690, 306, h))
