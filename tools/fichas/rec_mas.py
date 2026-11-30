"""Más variedad para las materias cuyas lecciones traen sobre todo preguntas y vocabulario."""
from base import *
from registro import recurso
from datos import sin_marcas, EMO
from rec_generales import T, corto, lineas, con_pic, palabras_glos
from rec_areas import marco, dos, tabla, preg, va, conceptos
import letras

TEMATICAS = ['naturales', 'sociales', 'ingles']
CS = ['naturales', 'sociales']

def preguntas(L, maxp=60, maxr=18):
    """Preguntas de la lección con una respuesta corta y que se entienden sin ver las opciones."""
    out = []
    for a in L.acts('multiple_choice'):
        r = str(a['r'].get('correcta', ''))
        p = sin_marcas(a['p'])
        if r and p.endswith('?') and 'CUÁL DE' not in p.upper() and len(p) <= maxp and len(sin_marcas(r)) <= maxr: out.append((a['p'], r))
    return out

@recurso('unir-pregunta-y-respuesta', TEMATICAS, (1, 2), 'unir', 2)
def unir_pr(L):
    qs = []; vistas = set()
    for p, r in L.alguna(preguntas(L, 44 if L.ciclo == 1 else 90, 18 if L.ciclo == 1 else 40), 20):
        if r not in vistas: vistas.add(r); qs.append((p, r))
    qs = qs[:3]
    if len(qs) < 3: return None
    der = [r for _, r in qs]
    while der == [r for _, r in qs]: L.rng.shuffle(der)
    h = ''.join(f'<div class="fu"><div class="a">{con_pic(L, p)}<i></i></div><div class="z"><i></i>{con_pic(L, d)}</div></div>' for (p, _), d in zip(qs, der))
    return Act('unir-pregunta-y-respuesta', 'unir', L.M('Uní con su respuesta.'), 'lea cada pregunta en voz alta.', f'<div class="unir">{h}</div>')

@recurso('recortar-la-respuesta', TEMATICAS, (1,), 'recortar', 2)
def pegar_resp(L):
    qs = []; vistas = set()
    for p, r in L.alguna(preguntas(L, 46, 16), 20):
        if r not in vistas: vistas.add(r); qs.append((p, r))
    qs = qs[:3]
    if len(qs) < 2: return None
    h = ''.join(f'<div class="preg fila2"><p>{con_pic(L, p, 9)}</p><div><span class="caja" style="width:44mm;height:18mm"></span></div></div>' for p, _ in qs)
    rs = L.alguna([r for _, r in qs], 3)
    h += '<div class="corte">' + ''.join(f'<span>{con_pic(L, r, 10)}</span>' for r in rs) + '</div>'
    return Act('recortar-la-respuesta', 'recortar', L.M('Recortá y pegá.'), 'imprima a una sola cara. Lea cada pregunta; que pegue la respuesta al lado.', h)

@recurso('dibujar-la-respuesta', TEMATICAS, (1,), 'dibujar', 2)
def dib_resp(L):
    qs = L.alguna(preguntas(L, 52, 40), 2)
    if len(qs) < 2: return None
    h = '<div class="dos">' + ''.join(f'<div class="marco"><b class="tit">{T(L, p)}</b><div class="dib" style="height:52mm"></div></div>' for p, _ in qs) + '</div>'
    return Act('dibujar-la-respuesta', 'dibujar', L.M('Contestá con un dibujo.'), 'lea la pregunta y conversen antes de dibujar.', h)

@recurso('repasar-la-respuesta', TEMATICAS, (1,), 'trazar', 2)
def traza_resp(L):
    qs = [(p, sin_marcas(r).upper().strip('.')) for p, r in preguntas(L, 60, 12)]
    qs = [(p, r) for p, r in qs if letras.se_puede(r) and len(r) >= 3]
    qs = L.alguna(qs, 2)
    if not qs: return None
    h = ''
    for p, r in qs:
        g = linea(0, 4, 690, 4, 1, '#999') + linea(0, 52, 690, 52, 1, '#999'); x = 8
        for _ in range(2):
            if x + len(r) * 30 > 686: break
            for c in r:
                if c != ' ': g += letras.glifo(c, x, 9, .42, False, punto=False)
                x += 30
            x += 34
        h += f'<p class="pregunta">{T(L, p)}</p>' + svg(690, 58, g)
    return Act('repasar-la-respuesta', 'escribir', L.M('Repasá la respuesta.'), 'lea la pregunta; después de repasar, que lea la respuesta señalando.', h)

@recurso('mapa-de-ideas', CS, (1, 2), 'organizar', 2)
def mapa_ideas(L):
    centro = (L.glos[0][0] if L.glos else L.titulo)
    ramas = '<div class="rama"></div>' * 4
    h = f'<div class="mapa3"><div class="rama"></div><div class="rama"></div><div class="rama"></div><div class="rama"></div><div class="centro">{esc(L.M(centro))}</div><div class="rama"></div></div>'
    ad = 'en cada óvalo, un dibujo o una palabra de algo que tenga que ver con la del centro.' if L.ciclo == 1 else 'en cada óvalo una idea relacionada; después que una dos con una flecha y explique por qué.'
    return Act('mapa-de-ideas', 'dibujar', L.M('Completá la rueda de ideas.'), ad, h)

