#!/usr/bin/env python3
"""MÁQUINA DE FICHAS IMPRIMIBLES (Nivel Medio, todas las materias).
Uso: python tools/fichas/maquina.py [archivos mision-N.json ...] [--salida CARPETA] [--catalogo]
Para cada lección elige del banco varias actividades distintas (según materia, ciclo y tema), rota los recursos entre lecciones,
arma un PDF por lección y lo controla. La que no pasa los controles NO se publica y queda en rechazadas.txt con el motivo."""
import sys, os, json, re, html, argparse, subprocess, random, collections
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from registro import BANCO
import datos, base
import rec_generales, rec_mate, rec_mate2, rec_mate3, rec_lengua, rec_ingles, rec_areas, rec_mas, rec_dibujos
import rec_juegos, rec_lengua2, rec_ingles2, rec_areas2, rec_mate4, rec_ciclo2, rec_leccion, rec_m1, rec_l1
import reglas

POR_FICHA = {1: 4, 2: 4}; MINIMO = {1: 3, 2: 3}
LARGAS = {'juego-dado','mate-sudoku-de-figuras','juego-noticia','plan-de-escritura','figuras-en-cuadricula','mini-libro','ciu-afiche','soc-miro-una-fuente','tec-boceto-y-materiales','tec-diagrama-de-proceso','tec-analisis-de-objeto','soc-entrevista','nat-registro-de-observacion','soc-plano-del-recorrido'}

FUERA_DE_MATE = {'juego-bingo-de-letras', 'juego-tarjetas-de-mimica', 'escribir-y-dibujar', 'juego-crucigrama-corto', 'sopa-de-letras'}
DE_PALABRA = {'juego-mensaje-secreto', 'juego-letras-gigantes', 'juego-rompecabezas-de-palabra', 'juego-escalera-de-palabra', 'repasar-palabras', 'juego-pintar-y-descubrir'}
HASTA = 3          # fichas solo de 1º a 3º; de 4º a 6º se trabaja con la carpeta en papel

def sirve(r, L):
    if L.materia == 'matematica' and r['nombre'] in FUERA_DE_MATE: return False
    return (r['materias'] == 'todas' or L.materia in r['materias']) and L.ciclo in r['ciclos']

descartadas = collections.Counter()

def hacer(L, r, errores, usados=frozenset()):
    L.usados = set(usados); estado = L.rng.getstate()
    L.rng.seed(f'{L.clave}|{r["nombre"]}')
    try: a = r['f'](L)
    except Exception as e: errores[r['nombre']].append(f'{L.clave}: {type(e).__name__}: {e}'); a = None
    L.rng.setstate(estado)
    if a and not r['nombre'].startswith('l-'): a.items = ejercicios_en(L, a)
    return a

def ejercicios_en(L, a):
    """Qué ejercicios de la lección usa una actividad que no los declara (para no repetirlos ni mostrar respuestas)."""
    solo = lambda t: re.sub(r'[^A-Z0-9ÁÉÍÓÚÑ]', '', html.unescape(re.sub(r'<style.*?</style>|<[^>]+>', ' ', t, flags=re.S)).upper())
    texto = solo(a.cuerpo + ' ' + a.adulto); out = set()
    for x in rec_leccion.pozo(L):
        par = re.search(r'¿Cuál va con «(.+)»\?$', x['q'])
        if par:
            if a.recurso == 'unir-parejas' and solo(par.group(1)) in texto and solo(x['ok']) in texto: out.add(x['id'])
        elif len(solo(x['q'])) >= 8 and solo(x['q']) in texto: out.add(x['id'])
    return out

def candidatos(L, errores):
    out = []
    for r in BANCO:
        if not sirve(r, L): continue
        a = hacer(L, r, errores)
        if a:
            no = reglas.no_practica(L, r['nombre'], a) or reglas.motivo(L.grado, r['nombre'], a)
            if no: descartadas[r['nombre']] += 1
            else: out.append((r, a))
    return out

