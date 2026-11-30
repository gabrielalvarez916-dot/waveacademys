"""Lengua de primer ciclo (y lo que sirve en toda Lengua): cuento, fábula, oración, lista, poema, carta y reglas de escritura."""
import re
from base import *
from registro import recurso
from comun import *
import letras

LEN = ['lengua']
def es(L, patron): return bool(re.search(patron, f'{L.titulo} {L.objetivo} {L.nombre} ' + ' '.join(w for w, _ in L.glos), re.I))
CUENTO = r'cuento|fábula|personaje|chanchit|cenicienta|caperucita|historia|escena'
def v(inicio, ancho, alto, titulo=None, x=4, y=4):
    h = caja(x, y, ancho, alto, 12)
    if titulo: h += txt(x + ancho / 2, y + 28, titulo, 17) + linea(x, y + 40, x + ancho, y + 40, 2)
    return h

@recurso('len-tapa-del-cuento', LEN, (1, 2), 'crear-tapa', 3)
def tapa(L):
    if not es(L, r'título|tapa|' + CUENTO): return None
    h = caja(190, 4, 310, 360, 8, g=4) + linea(210, 4, 210, 364, 2) + caja(228, 22, 254, 62, 8, True)
    h += renglon(244, 66, 466) + txt(355, 354, 'AUTOR:', 12, False, 700) + renglon(386, 356, 470)
    return Act('len-tapa-del-cuento', 'dibujar', L.M('Inventá la tapa.'), 'elijan un cuento de la lección. Arriba va el título (puede copiarlo) y abajo un dibujo que dé pistas.', svg(690, 370, h))