@recurso('mini-libro', CS, (1,), 'armar', 1)
def mini_libro(L):
    vs = (L.V.get('vas_a_ver') or [])[:3]
    if len(vs) < 3: return None
    h = f'<div class="libro"><div>{esc(L.M("Mi librito: " + L.titulo.capitalize()))}</div>' + ''.join(f'<div>{T(L, v)}</div>' for v in vs) + '</div>'
    return Act('mini-libro', 'recortar', L.M('Dibujá, recortá y armá.'), 'que dibuje en cada página lo que dice el título; después recorten las cuatro y abróchenlas de un costado con ayuda.', h)

@recurso('nat-con-mis-sentidos', ['naturales'], (1, 2), 'registrar', 2)
def sentidos(L):
    if not va(L, 'sentido', 'material', 'animal', 'planta', 'cuerpo', 'aliment', 'agua', 'aire', 'suelo', 'tiempo', 'clima', 'ambiente', 'sonido', 'luz', 'objeto', 'ser'): return None
    h = '<table class="tabla sentidos">' + ''.join(f'<tr><th>{img(e, 13)}<br>{L.M(n)}</th><td></td></tr>' for e, n in (('👁️', 'Veo'), ('👂', 'Oigo'), ('✋', 'Toco'))) + '</table>'
    return Act('nat-con-mis-sentidos', 'dibujar', L.M('Observá con tus sentidos.'), 'elijan algo seguro relacionado con el tema (o un lugar) y que dibuje o escriba qué percibe. No probar nada.', h)

@recurso('nat-diario-de-tres-dias', ['naturales'], (1, 2), 'seguir', 3)
def diario(L):
    if not va(L, 'tiempo atmos', 'clima', 'viento', 'lluvia', 'nube', 'planta', 'semilla', 'crec', 'cambi', 'sombra', 'sol', 'luna', 'estacion', 'día'): return None
    h = '<div class="ltiempo">' + ''.join(f'<div><b>{L.M("Día")} {i}</b><div class="dib alta"></div><span></span></div>' for i in (1, 2, 3)) + '</div>'
    return Act('nat-diario-de-tres-dias', 'dibujar', L.M('Mirá tres días.'), 'observen lo mismo tres días seguidos (nunca mirar el sol de frente) y que registre qué cambió.', h)

@recurso('soc-dos-lugares', ['sociales'], (1, 2), 'contrastar', 3)
def dos_lugares(L):
    for a, b, ws in (('El campo', 'La ciudad', ('campo', 'ciudad', 'paisaje', 'rural', 'urban', 'barrio')), ('Mi casa', 'La escuela', ('escuela', 'familia', 'norma', 'convivencia')), ('Mi lugar', 'Otro lugar', ('lugar', 'provincia', 'región', 'país', 'pueblo', 'costumbre', 'fiesta', 'cultura'))):
        if va(L, *ws):
            h = dos(marco(L.M(a), 58, 1), marco(L.M(b), 58, 1))
            if L.ciclo == 2: h += preg(L, 'Una diferencia y a qué se debe:', 3)
            return Act('soc-dos-lugares', 'dibujar', L.M('Dibujá los dos lugares.'), 'que muestre en cada uno algo que estudiaron en la lección.', h)

@recurso('soc-inventar-un-cartel', ['sociales', 'ciudadana'], (1, 2), 'inventar', 2)
def cartel(L):
    if not va(L, 'norma', 'derecho', 'cuid', 'seguridad', 'convivencia', 'calle', 'tránsito', 'escuela', 'consum', 'servicio', 'ambiente', 'respeto', 'acuerdo'): return None
    h = '<div class="cartel"><div></div><div></div></div>' + '<div class="renglon" style="height:15mm"></div>' * 2
    return Act('soc-inventar-un-cartel', 'dibujar', L.M('Inventá un cartel.'), 'dos carteles sobre el tema, que se entiendan casi sin palabras; abajo, qué quiere decir cada uno.', h)

@recurso('juego-de-preguntas', TEMATICAS + ['lengua', 'ciudadana', 'tecnologia'], (1, 2), 'jugar', 1)
def juego(L):
    qs = [p for p, _ in preguntas(L, 70 if L.ciclo == 1 else 120, 60)]
    if len(qs) < 4: return None
    h = '<div class="cartas">' + ''.join(f'<span>{T(L, p)}</span>' for p in L.alguna(qs, 6)) + '</div>'
    return Act('juego-de-preguntas', 'recortar', L.M('Recortá y jugá.'), 'tarjetas boca abajo: por turnos sacan una, la leen y contestan. Quien contesta bien se la queda.', h)
