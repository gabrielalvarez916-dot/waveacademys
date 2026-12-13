# -*- coding: utf-8 -*-
"""Controla que cada escena tenga exactamente las frases de voz que su plantilla necesita (si no, la imagen y la voz se desfasan:
por ejemplo un círculo de 6 colores con frases para 4). Uso: python tools/clase/revisar_pasos.py [slug ...]  (sin argumentos: todas)"""
import json, glob, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
N = {'gancho': lambda d: 3, 'historia': lambda d: len(d['lineas']) + 1, 'chat': lambda d: len(d['mensajes']) + 1, 'noticia': lambda d: 3, 'reto': lambda d: 3,
     'portada': lambda d: 1, 'definicion': lambda d: 2, 'dato': lambda d: 2, 'frase': lambda d: 1, 'consejo': lambda d: 1, 'errores': lambda d: 1 + len(d['items']),
     'pregunta': lambda d: 3, 'resumen': lambda d: 2 + len(d['items']), 'comparar': lambda d: 4 if d.get('def') else 3, 'antesdespues': lambda d: 2,
     'clasificar': lambda d: 1 + len(d['cajas']), 'tabla': lambda d: 1 + len(d['filas']), 'venn': lambda d: 4, 'balanza': lambda d: 3, 'matriz': lambda d: 1 + len(d['celdas']),
     'pasos': lambda d: 1 + len(d['items']), 'ciclo': lambda d: 1 + len(d['items']), 'flujo': lambda d: len(d['items']), 'causas': lambda d: 1 + len(d['items']),
     'linea': lambda d: len(d['eventos']), 'barras': lambda d: 1 + len(d['items']), 'torta': lambda d: 1 + len(d['items']), 'zoom': lambda d: len(d['niveles']),
     'bloques': lambda d: 1 + len(d['items']), 'dialogo': lambda d: len(d['lineas']), 'vocab': lambda d: len(d['items']), 'texto': lambda d: 1 + len(d['marcas']),
     'partes': lambda d: 1 + len(d['partes']), 'orden': lambda d: 3, 'corrige': lambda d: 1 + len(d['cambios']), 'silabas': lambda d: 3, 'imagen': lambda d: 1 + len(d.get('marcas') or []),
     'paisaje': lambda d: 1 + len(d['items']), 'capasvivas': lambda d: 4, 'telarana': lambda d: 1 + len(d['lazos']), 'escalazoom': lambda d: len(d['escalas']),
     'mesa': lambda d: len(d['actores']) + 1, 'plano': lambda d: 1 + len(d['marcas']), 'frascos': lambda d: len(d['muestras']) + 1, 'cortina': lambda d: len(d['epocas']),
     'sistema': lambda d: 1 + len(d['entradas']) + len(d['salidas']), 'vistas': lambda d: 4,
     'tarjetas': lambda d: len(d['items']), 'oracion': lambda d: len(d['partes']) + 1, 'pronunciacion': lambda d: len(d['palabras']),
     'fichas': lambda d: 3, 'completa': lambda d: 3, 'personaje': lambda d: len(d['lineas']), 'logro': lambda d: 1 + len(d['items']), 'pizarra': lambda d: len(d['lineas']),
     'pistas': lambda d: 2 + len(d['pistas']), 'deslizador': lambda d: len(d['paradas']), 'prediccion': lambda d: 3, 'patron': lambda d: 3, 'contrarreloj': lambda d: 1 + len(d['items']),
     'memoria': lambda d: 3, 'unir': lambda d: 1 + len(d['pares']), 'mazo': lambda d: len(d['items']), 'tipeo': lambda d: len(d['items']), 'documental': lambda d: len(d['rotulos']),
     'escala': lambda d: len(d['items']), 'dilema': lambda d: 3, 'quiz4': lambda d: 3, 'transforma': lambda d: len(d['pasos']),
     'datoloco': lambda d: 2, 'ranking': lambda d: 1 + len(d['items']), 'escape': lambda d: 2 + len(d['candados']),
     'vof': lambda d: 3, 'versus': lambda d: 4, 'jefe': lambda d: 2 + len(d['preguntas']), 'historieta': lambda d: len(d['vinetas']),
     'bola_forma': lambda d: 3, 'movil_arma': lambda d: 3, 'cuchara_marco': lambda d: 3, 'cubo_arma': lambda d: 3, 'armonia_paraguas': lambda d: 3, 'frotado_moneda': lambda d: 3, 'mirada': lambda d: 3, 'elementos': lambda d: 4, 'lineas_sienten': lambda d: 5, 'figura_fondo': lambda d: 3, 'obra_lectura': lambda d: 4, 'encaje': lambda d: 4, 'lapiz_mide': lambda d: 3, 'rostro_guias': lambda d: 3, 'bocetos_tiempo': lambda d: 3,
     'mezcla': lambda d: 3, 'circulo': lambda d: 3, 'perspectiva': lambda d: 4, 'luz': lambda d: 4, 'ritmo': lambda d: 1 + len(d['figuras']), 'teclado': lambda d: 1 + len(d['notas']),
     'onda_voz': lambda d: 3, 'curva_drama': lambda d: len(d['hitos']), 'niveles_cuerpo': lambda d: 3, 'zoom_planos': lambda d: 4, 'camara_angulo': lambda d: 3, 'tres_puntos': lambda d: 3,
     'tipo_cambia': lambda d: 3, 'grilla_arma': lambda d: 4, 'contraste_texto': lambda d: 3, 'turnos_debate': lambda d: len(d['turnos']), 'refuta_pasos': lambda d: 3, 'ganar_ganar': lambda d: 3}
