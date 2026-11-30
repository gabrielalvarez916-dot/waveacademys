"""Recursos de Inglés: pocas palabras, muy repetidas, con dibujo cuando hay."""
import re
from base import *
from registro import recurso
from datos import sin_marcas, EMO
from rec_generales import T, corto, lineas, palabras_glos, plano
import letras

IN = ['ingles']
NUM = {'ONE':1,'TWO':2,'THREE':3,'FOUR':4,'FIVE':5,'SIX':6,'SEVEN':7,'EIGHT':8,'NINE':9,'TEN':10}
COLORES = ['RED','BLUE','GREEN','YELLOW','ORANGE','PINK','PURPLE','BROWN','BLACK','WHITE','GREY']
VOCAB = {'CAT':'🐱','DOG':'🐶','FISH':'🐟','BIRD':'🐦','DUCK':'🦆','APPLE':'🍎','BALL':'⚽','CAR':'🚗','HOUSE':'🏠','SUN':'☀️','MOON':'🌙','STAR':'⭐','TREE':'🌳','FLOWER':'🌸','BOOK':'📖','PENCIL':'✏️','CHAIR':'🪑','COW':'🐮','PIG':'🐷','LION':'🦁','FROG':'🐸','HORSE':'🐴','EGG':'🥚','BREAD':'🍞','CHEESE':'🧀','MILK':'🥛','CAKE':'🎂','HAND':'✋','EYE':'👁️','NOSE':'👃','EAR':'👂','MOUTH':'👄','HEART':'❤️','BED':'🛏️','SHOE':'👟','HAT':'🎩','BALLOON':'🎈','ICE CREAM':'🍦','TURTLE':'🐢','BUTTERFLY':'🦋'}
def frases(L):
    import json
    t = json.dumps([L.A, L.V.get('glosario'), L.V.get('leccion'), L.V.get('carpeta')], ensure_ascii=False).upper()
    return t
def vocab_leccion(L):
    t = frases(L); return [(w, e) for w, e in VOCAB.items() if re.search(rf'\b{w}S?\b', t) and archivo(e)]
def numeros(L):
    t = (L.objetivo + ' ' + ' '.join(w for w, _ in L.glos) + ' ' + L.titulo).upper()
    return [w for w in NUM if re.search(rf'\b{w}\b', t)] or ([w for w in NUM][:5] if 'número' in L.texto or 'contar' in L.texto else [])
def colores(L):
    t = frases(L); return [c for c in COLORES if re.search(rf'\b{c}\b', t)]

@recurso('en-contar-y-unir', IN, (1, 2), 'unir', 3)
def contar_unir(L):
    ns = numeros(L)
    if len(ns) < 3: return None
    ns = L.alguna(ns, 4); der = ns[:]
    while der == ns: L.rng.shuffle(der)
    es = L.alguna([e for e in ['🍎','⭐','⚽','🌸','🐟','🎈'] if archivo(e)], 4); h = ''
    for i, w in enumerate(ns):
        y = i * 70; h += rect(4, y + 4, 400, 60) + ''.join(dibujo_svg(es[i], 12 + k * 38, y + 18, 32) for k in range(NUM[w])) + circ(420, y + 34, 6, '#111') + circ(550, y + 34, 6, '#111') + txt(570, y + 44, der[i], 28, ancla='start')
    h += linea(420, 34, 550, der.index(ns[0]) * 70 + 34, 5, '#999')
    return Act('en-contar-y-unir', 'unir', L.M('Contá y uní.'), 'cuenten en inglés señalando cada dibujo.', svg(690, 282, h))

@recurso('en-leer-y-pintar-cantidad', IN, (1,), 'pintar', 3)
def pintar_n(L):
    ns = numeros(L)
    if len(ns) < 3: return None
    e = '⭐'; h = ''
    for i, w in enumerate(L.alguna(ns, 3)):
        y = i * 64; h += txt(10, y + 40, w, 28, ancla='start')
        for k in range(10): h += circ(180 + k * 51, y + 32, 23, '#ccc' if i == 0 and k < NUM[w] else '#fff', 1.5) + dibujo_svg(e, 163 + k * 51, y + 15, 34)
    return Act('en-leer-y-pintar-cantidad', 'pintar', L.M('Leé y pintá.'), 'lean el número en inglés antes de pintar.', svg(690, 196, h))