@recurso('len-mapa-del-cuento', LEN, (1, 2), 'organizar', 3)
def mapa(L):
    if not es(L, CUENTO): return None
    h = ''
    for i, t in enumerate(['PERSONAJES', 'LUGAR', 'PROBLEMA', 'FINAL']):
        h += v(0, 336, 168, t, 4 + (i % 2) * 346, 4 + (i // 2) * 178)
    return Act('len-mapa-del-cuento', 'dibujar', L.M('Dibujá el mapa del cuento.'), 'conversen cada parte antes de dibujar. En «lugar», dónde pasa.', svg(690, 354, h))

@recurso('len-retrato-de-personaje', LEN, (1, 2), 'retratar', 3)
def retrato(L):
    if not es(L, CUENTO + r'|viste|adjetivo|describir'): return None
    alto = 300
    h = caja(14, 4, 330, alto, 150) + txt(520, 34, 'SE LLAMA', 17) + renglon(380, 90, 670)
    if L.grado == 1: h += renglon(380, 135, 670)
    else: h += txt(520, 150, 'ES', 17) + ''.join(renglon(380, 195 + i * 46, 670) for i in range(3))
    return Act('len-retrato-de-personaje', 'dibujar', L.M('Dibujá tu personaje.'), 'elige un personaje. Que lo nombre y diga cómo es antes de escribir.', svg(690, alto + 8, h))

@recurso('len-como-se-siente', LEN, (1, 2), 'emocion', 3)
def siente(L):
    if not es(L, r'emoci|siente|sentimiento|moraleja|leer con|' + CUENTO): return None
    caras = L.alguna([('😀', 'CONTENTO'), ('😢', 'TRISTE'), ('😠', 'ENOJADO'), ('😨', 'ASUSTADO'), ('😮', 'SORPRENDIDO')], 3)
    h = ''
    for i, (e, w) in enumerate(caras):
        x = 4 + i * 231
        h += caja(x, 4, 222, 288, 12) + dibujo_svg(e, x + 66, 12, 90) + txt(x + 111, 128, w, 17) + caja(x + 12, 142, 198, 140, 8, True)
    return Act('len-como-se-siente', 'dibujar', L.M('Pintá y dibujá.'), 'en cada columna dibuja un momento del cuento en que alguien se sintió así.', svg(690, 296, h))

@recurso('len-titeres-del-cuento', LEN, (1, 2), 'armar-titeres', 2)
def titeres(L):
    if not es(L, CUENTO + r'|diálogo|dice'): return None
    h = ''
    for i in range(4):
        x = 10 + i * 172
        h += f'<path d="M{x} 270 V90 C{x} -20 {x+150} -20 {x+150} 90 V270 Z" fill="none" stroke="#111" stroke-width="2" stroke-dasharray="8 6"/>'
        h += circ(x + 75, 92, 54) + renglon(x + 20, 196, x + 130) + linea(x, 222, x + 150, 222, 1.5, '#999', 'stroke-dasharray="3 5"') + txt(x + 75, 252, 'PEGÁ', 12, True, 400)
    return Act('len-titeres-del-cuento', 'recortar', L.M('Hacé los títeres.'), 'que dibuje un personaje en cada uno, escriba su nombre, recorte y los pegue en un palito. Después cuenten el cuento.', svg(690, 276, h))

ORACIONES = [('EL SOL BRILLA.', '☀️'), ('EL GATO DUERME.', '🐱'), ('LA VACA COME.', '🐮'), ('EL PEZ NADA.', '🐟'), ('LA NENA LEE.', '📖'),
             ('EL TREN PASA.', '🚂'), ('LA FLOR CRECE.', '🌸'), ('EL PATO CAMINA.', '🦆'), ('MI CASA ES ROJA.', '🏠'), ('EL AUTO CORRE.', '🚗')]
def oraciones_de_la_leccion(L):
    out = []
    crudo = []
    for a in L.A:
        o = a.get('o')
        if isinstance(o, list): crudo += o
        elif isinstance(o, dict): crudo += o.get('elementos', [])
        crudo += re.findall(r'«([^»]+)»|LA ORACIÓN (?:ES:?)?\s*([^.]+\.)', a['p'])
    for s in crudo:
        s = plano_txt(s if isinstance(s, str) else ''.join(s)).upper()
        if s.endswith('.') and 3 <= len(s.split()) <= 4 and re.match(r'^(EL|LA|LOS|LAS|MI|UN|UNA|SOFI|TOMI|ANA|PAPÁ|MAMÁ) ', s): out.append(s)
    return list(dict.fromkeys(out))

def es_oracion(L): return es(L, r'oraci|palabras de|palabras del|leer oraciones|separar')

@recurso('len-tren-de-palabras', LEN, (1, 2), 'armar-oracion', 3)
def tren(L):
    if not es_oracion(L): return None
    ors = oraciones_de_la_leccion(L) + [o for o, _ in L.alguna(ORACIONES, 6)]
    sel = [o for o in ors if len(o.split()) == 3][:2]
    h, y, fichas = '', 4, []
    for o in sel:
        h += dibujo_svg('🚂', 8, y, 74)
        for i in range(3):
            x = 100 + i * 190; h += caja(x, y + 6, 176, 52, 6) + circ(x + 36, y + 68, 11) + circ(x + 140, y + 68, 11) + linea(x - 14, y + 40, x, y + 40, 4)
        y += 96; fichas.append(o.split())
    h += linea(0, y, 690, y, 2, '#111', 'stroke-dasharray="8 7"'); y += 14
    for ps in fichas:
        for i, p in enumerate(desordenar(L, ps)):
            h += caja(100 + i * 190, y, 176, 52, 0, True, 1.8) + texto_fit(188 + i * 190, y + 35, p, 160, 24)
        y += 62
    return Act('len-tren-de-palabras', 'recortar', L.M('Armá el tren.'), 'imprima a una sola cara. Oraciones: ' + ' '.join(o.capitalize() for o in sel), svg(690, y, h))

@recurso('len-una-bolita-por-palabra', LEN, (1, 2), 'segmentar', 3)
def bolitas(L):
    if not es_oracion(L): return None
    ors = (oraciones_de_la_leccion(L) + [o for o, _ in L.alguna(ORACIONES, 6)])[:4]
    h = ''
    for i, o in enumerate(ors):
        y = 4 + i * 82
        h += txt(20, y + 28, o, 24, False, 700, 'start') + ''.join(circ(38 + j * 52, y + 56, 17) for j in range(6)) + linea(0, y + 80, 690, y + 80, 1, '#bbb')
    return Act('len-una-bolita-por-palabra', 'pintar', L.M('Una bolita por palabra.'), 'lean despacio señalando cada palabra y pinte una bolita por cada una.', svg(690, len(ors) * 82 + 6, h))

@recurso('len-dibuja-lo-que-dice', LEN, (1, 2), 'comprender', 3)
def dibuja_oracion(L):
    if not es_oracion(L) and not es(L, r'leer'): return None
    ors = (oraciones_de_la_leccion(L) + [o for o, _ in L.alguna(ORACIONES, 6)])
    ors = L.alguna(ors, 4) if L.grado == 2 else [o for o in ors if len(o.split()) <= 3][:4]
    h = ''
    for i, o in enumerate(ors[:4]):
        x, y = 4 + (i % 2) * 346, 4 + (i // 2) * 168
        h += caja(x, y, 336, 160, 10) + texto_fit(x + 168, y + 30, o, 310, 20) + linea(x, y + 44, x + 336, y + 44, 1.5)
    return Act('len-dibuja-lo-que-dice', 'dibujar', L.M('Leé y dibujá.'), 'que lea solo; si se traba, ayude sílaba por sílaba.', svg(690, 336, h))

@recurso('len-lista-de-compras', LEN, (1, 2), 'listar', 3)
def lista(L):
    if not es(L, r'\blista'): return None
    cosas = L.alguna([('🍎', 'MANZANA'), ('🥛', 'LECHE'), ('🧀', 'QUESO'), ('🍞', 'PAN'), ('🥚', 'HUEVO'), ('🥕', 'ZANAHORIA'), ('🍇', 'UVA')], 4)
    h = caja(190, 4, 310, 330, 6) + txt(345, 38, 'MI LISTA', 22) + linea(190, 54, 500, 54, 2)
    for i, (e, w) in enumerate(cosas):
        y = 70 + i * 64; h += dibujo_svg(e, 206, y, 50) + (trazar(w, 268, y + 8, .36, 27) if L.grado == 1 else renglon(270, y + 44, 484))
    return Act('len-lista-de-compras', 'escribir', L.M('Escribí la lista.'), 'nombren cada dibujo: ' + ', '.join(w.lower() for _, w in cosas) + '. Una cosa por renglón.', svg(690, 340, h))

@recurso('len-que-va-en-la-mochila', LEN, (1, 2), 'seleccionar', 3)
def mochila(L):
    if not es(L, r'\blista|útiles'): return None
    si = ['✏️', '📖', '✂️', '📏', '🖍️']; no = ['🍳', '🛁', '⚽', '🛏️']
    its = L.alguna(si, 4) + L.alguna(no, 3); L.rng.shuffle(its)
    h = ''.join(dibujo_svg(e, 12 + i * 97, 8, 76) for i, e in enumerate(its))
    h += dibujo_svg('🎒', 30, 130, 150) + caja(220, 108, 460, 200, 10) + txt(450, 136, 'MI MOCHILA', 17) + ''.join(renglon(240, 180 + i * 38, 660) for i in range(4))
    return Act('len-que-va-en-la-mochila', 'encerrar', L.M('Encerrá y anotá.'), 'que encierre lo que va en la mochila de la escuela y arme la lista.', svg(690, 314, h))

@recurso('len-versos-y-pausas', LEN, (1, 2), 'recitar', 3)
def versos(L):
    if not es(L, r'poema|verso|pausa|poesía'): return None
    vs = ['SALE EL SOL,', 'CANTA EL CARACOL.', 'LA LUNA SE VA,', 'EL DÍA YA ESTÁ.']
    h = ''
    for i, s in enumerate(vs):
        y = 12 + i * 52 + (18 if i > 1 else 0)
        h += txt(30, y + 28, s, 25, False, 700, 'start') + circ(380, y + 20, 18)
    h += caja(420, 8, 266, 230, 12, True)
    return Act('len-versos-y-pausas', 'pintar', L.M('Pintá cada pausa.'), 'lean el poema en voz alta. Al final de cada verso hagan una pausa y pinte el círculo. Después dibuje el poema.', svg(690, 250, h))

@recurso('len-la-ensenanza', LEN, (1, 2), 'valorar', 3)
def ensenanza(L):
    if not es(L, r'moraleja|enseñ|fábula'): return None
    h = v(0, 336, 260, 'ASÍ SÍ') + v(0, 336, 260, 'ASÍ NO', 350)
    h += dibujo_svg('🙂', 20, 8, 28) + dibujo_svg('🙁', 366, 8, 28)
    extra = '' if L.grado == 1 else '<p class="pregunta">LA ENSEÑANZA ES…</p><div class="renglon" style="height:10mm"></div>'
    return Act('len-la-ensenanza', 'dibujar', L.M('Dibujá la enseñanza.'), 'conversen qué enseña la fábula. En una columna alguien que lo cumple y en la otra alguien que no.', svg(690, 268, h) + extra)

def pares_dibujo(L, lista, n): return L.alguna([x for x in lista if archivo(x[0])], n)

@recurso('len-uno-y-muchos', LEN, (1,), 'transformar', 3)
def uno_muchos(L):
    if L.grado != 2 or not es(L, r'singular|plural|concord|uno solo|muchos'): return None
    its = pares_dibujo(L, [('🐱', 'EL GATO', 'LOS'), ('🌸', 'LA FLOR', 'LAS'), ('🐟', 'EL PEZ', 'LOS'), ('🏠', 'LA CASA', 'LAS'), ('🚗', 'EL AUTO', 'LOS'), ('🍎', 'LA MANZANA', 'LAS')], 4)
    h = ''
    for i, (e, uno, art) in enumerate(its):
        y = 4 + i * 82
        h += dibujo_svg(e, 6, y + 6, 56) + txt(70, y + 46, uno, 19, False, 700, 'start') + txt(250, y + 46, '→', 30)
        h += ''.join(dibujo_svg(e, 278 + j * 46, y + 14, 44) for j in range(3)) + txt(430, y + 46, art, 19, False, 700, 'start') + renglon(478, y + 52, 684) + linea(0, y + 78, 690, y + 78, 1, '#bbb')
    return Act('len-uno-y-muchos', 'escribir', 'Uno y muchos.', 'que lea la primera columna y escriba cómo se dice cuando hay varios.', svg(690, 336, h))

@recurso('len-propios-y-comunes', LEN, (1,), 'distinguir', 3)
def propios(L):
    if L.grado != 2 or not es(L, r'sustantivo|propio|común|comunes'): return None
    ps = L.alguna(['sofi', 'tomi', 'pancho', 'córdoba', 'ana', 'salta'], 4); cs = L.alguna(['perro', 'ciudad', 'nena', 'gato', 'pelota', 'casa'], 4)
    its = ps + cs; L.rng.shuffle(its)
    h = ''
    for i, w in enumerate(its):
        x, y = 8 + (i % 4) * 172, 4 + (i // 4) * 66; h += caja(x, y, 160, 54, 27) + txt(x + 80, y + 35, w, 21)
    h += txt(20, 168, 'Escribí los nombres propios con mayúscula:', 15, False, 700, 'start') + ''.join(renglon(20 + (i % 2) * 340, 214 + (i // 2) * 46, 330 + (i % 2) * 340) for i in range(4))
    return Act('len-propios-y-comunes', 'encerrar', 'Encerrá los nombres propios.', 'están todos en minúscula a propósito: que encuentre los que nombran a uno solo.', svg(690, 270, h))

@recurso('len-como-es', LEN, (1,), 'describir', 3)
def como_es(L):
    if L.grado != 2 or not es(L, r'adjetivo|describ|cómo es|cómo se viste'): return None
    its = pares_dibujo(L, [('🐘', ['grande', 'chico', 'pesado', 'finito']), ('🌵', ['pinchudo', 'suave', 'verde', 'mojado']), ('🍦', ['frío', 'caliente', 'dulce', 'salado']),
                           ('🐢', ['lenta', 'veloz', 'dura', 'blanda']), ('☀️', ['brillante', 'oscuro', 'redondo', 'cuadrado'])], 3)
    h = ''
    for i, (e, adj) in enumerate(its):
        y = 4 + i * 112
        h += dibujo_svg(e, 8, y + 8, 78) + ''.join(caja(104 + j * 146, y + 6, 136, 42, 21) + txt(172 + j * 146, y + 34, a, 17) for j, a in enumerate(desordenar(L, adj))) + txt(108, y + 86, 'Es', 18, False, 700, 'start') + renglon(142, y + 90, 682)
    return Act('len-como-es', 'encerrar', 'Encerrá cómo es.', 'encierra las palabras que van con el dibujo y escribe una oración corta.', svg(690, 340, h))

def completar(L, nombre, orden, adulto, items, opciones=None):
    h = ''
    for i, (e, w) in enumerate(items):
        x, y = 4 + (i % 2) * 346, 4 + (i // 2) * 100
        h += caja(x, y, 336, 92, 10) + dibujo_svg(e, x + 10, y + 12, 68) + txt(x + 96, y + 58, w, 28, False, 700, 'start')
    alto = ((len(items) + 1) // 2) * 100 + 4
    return Act(nombre, 'escribir', orden, adulto, svg(690, alto, h))

@recurso('len-completar-mp-mb', LEN, (1,), 'ortografia', 3)
def mp_mb(L):
    if L.grado != 2 or not es(L, r'\bmp\b|\bmb\b|antes de p|antes de b'): return None
    its = L.alguna([('⛺', 'CA_PAMENTO'), ('🥁', 'TA_BOR'), ('💡', 'LÁ_PARA'), ('🚒', 'BO_BERO'), ('🔔', 'CA_PANA'), ('🎩', 'SO_BRERO'), ('🌂', 'SO_BRILLA')], 6)
    return completar(L, 'len-completar-mp-mb', 'Completá con M.', 'que lea la palabra entera después de completarla y mire qué letra viene después de la M.', its)

@recurso('len-completar-que-qui-gue-gui', LEN, (1,), 'ortografia', 3)
def qq(L):
    if L.grado != 2 or not es(L, r'\bque\b.*\bqui\b|\bgue\b|\bgui\b|que y qui'): return None
    if es(L, r'\bgue\b|\bgui\b|ga, go'):
        its, orden = [('🎸', '_ _ _TARRA'), ('🧸', 'JU_ _ _TE'), ('🦅', 'ÁGUI_ _'), ('🍲', '_ _ _SO')], 'Completá con GUI o GUE.'
        its = [('🎸', '___TARRA'), ('🧸', 'JU___TE'), ('🍲', '___SO'), ('🔥', 'HO___RA')]
    else:
        its, orden = [('🧀', '___SO'), ('🦟', 'MOS___TO'), ('📦', 'PA___TE'), ('🏰', 'PAR___'), ('🎂', '___QUE'), ('✂️', 'MÁ___NA')][:4], 'Completá con QUE o QUI.'
    return completar(L, 'len-completar-que-qui-gue-gui', orden, 'nombren el dibujo antes de completar.', its)

@recurso('len-dictado-con-control', LEN, (1, 2), 'dictado', 3)
def dictado(L):
    if not es(L, r'dictado|ortograf|\bmp\b|\bmb\b|que y qui|\bgue\b|escuchar con'): return None
    if L.grado == 1: return None
    ws = vocab(L, 12)
    if es(L, r'\bmp\b|\bmb\b|antes de p|dictado'): banco = ['campo', 'bombero', 'tambor', 'trompa', 'sombra', 'lámpara']
    elif es(L, r'\bgue\b|\bgui\b'): banco = ['manguera', 'guitarra', 'guiso', 'juguete', 'águila']
    elif es(L, r'que|qui'): banco = ['queso', 'mosquito', 'máquina', 'paquete', 'esquina']
    else: banco = [w.lower() for w in ws]
    if len(banco) < 3: return None
    h = ''.join(f'{txt(24, 40 + i * 58, i + 1, 20)}{renglon(50, 46 + i * 58, 580)}{circ(630, 32 + i * 58, 18)}' for i in range(5))
    return Act('len-dictado-con-control', 'escribir', 'Dictado y control.', 'dicte despacio: ' + ', '.join(banco[:5]) + '. Después revisen juntos y pinte el círculo de cada una que quedó bien.', svg(690, 300, h))

PARTES = ['LUGAR Y FECHA', 'SALUDO', 'MENSAJE', 'DESPEDIDA', 'FIRMA']
@recurso('len-armar-la-carta', LEN, (1,), 'armar-carta', 3)
def armar_carta(L):
    if L.grado != 2 or not es(L, r'\bcarta|mensaje'): return None
    h = caja(120, 4, 450, 304, 6)
    for x, y, w, hh in [(330, 20, 220, 40), (140, 70, 220, 40), (140, 122, 410, 70), (330, 204, 220, 40), (330, 254, 220, 40)]: h += caja(x, y, w, hh, 4, True, 1.6)
    h += linea(0, 322, 690, 322, 2, '#111', 'stroke-dasharray="8 7"')
    trozos = [('Salta, 3 de mayo', 0), ('Querido Tomi:', 1), ('Te invito a jugar.', 2), ('Un abrazo,', 3), ('Sofi', 4)]
    for i, (t, _) in enumerate(desordenar(L, trozos)):
        x, y = 8 + (i % 3) * 229, 336 + (i // 3) * 52; h += caja(x, y, 220, 44, 0, True, 1.8) + texto_fit(x + 110, y + 29, t, 205, 18)
    return Act('len-armar-la-carta', 'recortar', 'Armá la carta.', 'después nombren las partes: ' + ', '.join(p.lower() for p in PARTES) + '.', svg(690, 444, h))

@recurso('len-mi-carta', LEN, (1,), 'escribir-carta', 3)
def mi_carta(L):
    if L.grado != 2 or not es(L, r'\bcarta|mensaje'): return None
    h = caja(40, 4, 610, 300, 6) + renglon(390, 40, 630) + txt(70, 82, 'Hola,', 19, False, 700, 'start') + renglon(130, 86, 420)
    h += ''.join(renglon(70, 130 + i * 40, 620) for i in range(3)) + txt(500, 250, 'Chau,', 19, False, 700, 'start') + renglon(430, 288, 630) + dibujo_svg('✉️', 70, 226, 66)
    return Act('len-mi-carta', 'escribir', 'Escribí tu carta.', 'elige a quién escribirle. Con una o dos oraciones cortas alcanza.', svg(690, 310, h))

@recurso('len-ficha-del-animal', LEN, (1,), 'informar', 3)
def ficha_animal(L):
    if L.grado != 2 or not es(L, r'ficha|informa|yaguareté|dato|animal'): return None
    h = caja(4, 4, 320, 290, 14, True) + txt(164, 28, 'DIBUJO', 13, True, 400)
    for i, t in enumerate(['SE LLAMA', 'VIVE EN', 'COME', 'TIENE']):
        y = 20 + i * 72; h += txt(350, y + 12, t, 17, False, 700, 'start') + renglon(350, y + 50, 680)
    return Act('len-ficha-del-animal', 'escribir', 'Armá la ficha del animal.', 'elige un animal. En cada renglón alcanza con una o dos palabras.', svg(690, 300, h))

@recurso('len-pinta-lo-importante', LEN, (1,), 'seleccionar', 3)
def importante(L):
    if L.grado != 2 or not es(L, r'subray|importante|clave|datos|ficha|informa'): return None
    fr = ['El yaguareté vive en la selva.', 'Es un felino grande.', 'Tiene manchas negras.', 'Come carne.', 'Sabe nadar muy bien.']
    h = ''.join(txt(20, 36 + i * 44, s, 22, False, 400, 'start') for i, s in enumerate(fr))
    h += txt(20, 280, 'Anotá 3 palabras clave:', 16, False, 700, 'start') + ''.join(renglon(20 + i * 230, 330, 215 + i * 230) for i in range(3))
    return Act('len-pinta-lo-importante', 'pintar', 'Pintá lo más importante.', 'en cada oración pinta solo la palabra o las dos palabras que no pueden faltar.', svg(690, 340, h))