def elegir(L, cands, uso, turno):
    """Variedad: primero lo propio del tema y la materia; nunca dos veces la misma familia; lo usado hace poco espera."""
    n = POR_FICHA[L.ciclo]; hist = uso[(L.materia, L.grado)]; sel, fams = [], set(); largas = 0
    def puntaje(c):
        r = c[0]; ultimo, veces = hist.get(r['nombre'], (-99, 0)); hace = turno - ultimo
        castigo = 100 if hace <= 1 else (25 if hace == 2 else 0)
        return r['prioridad'] * 14 + min(hace, 12) * 3 - veces * 7 - castigo + L.rng.random()
    orden = sorted(cands, key=puntaje, reverse=True)
    for c in orden:
        r = c[0]
        if r['familia'] in fams or (r['nombre'] in LARGAS and (largas or len(sel) >= n - 1)): continue
        # a lo sumo una de relleno general si hay recursos propios
        if r['prioridad'] <= 1 and sum(x[0]['prioridad'] <= 1 for x in sel) >= 2: continue
        if L.materia == 'matematica' and r['nombre'] in DE_PALABRA and any(x[0]['nombre'] in DE_PALABRA for x in sel): continue
        veces = collections.Counter(i for x in sel for i in x[1].items)
        llenas = {i for i, v in veces.items() if v >= rec_leccion.tope(L)}
        # «repasar» muestra la respuesta: sus preguntas no van en otra actividad
        llenas |= set().union(*[x[1].items for x in sel if x[0]['nombre'] == 'l-repasar'])
        if r['nombre'] == 'l-repasar': llenas |= set(veces)
        if c[1].items & set(veces):            # pregunta ya puesta: se rehace prefiriendo las que faltan
            L.veces = veces; a = hacer(L, r, collections.defaultdict(list), llenas); L.veces = {}
            if not a or reglas.no_practica(L, r['nombre'], a) or reglas.motivo(L.grado, r['nombre'], a): continue
            c = (r, a)
        if c[1].items & llenas: continue
        sel.append(c); fams.add(r['familia']); largas += r['nombre'] in LARGAS
        if len(sel) >= (n - 1 if largas else n): break
    for r, _ in sel: hist[r['nombre']] = (turno, hist.get(r['nombre'], (0, 0))[1] + 1)
    # de lo más guiado a lo más libre
    peso = {'trazar': 0, 'contar': 1, 'unir': 1, 'pintar': 2, 'encerrar': 2, 'decidir': 2, 'recortar': 6, 'dibujar': 5, 'crear': 7, 'inventar': 7, 'producir': 7}
    return sorted(sel, key=lambda c: peso.get(c[0]['familia'], 3))

def con_variedad(L, cands, uso, turno, anterior):
    sel = elegir(L, cands, uso, turno); fuera = set()
    if len(sel) < MINIMO[L.ciclo]:          # una actividad se llevó las preguntas de las demás: se prueba sin ella
        for quitar in [r['nombre'] for r, _ in sel]:
            nueva = elegir(L, [c for c in cands if c[0]['nombre'] != quitar], uso, turno)
            if len(nueva) >= MINIMO[L.ciclo]: sel = nueva; break
    while sel and {r['nombre'] for r, _ in sel} == anterior:
        fuera.add(max((r['nombre'] for r, _ in sel if r['nombre'] not in fuera), default=''))
        otros = [c for c in cands if c[0]['nombre'] not in fuera]
        nueva = elegir(L, otros, uso, turno)
        if len(nueva) < MINIMO[L.ciclo]: break
        sel = nueva
    return sel