@recurso('en-pintar-colores', IN, (1,), 'colorear', 3)
def pintar_col(L):
    cs = colores(L)
    if len(cs) < 3: return None
    es = L.alguna([e for e in ['🍎','⭐','⚽','🌸','🐟','🎈','🚗','🏠'] if archivo(e)], 6); h = ''
    sel = (L.alguna(cs, 6) * 2)[:6]
    for i, c in enumerate(sel):
        x, y = (i % 3) * 232, (i // 3) * 150; h += rect(x + 4, y + 4, 220, 140, 14) + dibujo_svg(es[i], x + 70, y + 12, 90) + txt(x + 114, y + 132, c, 26)
    return Act('en-pintar-colores', 'pintar', L.M('Leé y pintá.'), 'cada dibujo se pinta del color que dice en inglés.', svg(690, 300, h))

@recurso('en-dibujo-y-palabra', IN, (1, 2), 'unir', 3)
def dib_pal(L):
    v = L.alguna(vocab_leccion(L), 4)
    if len(v) < 3: return None
    ws = [w for w, _ in v]; mez = ws[:]
    while mez == ws: L.rng.shuffle(mez)
    n = len(v); X = lambda i: 345 // n + i * (690 // n); h = ''
    for i, (w, e) in enumerate(v): h += dibujo_svg(e, X(i) - 45, 0, 90) + circ(X(i), 104, 6, '#111')
    for i, w in enumerate(mez): h += circ(X(i), 184, 6, '#111') + txt(X(i), 222, w, 24)
    h += linea(X(0), 104, X(mez.index(ws[0])), 184, 5, '#999')
    return Act('en-dibujo-y-palabra', 'unir', L.M('Uní.'), 'digan cada palabra en inglés mirando el dibujo.', svg(690, 234, h))

@recurso('en-leer-y-dibujar', IN, (1, 2), 'dibujar', 2)
def leer_dib(L):
    v = L.alguna([w for w, _ in vocab_leccion(L)], 4); cs = colores(L); ns = numeros(L)
    items = []
    for i, w in enumerate(v):
        pref = (ns[(i + 1) % len(ns)] + ' ') if ns else ''
        col = (cs[i % len(cs)] + ' ') if cs else ''
        pl = w + ('S' if pref and NUM[pref.strip()] > 1 and w not in ('FISH',) else '')
        if pref or col: items.append((pref + col + pl).strip())
    if len(items) < 2: return None
    h = '<div class="dos">' + ''.join(f'<div class="marco"><b>{x}</b><div class="dib" style="height:38mm"></div></div>' for x in items[:4]) + '</div>'
    return Act('en-leer-y-dibujar', 'dibujar', L.M('Leé y dibujá.'), 'lean en inglés; que dibuje exactamente lo que dice.', h)

@recurso('en-repasar-palabras', IN, (1, 2), 'trazar', 2)
def rep_en(L):
    ps = [w for w, _ in palabras_glos(L, 9) if letras.se_puede(w)] or [w for w, _ in vocab_leccion(L) if ' ' not in w]
    ps = L.alguna(ps, 4)
    if len(ps) < 2: return None
    h = ''
    for w in ps:
        g = linea(0, 4, 690, 4, 1, '#999') + linea(0, 52, 690, 52, 1, '#999'); x = 6
        for modelo in (True, False, False):
            if x + len(w) * 30 > 686: break
            for c in w: g += letras.glifo(c, x, 9, .42, modelo, punto=False); x += 30
            x += 28
        h += svg(690, 62, g)
    return Act('en-repasar-palabras', 'escribir', L.M('Repasá en inglés.'), 'que diga la palabra en voz alta cada vez que la escribe.', h)

@recurso('en-letras-que-faltan', IN, (1, 2), 'completar', 2)
def faltan(L):
    ps = [w for w, _ in palabras_glos(L, 9)]
    if len(ps) < 3: return None
    ps = L.alguna(ps, 4); h = '<div class="banco">' + ''.join(f'<span>{w}</span>' for w in L.alguna(ps, 9)) + '</div><div class="cuentas">'
    for w in ps:
        idx = L.rng.sample(range(1, len(w)), max(1, len(w) // 3))
        h += '<div><b style="letter-spacing:3px">' + ''.join('_' if i in idx else c for i, c in enumerate(w)) + '</b><div class="renglon" style="height:11mm"></div></div>'
    return Act('en-letras-que-faltan', 'escribir', L.M('Completá y copiá.'), 'puede mirar el recuadro.', h + '</div>')

@recurso('en-dialogo-con-globos', IN, (1, 2), 'crear', 2)
def dialogo(L):
    if not any(w in L.texto for w in ('salud', 'presenta', 'hello', 'hola', 'pregunt', 'conversa', 'name', 'diálogo', 'how')): return None
    exp = [w for w, _ in L.glos][:4]
    h = '<div class="banco">' + ''.join(f'<span>{esc(w)}</span>' for w in exp) + '</div><div class="vinetas">' + ''.join(f'<div><div class="bocadillo"></div><div class="dib">{img(e, 24)}</div></div>' for e in ['🙂', '🙂']) + '</div>'
    return Act('en-dialogo-con-globos', 'escribir', L.M('Armá el diálogo.'), 'que complete los globos en inglés y después actúen la conversación.', h)

@recurso('en-sobre-mi', IN, (2,), 'producir', 1)
def sobre_mi(L):
    if not L.glos: return None
    h = '<p class="pregunta">Escribí en inglés sobre vos usando al menos dos de estas palabras:</p><div class="banco">' + ''.join(f'<span>{esc(w)}</span>' for w, _ in L.glos[:5]) + '</div><div class="marco"><div class="dib" style="height:40mm"></div></div>' + lineas(5)
    return Act('en-sobre-mi', 'dibujar', 'Mi ficha en inglés.', 'que dibuje y escriba oraciones cortas siguiendo los ejemplos de la lección.', h)