def revisar(slug):
    p = os.path.join(AQUI, 'lecciones', slug + '.json'); out = []
    for k, e in enumerate(json.load(open(p, encoding='utf-8'))['escenas']):
        f = N.get(e.get('t'))
        if not f: continue
        try: n = f(e)
        except Exception: continue
        if len(e.get('voz') or []) != n: out.append(f'{slug}: escena {k} «{e["t"]}» necesita {n} frases de voz y tiene {len(e.get("voz") or [])}')
    return out

NUM = ('cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce quince veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa cien ciento mil medio medios tercio tercios cuarto cuartos quinto quintos sexto sextos octavo octavos noveno novenos décimo décimos centésimos').split()
def adelanto(slug):
    """La frase que suena MIENTRAS corre el tiempo (la 2.ª de pregunta/quiz4/prediccion) no puede traer números nuevos (resultados): la respuesta se revela en la 3.ª."""
    import re
    p = os.path.join(AQUI, 'lecciones', slug + '.json'); out = []
    for k, e in enumerate(json.load(open(p, encoding='utf-8'))['escenas']):
        if e.get('t') not in ('pregunta', 'quiz4') or len(e.get('voz') or []) < 3: continue
        a, b = e['voz'][0].lower(), e['voz'][1].lower()
        if '?' in b: continue
        w = lambda t: set(re.findall(r'[a-záéíóúñ]+|\d+', t))
        nuevos = [x for x in (w(b) - w(a)) if x in NUM or x.isdigit()]
        if nuevos: out.append(f'{slug}: escena {k} «{e["t"]}» la voz adelanta datos antes de revelar ({", ".join(sorted(nuevos))})')
    return out
if __name__ == '__main__':
    slugs = sys.argv[1:] or [os.path.basename(f)[:-5] for f in sorted(glob.glob(os.path.join(AQUI, 'lecciones', '*.json')))]
    err = [x for s in slugs for x in revisar(s)] + [x for s in slugs for x in adelanto(s)]
    for x in err: print(x)
    print('pasos:', 'OK' if not err else f'{len(err)} escena(s) desfasada(s)'); sys.exit(1 if err else 0)