def controles(L, sel, anterior=frozenset()):
    malas = []
    if len(sel) < MINIMO[L.ciclo] and not (len(sel) == 2 and any(r['nombre'] in LARGAS for r, _ in sel)): malas.append(f'solo {len(sel)} actividades posibles')
    if not any(r['prioridad'] >= 2 for r, _ in sel): malas.append('ninguna actividad propia del tema o la materia')
    nombres = [r['nombre'] for r, _ in sel]
    for r, x in sel:
        no = reglas.no_practica(L, r['nombre'], x) or reglas.motivo(L.grado, r['nombre'], x)
        if no: malas.append(f'{r["nombre"]}: {no}')
    if len(set(nombres)) != len(nombres): malas.append('actividad repetida')
    veces = collections.Counter(i for _, x in sel for i in x.items)
    if veces and max(veces.values()) > rec_leccion.tope(L): malas.append('una pregunta aparece demasiadas veces')
    if any(veces[i] > 1 for r, x in sel if r['nombre'] == 'l-repasar' for i in x.items): malas.append('una actividad muestra la respuesta de otra')
    for r, x in sel:
        for grupo in re.findall(r'<div class="preg">.*?</div></div>', x.cuerpo, re.S):
            ops = re.findall(r'<span class="globo">(.*?)</span>', grupo, re.S)
            if len(set(ops)) != len(ops): malas.append(f'opciones repetidas en {r["nombre"]}')
    if set(nombres) == anterior: malas.append('sin variedad: mismas actividades que la lección anterior')
    for r, a in sel:
        if L.ciclo == 1 and len(a.orden.split()) > 6: malas.append(f'orden larga en {r["nombre"]}: {a.orden}')
        if re.search(r'\[\[|\{|\}|None|undefined', re.sub(r'<style.*?</style>', '', a.cuerpo)): malas.append(f'marcas sin resolver en {r["nombre"]}')
    return malas

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('misiones', nargs='*'); ap.add_argument('--salida', default='fichas_salida'); a = ap.parse_args()
    os.makedirs(a.salida, exist_ok=True)
    pedidas = {os.path.abspath(m) for m in a.misiones}
    uso = collections.defaultdict(dict); turnos = collections.Counter(); errores = collections.defaultdict(list)
    trabajos, rechazadas, informe = [], [], []; previa = collections.defaultdict(frozenset)
    # Se recorren TODAS las lecciones en orden para que la rotación dé igual con una misión sola o con todas.
    for L in datos.lecciones():
        if L.grado > HASTA: continue
        propia = {('matematica', 1): rec_m1, ('lengua', 1): rec_l1}.get((L.materia, L.grado))
        if propia:      # ficha armada lección por lección
            ruta = os.path.join(datos.RAIZ, 'contenido', 'medio', *L.clave.split('/')[:2], L.clave.split('/')[1] + '.json')
            if pedidas and os.path.abspath(ruta) not in pedidas: continue
            try: acts = propia.armar(L); malas = propia.revisar(L, acts)
            except KeyError: malas = ['lección sin ficha armada en su PLAN']
            if malas: rechazadas.append((L.clave, '; '.join(malas))); continue
            pdf = os.path.abspath(os.path.join(a.salida, L.clave.replace('/', '__') + '.pdf'))
            cab = base.cabecera(f'{datos.NOMBRES[L.materia]} · {L.grado}º', L.mision, L.nombre[:48], L.nivel, propia.titulo(L))
            trabajos.append({'salida': pdf, 'cab': cab, 'actos': ''.join(x.html(i + 1) for i, x in enumerate(acts))})
            informe.append({'clave': L.clave, 'materia': L.materia, 'grado': L.grado, 'recursos': [x.recurso for x in acts], 'pdf': pdf})
            continue
        k = (L.materia, L.grado); turnos[k] += 1
        anterior = previa[k]; sel = con_variedad(L, candidatos(L, errores), uso, turnos[k], anterior)
        previa[k] = frozenset(r['nombre'] for r, _ in sel)
        ruta = os.path.join(datos.RAIZ, 'contenido', 'medio', *L.clave.split('/')[:2], L.clave.split('/')[1] + '.json')
        if pedidas and os.path.abspath(ruta) not in pedidas: continue
        malas = controles(L, sel, anterior)
        if malas: rechazadas.append((L.clave, '; '.join(malas))); continue
        pdf = os.path.abspath(os.path.join(a.salida, L.clave.replace('/', '__') + '.pdf'))
        cab = base.cabecera(f'{datos.NOMBRES[L.materia]} · {L.grado}º', L.mision, L.nombre[:48], L.nivel, L.titulo.upper() if L.mayus else L.titulo.capitalize() if L.titulo.isupper() else L.titulo)
        trabajos.append({'salida': pdf, 'cab': cab, 'actos': ''.join(x.html(i + 1) for i, (_, x) in enumerate(sel))})
        informe.append({'clave': L.clave, 'materia': L.materia, 'grado': L.grado, 'recursos': [r['nombre'] for r, _ in sel], 'pdf': pdf})
    json.dump(trabajos, open(os.path.join(a.salida, 'trabajos.json'), 'w'), ensure_ascii=False)
    if trabajos:
        res = subprocess.run(['node', os.path.join(AQUI, 'render.js'), os.path.join(a.salida, 'trabajos.json')], capture_output=True, text=True)
        if res.returncode: print(res.stderr[-3000:]); sys.exit(1)
        por = {r['salida']: r for r in json.loads(res.stdout.strip().splitlines()[-1])}
        for i in list(informe):
            r = por[i['pdf']]; i['hojas'] = r['hojas']
            if r['hojas'] > 3: r['malas'].append(f'{r["hojas"]} hojas'); os.path.exists(i['pdf']) and os.remove(i['pdf'])
            if r['malas']: rechazadas.append((i['clave'], '; '.join(r['malas']))); informe.remove(i)
    json.dump(informe, open(os.path.join(a.salida, 'informe.json'), 'w'), ensure_ascii=False, indent=1)
    open(os.path.join(a.salida, 'rechazadas.txt'), 'w').write(''.join(f'{c}: {m}\n' for c, m in rechazadas))
    print(f'banco: {len(BANCO)} recursos · fichas armadas: {len(informe)} · rechazadas: {len(rechazadas)}')
    for n, e in errores.items(): print(f'ERROR en recurso {n} ({len(e)}): {e[0]}')

if __name__ == '__main__': main()
