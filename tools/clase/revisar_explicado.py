# -*- coding: utf-8 -*-
"""AYUDA PARCIAL de la regla de Gabriel (30/11/2026): en las clases de MATEMÁTICA, cuando se explica algo se detalla el proceso (ver GUIA.md).
Este programa NO controla esa regla completa.
Este control revisa, escena por escena (voz + pantalla), dos casos que se repitieron:
  1) un MCD o MCM con su resultado, sin mostrar cómo se llega (descomposición, divisores o múltiplos);
  2) una fracción que se transforma en otra equivalente (8/12 -> 2/3) sin decir por cuánto se divide o se multiplica.
NO detecta cualquier número sin explicar: lo demás se revisa leyendo la clase (ver GUIA.md).
Uso: python tools/clase/revisar_explicado.py slug [slug ...]"""
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
# escenas que no enseñan un paso nuevo: gancho/reto (adelantan), errores y resumen (repasan)
SALTEAR = {'gancho', 'reto', 'noticia', 'historia', 'chat', 'errores', 'corrige', 'resumen', 'portada', 'frase', 'consejo'}
MCX = re.compile(r'\b(MCD|MCM)\b[^|]{0,60}?(?:\bes\b|\bda\b|=|:)\s*\*?\s*\d', re.I)
COMO_MCX = re.compile(r'[²³⁴⁵]|al cuadrado|al cubo|a la (cuarta|quinta)|divisores|múltiplos|descomp|comunes con|\bdivide\b|\d+ = \d+ × \d+|\bes \d+ por \d+|(?<!común )múltiplo (de|que)|múltiplos (de|comunes)|(\d+, ){2,}\d+', re.I)
FRAC = re.compile(r'(?<![\d/.,])(\d+)/(\d+)(?![\d/])')
COMO_FRAC = re.compile(r'[÷×]|dividi|dividí|dividido|divid[íi]s|multiplic|amplific|\bpor \*?\d|\bveces\b', re.I)

def textos(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ('t', 'color', 'emoji', 'icono', 'marca'): yield from textos(v)
    elif isinstance(x, list):
        for v in x: yield from textos(v)

def revisar(slug):
    L = json.load(open(os.path.join(AQUI, 'lecciones', slug + '.json'), encoding='utf-8'))
    if 'matem' not in (L.get('materia') or '').lower(): return []
    out = []
    for k, e in enumerate(L['escenas']):
        if e.get('t') in SALTEAR: continue
        voz = ' | '.join(str(v) for v in e.get('voz', []))
        todo = voz + ' | ' + ' | '.join(textos({a: b for a, b in e.items() if a != 'voz'}))
        if MCX.search(todo) and not COMO_MCX.search(todo):
            out.append(f'{slug}: escena {k} «{e["t"]}» da un MCD/MCM sin mostrar cómo se obtiene')
        if e.get('t') in ('pregunta', 'quiz4', 'recta', 'definicion'): continue  # la recta muestra la igualdad dibujada
        fr = {(int(a), int(b)) for a, b in FRAC.findall(todo) if int(b)}
        par = next(((p, q) for p in sorted(fr) for q in sorted(fr) if p < q and p[0] and p[0] != p[1] and p[0] * q[1] == p[1] * q[0]), None)
        if par and not COMO_FRAC.search(todo):
            (a, b), (c, d) = par
            out.append(f'{slug}: escena {k} «{e["t"]}» pasa de {a}/{b} a {c}/{d} sin decir por cuánto se divide o se multiplica')
    return out

if __name__ == '__main__':
    err = [x for s in sys.argv[1:] if os.path.exists(os.path.join(AQUI, 'lecciones', s + '.json')) for x in revisar(s)]
    for x in err: print(x)
    print('explicado:', 'OK' if not err else f'{len(err)} escena(s) sin explicar'); sys.exit(1 if err else 0)
