# -*- coding: utf-8 -*-
"""Ayudas de las misiones de Bienestar (actividades, carpeta y guardado)."""
import json, os, random, sys
sys.path.insert(0, 'tools/interactiva'); from armar import *

def MC(p, o, c, e, n='analizar'): return {'t': 'multiple_choice', 'p': p, 'o': o, 'r': {'correcta': c}, 'e': e, 'n': n}
def TF(p, c, e, n='analizar'): return {'t': 'true_false', 'p': p, 'o': ['Verdadero', 'Falso'], 'r': {'correcta': c}, 'e': e, 'n': n}
def ORD(p, o, e, n='aplicar'): return {'t': 'ordering', 'p': p, 'o': list(o), 'r': {'orden': list(o)}, 'e': e, 'n': n}
def UNI(p, pares, e, n='analizar'): return {'t': 'matching', 'p': p, 'o': {'izquierda': [a for a, b in pares], 'derecha': [b for a, b in pares]}, 'r': {'pares': dict(pares)}, 'e': e, 'n': n}
def CLA(p, cats, el, e, n='analizar'): return {'t': 'classify', 'p': p, 'o': {'elementos': [a for a, b in el], 'categorias': cats}, 'r': {'categorias': dict(el)}, 'e': e, 'n': n}
def LIN(p, seg, tocar, e, n='error'): return {'t': 'tap_text', 'p': p, 'o': {'segmentos': seg, 'modo': 'lineas'}, 'r': {'tocar': tocar}, 'e': e, 'n': n}
def MS(p, o, cs, e, n='analizar'): return {'t': 'multi_select', 'p': p, 'o': o, 'r': {'correctas': cs}, 'e': e, 'n': n}
def SA(p, acepta, e, n='aplicar'): return {'t': 'short_answer', 'p': p, 'r': {'acepta': acepta}, 'e': e, 'n': n}
def KW(p, ayuda, grupos, minimo, e, n='analizar'): return {'t': 'keywords', 'p': p, 'o': {'ayuda': ayuda}, 'r': {'grupos': grupos, 'minimo': minimo}, 'e': e, 'n': n}
def KWIA(p, ref, e, n='analizar'): return {'t': 'keywords', 'p': p, 'o': {'ayuda': 'Escribí dos o tres oraciones.'}, 'r': ref, 'e': e, 'n': n}

_rng = random.Random(712)
def mezclar_pregunta(q):
    t = q['t']
    if t in ('multiple_choice', 'multi_select'): _rng.shuffle(q['o'])
    elif t == 'matching': _rng.shuffle(q['o']['derecha'])
    elif t == 'classify': _rng.shuffle(q['o']['elementos'])
    elif t == 'ordering':
        while True:
            _rng.shuffle(q['o'])
            if q['o'] != q['r']['orden']: break

SUBJECT = 'abc73c18-d4fd-42ce-86b4-593f1a0fd4f1'
def armar_mision(num, titulo_examen, L, A, E, CAR):
    ruta = f'contenido/bienestar-1/mision-{num}/mision-{num}.json'
    json.dump({'subject_id': SUBJECT, 'tema': num, 'practica': 'Actividades generales', 'examen_titulo': titulo_examen, 'niveles': {k: {} for k in '1234'}, 'act': {}, 'examen': []}, open(ruta, 'w'), ensure_ascii=False)
    def aj(M):
        for g in A.values():
            for q in g: mezclar_pregunta(q)
        for _, q in E: mezclar_pregunta(q)
        M['act'] = A; M['examen'] = E
        for k in '1234':
            N = M['niveles'][k]; car = CAR[k]
            N['carpeta'] = [c for c, s in car]; N['soluciones'] = {'carpeta': [s for c, s in car]}
            N['carpeta_nivel'] = ['aplicar', 'analizar', 'aplicar', 'analizar']
    return guardar(ruta, L, ajustes=aj)
