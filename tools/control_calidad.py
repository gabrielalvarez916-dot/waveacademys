# -*- coding: utf-8 -*-
"""CONTROL DE CALIDAD de una misión (Avanzado y Medio), ANTES de cargarla. Si algo no cumple, frena la carga
y explica qué arreglar. Sin IA. Reglas: docs/reglas-fijas-pdf.md (sección "Calidad de carpeta, actividades y examen").

Uso: python tools/control_calidad.py contenido/<materia>/mision-N/mision-N.json [...]
     python tools/control_calidad.py --todas      (revisa todas, sin frenar: solo informa)

Etiqueta de nivel que pide cada consigna o pregunta (obligatoria en misiones nuevas):
- carpeta: en cada nivel, "carpeta_nivel": ["recordar", "aplicar", "analizar", "error"], paralela a "carpeta".
- actividades y examen: en cada pregunta, "n": "recordar" | "aplicar" | "analizar" | "error".
  aplicar = usar lo aprendido en un caso nuevo · analizar = comparar, explicar causas, justificar ·
  error = encontrar y corregir un error típico ("un compañero dice…"). Las tres cuentan como "pensadas".
Las misiones que ya estaban en el repo al poner esta regla (tools/calidad_existentes.txt) no se revisan."""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'medio'))
try:
    from primeros_anios import es_primeros
except Exception:
    def es_primeros(materia=None, subject_id=None, contenido=None): return False

NIVELES = {'recordar', 'aplicar', 'analizar', 'error'}
PENSADAS = {'aplicar', 'analizar', 'error'}
CON_IA = {'open', 'solve_complete'}
ELECCION = {'multiple_choice', 'true_false'}

# Mínimos por tipo de nivel. carpeta = pensadas por nivel (PDF); act = pensadas en las actividades de los niveles 1 a 4
# (el Relámpago no cuenta: es velocidad a propósito); examen = pensadas en el banco y tope de opción múltiple + V/F.
REGLAS = {
    'avanzado': {'carpeta': 2, 'act': 3, 'examen': 5, 'eleccion_max': 0.60, 'examen_no_eleccion_pensada': 1},
    'medio':    {'carpeta': 1, 'act': 2, 'examen': 4, 'eleccion_max': 0.70, 'examen_no_eleccion_pensada': 1},
    'primeros': {'carpeta': 1, 'act': 2, 'examen': 3, 'eleccion_max': 0.80, 'examen_no_eleccion_pensada': 0},
}

# Consignas que piden solo recordar: no pueden ir etiquetadas como pensadas.
MEMORIA = re.compile(r'^\W*(¿\s*)?(c[oó]mo se llama|c[oó]mo se llaman|qu[eé] (es|son|se llama)\b|cu[aá]l es el nombre|c[oó]mo se denomina)'
                     r'|respond[eé] (s[ií] o no|solo s[ií] o no)', re.I)
# Distractores de relleno: se descartan solos y regalan la respuesta.
RELLENO = re.compile(r'^\W*(todas las anteriores|ninguna de las anteriores|no s[eé]|cualquiera|agua sucia|son lindas?|no importa|nada que ver)\W*$', re.I)
ABSOLUTOS = re.compile(r'^\W*(nada|nunca|ninguno|ninguna|siempre|solo en .+|nadie)\W*$', re.I)

def norm(s): return re.sub(r'\s+', ' ', re.sub(r'[^\wñáéíóúü%° ]', ' ', str(s).lower())).strip()

# 29/11/2026 (Gabriel): las actividades usan las pantallas interactivas creadas en los bancos (js/actividades-*.js, juegos-act.js).
# marca -> tipos de pregunta con los que funciona (None = cualquiera). Una marca puesta en un tipo que no corresponde NO cuenta.
# «problema» no cuenta: solo resalta datos de un texto.
def _marcas():
    t = {'multiple_choice': 'comparar clave osmosis piramide falacia escuchar pares mezclar fuga tercios forma gesto curva nivel plano angulo tipoletra contraste_color wire refutar turnos',
         'matching': 'causas rotular mezclas luna fuente cuenca memorama',
         'classify': 'red ph experimento plato arbol poderes sectores balanza placas argumento constitucion periodos bioma',
         'ordering': 'etapas linea recorrido cronologia ley sociedad',
         'numeric': 'piezas repartir recta geoplano densidad instrumento escala husos mercado carrito climograma silabas',
         'fill_blank': 'secuencia funcion balancear dhondt crucigrama',
         'short_answer': 'molecula adn arn tabla coordenadas armar repetir trabalenguas dictado melodia storyboard infografia negociar audio hablar',
         'multi_select': 'circuito sistema dcl chequeo sopa paleta luz3', 'tap_text': 'error', 'tokens': 'oracion', 'label_image': 'arrastrar', 'table_fill': 'comparativa'}
    m = {n: {tipo} for tipo, nombres in t.items() for n in nombres.split()}
    m['esquema'] = {'matching', 'classify'}
    for n in 'dialogo describir entrevista dilema'.split(): m[n] = {'open', 'keywords', 'short_answer'}
    m['capas'] = {'open', 'keywords'}
    for n in 'punnett atomo ohm pista graficar simulador escape'.split(): m[n] = None
    # bancos que se agreguen después: toda marca documentada al principio de js/actividades-tecnologia.js vale con cualquier tipo
    ruta = os.path.join(AQUI, '..', 'js', 'actividades-tecnologia.js')
    if os.path.exists(ruta):
        cab = open(ruta, encoding='utf-8').read().split('*/')[0]
        for n in re.findall(r'\[\[([a-z0-9_]+)', cab): m.setdefault(n, None)
    return m
MARCAS = _marcas()

def marcas_validas(q):
    return {n for n in re.findall(r'\[\[([a-z0-9_]+)', str(q.get('p', ''))) if n in MARCAS and (MARCAS[n] is None or q.get('t') in MARCAS[n])}

def variedad_interactiva(M):
    """Cada grupo (niveles y generales): 2 de cada 4 con pantalla interactiva distinta. En la misión, la misma no va más de 3 veces."""
    probs, total = [], {}
    for k, l in sorted((M.get('act') or {}).items(), key=lambda x: str(x[0])):
        qs = [q for q in (l or []) if isinstance(q, dict)]
        if len(qs) < 2: continue
        donde = 'actividades generales' if str(k) == '5' else f'actividades del nivel {k}'
        usadas = [sorted(marcas_validas(q)) for q in qs]
        con = [u[0] for u in usadas if u]
        pide = len(qs) // 2
        if len(set(con)) < pide: probs.append(f'variedad · {donde}: {len(set(con))} actividad(es) interactivas distintas del banco en {len(qs)}; el mínimo es {pide} (ver docs/tipos-de-pregunta.md)')
        for n in con: total[n] = total.get(n, 0) + 1
    for n, c in sorted(total.items()):
        if c > 3: probs.append(f'variedad · misión: la actividad interactiva [[{n}]] se repite {c} veces (máximo 3)')
    return probs

def variedad_actividades(M, nivel):
    """En cada grupo de actividades (cada nivel y las generales): un mínimo de tipos distintos y ningún tipo repetido de más."""
    minimo, tope = (2, 3) if nivel == 'primeros' else (3, 2)
    probs = []
    for k, l in sorted((M.get('act') or {}).items(), key=lambda x: str(x[0])):
        ts = [q.get('t') for q in (l or []) if isinstance(q, dict)]
        if len(ts) < 2: continue
        donde = 'actividades generales' if str(k) == '5' else f'actividades del nivel {k}'
        pide = min(minimo, len(ts))
        if len(set(ts)) < pide: probs.append(f'variedad · {donde}: {len(set(ts))} tipo(s) de actividad distintos en {len(ts)}; el mínimo es {pide}')
        top = max(set(ts), key=ts.count)
        if ts.count(top) > tope: probs.append(f'variedad · {donde}: «{top}» se repite {ts.count(top)} veces (máximo {tope})')
    return probs

def actividades_pendientes():
    ruta = os.path.join(AQUI, 'variedad_actividades_pendientes.txt')
    if not os.path.exists(ruta): return set()
    return {l.strip() for l in open(ruta, encoding='utf-8') if l.strip() and not l.startswith('#')}

def existentes():
    ruta = os.path.join(AQUI, 'calidad_existentes.txt')
    if not os.path.exists(ruta): return set()
    return {l.strip() for l in open(ruta, encoding='utf-8') if l.strip() and not l.startswith('#')}

def tipo_nivel(ruta, M):
    if '/medio/' in ruta.replace('\\', '/'):
        return 'primeros' if es_primeros(subject_id=M.get('subject_id'), contenido=M) or M.get('estilo') == 'primeros' else 'medio'
    return 'avanzado'

def revisar_pregunta(q, donde, nivel, err, avi):
    t = q.get('t'); p = str(q.get('p') or ''); o = q.get('o'); r = q.get('r') or {}
    n = str(q.get('n') or '').lower().strip()
    if n not in NIVELES: err.append(f'{donde}: falta "n" (recordar, aplicar, analizar o error)')
    if t in CON_IA: err.append(f'{donde}: tipo "{t}" llama a la IA; usá keywords, short_answer o numeric (sin IA)')
    if n in PENSADAS and MEMORIA.search(p): err.append(f'{donde}: está como "{n}" pero pide recordar un nombre o un sí/no: «{p[:70]}»')
    if t in ('multiple_choice', 'multi_select', 'odd_one_out') and isinstance(o, list):
        ops = [str(x) for x in o]
        if len({re.sub(r'\s+', '', str(x).lower()) for x in ops}) < len(ops): err.append(f'{donde}: opciones repetidas')
        if nivel != 'primeros' and t == 'multiple_choice' and len(ops) < 3 and {norm(x) for x in ops} != {'sí', 'no'}:
            err.append(f'{donde}: menos de 3 opciones')
        corr = r.get('correcta') if isinstance(r, dict) else r
        correctas = [corr] if t != 'multi_select' else list((r or {}).get('correctas') or [])
        if t == 'multiple_choice' and corr is not None and corr not in ops: err.append(f'{donde}: la correcta no está entre las opciones')
        distr = [x for x in ops if x not in correctas]
        for x in distr:
            if RELLENO.match(x): err.append(f'{donde}: distractor de relleno «{x}»: usá un error típico (lo de "ojo" del PDF)')
            elif ABSOLUTOS.match(x) and nivel != 'primeros': avi.append(f'{donde}: distractor absoluto «{x}»: suele descartarse solo')
        if t == 'multiple_choice' and corr and distr:
            largo, mayor = len(str(corr)), max(len(x) for x in distr)
            if largo > 25 and largo > 2 * mayor: err.append(f'{donde}: la correcta es mucho más larga que las demás y se delata: igualá el largo')
    return n

# ======================================================================================================================
# PROFUNDIDAD Y NO REPETICIÓN (regla del 23/11/2026; hace parte del MISMO control, no es otro aparte).
# 1) Lo ya visto no se vuelve a explicar (según la etiqueta Nuevo/Retoma/Profundiza de mapa_curricular). 2) PDF: mínimo de palabras por nivel.
# 3) Clases animadas: mínimo de escenas y de voz. 4) Preguntas: pensada = etiqueta + caso o texto; topes de recordar y de una palabra.
# Texto de la regla: docs/reglas-fijas-pdf.md, sección "Profundidad y no repetición".
# ======================================================================================================================
import glob, unicodedata, urllib.request
RAIZ = os.path.dirname(AQUI)
# ---- umbrales (cambiar acá y en docs/reglas-fijas-pdf.md) ----
SIM_DEF = 0.80          # misma explicación casi igual (Retoma/Profundiza pueden volver a usar el término; lo que no vale es repetir la explicación)
SIM_DEF_NUEVO = 0.50    # misión "Nuevo": un término ya definido no puede volver con una explicación parecida
SIM_EJ = 0.60           # parecido de ejemplos
PDF_ETAPAS = {'avanzado': 2, 'medio': 2, 'primeros': 1}            # secciones mínimas de etapa 1 y de etapa 2
ENSEÑAN = {'definicion', 'pasos', 'errores', 'resumen', 'tabla', 'comparar', 'linea', 'flujo', 'causas', 'texto', 'corrige', 'matriz', 'escala', 'noticia'}
DISTINTAS_AV, ENSEÑAN_AV = 8, 5   # 80-85% del modelo: las 4 clases de Lengua II M1 (10 escenas, 10 plantillas distintas, 6-8 que enseñan, 282-295 palabras)
DISTINTAS_ME, ENSEÑAN_ME = 5, 2   # 85% de las primeras 60 clases de Medio (21/11): 7,2 escenas, 6,3 plantillas distintas, 2,2 que enseñan, 123 palabras
CLASE = {'avanzado': (10, 280), 'medio': (6, 105), 'primeros': (6, 105)}   # (escenas, palabras de voz): 85% de las primeras clases medidas — Avanzado 11 esc/329 pal (18-19/11), Medio/primeros 7 esc/124 pal (21/11)
PROCEDIMENTALES = {'matematica', 'fisica', 'quimica'}   # repetir el tema es válido si suben las cifras: solo se compara el ejemplo con los mismos números  
PENSADA_MIN_PALABRAS = {'avanzado': 12, 'medio': 9, 'primeros': 6}   # palabras del caso o texto de una pregunta pensada
RECORDAR_MAX = {'avanzado': 0.25, 'medio': 0.30, 'primeros': 0.40}
UNA_PALABRA_MAX = {'avanzado': 0.25, 'medio': 0.30, 'primeros': 0.40}
CARPETA_CON_CASO = {'avanzado': 3, 'medio': 2, 'primeros': 1}      # de cada 4 consignas, al menos tantas con un caso (o una cuenta)

STOP = set('''para como pero porque cuando donde sobre entre desde hasta esta este esto estos estas ese esa eso esos esas una uno unos unas del los las
con por que sus muy mas son era fue ser hay han tiene tienen puede pueden cada todo toda todos todas otro otra otros otras algo nada alguien
tambien solo sino si no ya el la lo le les se su al en de y o a e u es un'''.split())

def norm_t(s):
    s = unicodedata.normalize('NFD', str(s).lower())
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))).strip()

def palabras(s):
    return {w for w in norm_t(re.sub(r'<[^>]+>', ' ', str(s))).split() if len(w) > 2 and w not in STOP}

def sim(a, b):
    A, B = palabras(a), palabras(b)
    if not A or not B: return 0.0
    return len(A & B) / len(A | B)

def textos(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k in ('png_base64',): continue
            yield from textos(v)
    elif isinstance(x, list):
        for v in x: yield from textos(v)

# ---- ubicación de la misión: familia de materia y orden (nivel, año, misión) ----
def ubicar(ruta):
    r = os.path.relpath(os.path.abspath(ruta), RAIZ).replace('\\', '/')
    m = re.match(r'contenido/(medio/)?([a-z]+)-(\d+)/mision-(\d+)/', r)
    if not m: return None
    medio, fam, anio, mis = bool(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4))
    return {'ruta': r, 'familia': fam, 'orden': (1 if not medio else 0, anio, mis), 'medio': medio, 'anio': anio, 'mision': mis}

def _items(M):
    """(términos, ejemplos): términos = lista de (termino, texto, donde); ejemplos = lista de (texto, donde)."""
    ter, eje = [], []
    for k, N in (M.get('niveles') or {}).items():
        for g in N.get('glosario') or []:
            ter.append((norm_t(g.get('palabra', '')), g.get('significado', ''), f'glosario del nivel {k}'))
        for s in N.get('secciones') or []:
            for b in s.get('bloques') or []:
                if b.get('tipo') == 'definicion': ter.append((norm_t(b.get('titulo', '')), b.get('texto', ''), f'definición del nivel {k}'))
                if b.get('tipo') == 'ejemplo': eje.append((' '.join([str(b.get('texto', ''))] + [str(i) for i in b.get('items') or []]), f'ejemplo del nivel {k}'))
        for c in ('ejemplo_completo', 'ejemplo_incompleto', 'ejemplo_solo'):
            e = N.get(c)
            if e: eje.append((' '.join(textos(e)), f'{c.replace("_", " ")} del nivel {k}'))
    return ter, eje

def _lo_ya_visto(me):
    previas = []
    for p in glob.glob(os.path.join(RAIZ, 'contenido', '**', 'mision-*.json'), recursive=True):
        u = ubicar(p)
        if not u or u['familia'] != me['familia'] or u['ruta'] == me['ruta'] or u['orden'] >= me['orden']: continue
        try: M = json.load(open(p, encoding='utf-8'))
        except Exception: continue
        previas.append((u, M))
    return previas

def _etiqueta(M):
    """Etiqueta de la misión en mapa_curricular (Nuevo / Retoma / Profundiza), vía la función mision_relacion. Si no se puede leer, None."""
    tok = os.environ.get('WAVE_GEN_TOKEN') or os.environ.get('MEDIO_TOKEN') or os.environ.get('WAVE_MEDIO_TOKEN')
    if not tok or not M.get('subject_id') or not M.get('tema'): return None
    try:
        req = urllib.request.Request('https://ndglmonqpqpfgeoxatcb.supabase.co/rest/v1/rpc/mision_relacion',
            data=json.dumps({'p_token': tok.strip(), 'p_subject': M['subject_id'], 'p_tema': int(M['tema'])}).encode(), method='POST',
            headers={'apikey': 'sb_publishable_POUL2SrzhGe2x-sqoGawYw_UrAk7As-', 'Authorization': 'Bearer sb_publishable_POUL2SrzhGe2x-sqoGawYw_UrAk7As-', 'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=20) as r: return json.loads(r.read().decode()) or None
    except Exception: return None

def revisar_repeticion(ruta, M, err, avi, etiqueta=None):
    me = ubicar(ruta)
    if not me: return
    etiqueta = etiqueta or _etiqueta(M)
    ter, eje = _items(M)
    previas = _lo_ya_visto(me)
    umbral = SIM_DEF_NUEVO if etiqueta == 'Nuevo' else SIM_DEF
    vistos = set()
    for t, x, donde in ([] if me['familia'] in PROCEDIMENTALES else ter):
        for u, P in previas:
            for t2, x2, d2 in _items(P)[0]:
                if t and t == t2 and sim(x, x2) >= umbral and (t, u['ruta']) not in vistos:
                    vistos.add((t, u['ruta']))
                    err.append(f'ya visto: «{t}» ({donde}) ya se explicó casi igual en {u["ruta"]} ({d2}). Ahora: «{str(x)[:90]}» / Antes: «{str(x2)[:90]}». No se vuelve a explicar'
                               + (' (misión Nuevo: nada de lo anterior)' if etiqueta == 'Nuevo' else ' — Retoma: usalo para explicar OTRA cosa; Profundiza: más a fondo, no igual'))
    for x, donde in eje:
        for u, P in previas:
            for x2, d2 in _items(P)[1]:
                if sim(x, x2) >= SIM_EJ and set(re.findall(r'\d+', x)) == set(re.findall(r'\d+', x2)) and (x[:40], u['ruta']) not in vistos:
                    vistos.add((x[:40], u['ruta']))
                    err.append(f'ya visto: el {donde} repite el {d2} de {u["ruta"]}: «{x[:60]}…». Usá un caso nuevo')

def revisar_pdf(M, nivel, err):
    for k, N in (M.get('niveles') or {}).items():
        if N.get('pdf_en_otra_mision'): continue  # nivel que ya existía con PDF cargado desde otra misión: acá solo va su lección
        secs = N.get('secciones') or []
        for et in (1, 2):
            c = sum(1 for s in secs if s.get('etapa') == et)
            if c < PDF_ETAPAS[nivel]: err.append(f'nivel {k} · PDF: {c} sección(es) de etapa {et}; el mínimo es {PDF_ETAPAS[nivel]}')
        ec = N.get('ejemplo_completo') or {}
        if len(ec.get('pasos') or []) < 3 and nivel != 'primeros': err.append(f'nivel {k} · PDF: el ejemplo completo tiene menos de 3 pasos')

ESTRUCTURADOS = {'numeric', 'ordering', 'matching', 'classify', 'tap_text', 'tokens', 'table_fill', 'multi_select', 'keywords', 'odd_one_out', 'label_image'}
def _es_pensada_real(q, nivel='avanzado'):
    # Los tipos que ya exigen armar o resolver algo (ordenar, unir, clasificar, tocar, fichas, cuentas…) valen por sí solos;
    # opción múltiple, V/F, respuesta corta y completar necesitan además un caso o texto de PENSADA_MIN_PALABRAS palabras.
    p = re.sub(r'\[\[[^\]]*\]\]', ' ', str(q.get('p') or ''))
    if str(q.get('n') or '').lower().strip() not in PENSADAS: return False
    return q.get('t') in ESTRUCTURADOS or len(p.split()) >= PENSADA_MIN_PALABRAS[nivel]

def _una_palabra(q):
    if q.get('t') != 'short_answer': return False
    p = str(q.get('p') or '').lower()
    ac = (q.get('r') or {}).get('acepta') if isinstance(q.get('r'), dict) else None
    return bool(re.search(r'una (sola )?palabra|solo la palabra', p)) or bool(ac and all(len(str(a).split()) <= 1 for a in ac))

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carpeta_dependiente import depende as _carpeta_depende

def revisar_preguntas(M, nivel, err, err_pdf=None):
    err_pdf = err if err_pdf is None else err_pdf
    qs = []
    for k, l in (M.get('act') or {}).items():
        if str(k) == '5': continue            # el Relámpago es velocidad a propósito
        qs += [q for q in (l or []) if isinstance(q, dict)]
    for it in (M.get('examen') or []):
        q = it[1] if isinstance(it, list) and len(it) > 1 else it
        if isinstance(q, dict): qs.append(q)
    car = [c for N in (M.get('niveles') or {}).values() for c in (N.get('carpeta') or [])]
    if qs:
        pens = sum(_es_pensada_real(q, nivel) for q in qs)
        rec = len(qs) - pens
        if rec > RECORDAR_MAX[nivel] * len(qs):
            err.append(f'preguntas: {rec} de {len(qs)} son de recordar ({int(100 * rec / len(qs))} %); el tope es {int(RECORDAR_MAX[nivel] * 100)} %. '
                       f'Una pregunta cuenta como pensada solo si lleva etiqueta aplicar/analizar/error Y un caso o texto de {PENSADA_MIN_PALABRAS[nivel]} palabras o más (salvo ordenar, unir, clasificar, tocar, fichas, cuentas)')
        una = sum(_una_palabra(q) for q in qs)
        tot = len(qs) + len(car)
        una += sum(bool(re.search(r'una (sola )?palabra|solo la palabra', str(c if isinstance(c, str) else (c or {}).get('consigna', '')), re.I)) for c in car)
        if una > UNA_PALABRA_MAX[nivel] * tot: err.append(f'preguntas: {una} de {tot} piden una sola palabra o un número suelto ({int(100 * una / tot)} %); el tope es {int(UNA_PALABRA_MAX[nivel] * 100)} %')
    for k, N in (M.get('niveles') or {}).items():
        cs = [c if isinstance(c, str) else (c or {}).get('consigna', '') for c in (N.get('carpeta') or [])]
        con = sum(len(re.sub(r'\[\[[^\]]*\]\]', ' ', c).split()) >= PENSADA_MIN_PALABRAS[nivel] or bool(re.search(r'\d', c)) for c in cs)
        if cs and con < min(CARPETA_CON_CASO[nivel], len(cs)): err.append(f'nivel {k} · carpeta: {con} consigna(s) con un caso (≥{PENSADA_MIN_PALABRAS[nivel]} palabras o una cuenta); el mínimo es {CARPETA_CON_CASO[nivel]}')

def _clases_de(ruta, M):
    """Clases animadas de la misión: se busca por materia y número de misión (docstring de mision-N.py / mision.py)."""
    d = os.path.dirname(os.path.abspath(ruta)); n = (ubicar(ruta) or {}).get('mision')
    fuente = [f for f in glob.glob(os.path.join(d, '*.py')) + glob.glob(os.path.join(os.path.dirname(d), f'mision-{n}.py'))]
    materia = None
    for f in fuente:
        m = re.search(r'"""\s*(?:[^"]*?·\s*)?([^·"(\n]+?)\s*(?:\([^)]*\))?\s*·\s*Misi[oó]n\s*(\d+)', open(f, encoding='utf-8').read(800))
        if m and int(m.group(2)) == n: materia = m.group(1).strip(); break
    out = []
    for dirc in (os.path.join(RAIZ, 'tools', 'clase', 'lecciones'), os.path.join(RAIZ, 'tools', 'medio', 'clase', 'lecciones')):
        for p in glob.glob(os.path.join(dirc, '*.json')):
            if p.endswith('.neutro.json'): continue
            try: L = json.load(open(p, encoding='utf-8'))
            except Exception: continue
            if materia and L.get('materia') == materia and re.search(rf'Misi[oó]n {n}\b', L.get('sub', '')): out.append((p, L))
    return materia, out

def revisar_clases(ruta, M, nivel, err, avi):
    # Regla 26/11/2026: las clases animadas de misiones ya existentes no se tocan ni se controlan.
    if os.path.relpath(os.path.abspath(ruta), os.path.dirname(AQUI)).replace('\\', '/') in existentes(): return
    materia, cl = _clases_de(ruta, M)
    if not cl:
        avi.append('clases: no encontré las clases animadas de esta misión para medir su duración (se revisan cuando se suban)'); return
    esc_min, voz_min = CLASE[nivel]
    for p, L in cl:
        for k, e in enumerate(L.get('escenas') or []):
            if e.get('t') == 'dato' and (L.get('materia', '').lower().startswith('lengua') or not re.search(r'\d|mill|mil', str(e.get('numero', '')).lower())):
                err.append(f'clase {L.get("slug")}: la escena {k + 1} usa «dato», que es para cifras y muestra un número grande: en Lengua o sin cifra real usá otra plantilla (consejo, definición…)')
    for p, L in cl:
        e = L.get('escenas') or []
        voz = sum(len(' '.join(x.get('voz', [])).split()) for x in e if isinstance(x.get('voz'), list))
        ts = [x.get('t') for x in e]
        ens = sum(t in ENSEÑAN for t in ts)
        dmin, emin, modelo = (DISTINTAS_AV, ENSEÑAN_AV, 'Lengua II, Misión 1') if nivel == 'avanzado' else (DISTINTAS_ME, ENSEÑAN_ME, 'primeras clases de Medio, 21/11')
        if len(set(ts)) < dmin: err.append(f'clase {L.get("slug")}: usa {len(set(ts))} plantillas distintas; el mínimo es {dmin} (modelo: {modelo}). Variá los recursos')
        if ens < emin: err.append(f'clase {L.get("slug")}: {ens} escenas que enseñan (definición, pasos, errores, resumen, tabla, comparar, línea, flujo, causas, texto, corrige, matriz, escala o noticia); el mínimo es {emin} (modelo: {modelo})')
        if len(e) < esc_min or voz < voz_min:
            err.append(f'clase {L.get("slug")}: {len(e)} escenas y {voz} palabras de voz (≈{voz / 2.7 / 60:.1f} min); el mínimo es {esc_min} escenas y {voz_min} palabras (línea base de las primeras clases). Explicá más, con un ejemplo resuelto paso a paso')


def revisar_profundidad(ruta, M, nivel, err, avi, forzar=False, etiqueta=None):
    n = len(err)
    revisar_repeticion(ruta, M, avi if _sin_pdf_nuevo(ruta, M) else err, avi, etiqueta)  # lo ya visto en el PDF no frena si la lección lo reemplaza
    vieja = _sin_pdf_nuevo(ruta, M)
    revisar_pdf(M, nivel, avi if vieja else err)
    revisar_preguntas(M, nivel, err, avi if vieja else err)
    revisar_clases(ruta, M, nivel, err, avi)
    return len(err) - n



# 29/11/2026 (Gabriel): SOLO C. Naturales y C. Sociales de Avanzado, en lecciones nuevas: en cada nivel, al menos dos
# consignas de carpeta de razonamiento (una de ellas, la última). Matemática, Lengua, Arte, Tecnología e Inglés NO.
RAZONAR_FAMILIAS = {'naturales', 'sociales'}
RAZONAR_MIN = 2
RAZONAR_PALABRAS = 17      # caso con datos + pregunta
PIDE_RAZONAR = re.compile(r'por qu[eé]|expli[cq]|justific|conclu|significa|compar[aáeé]|c[oó]mo (se relaciona|se explica|afecta|ayuda|la ayuda|lo ayuda|pudo|puede|podr[ií]a)|'
                          r'qu[eé] (indica|muestra|permite|demuestra|relaci[oó]n|diferencia|consecuencia|ventaja|riesgo|dificultad|problema|desigualdad|podr[ií]a|papel|funci[oó]n|efecto|cambio introduce)|permit(e|en|ir[ií]an?)\b|se relaciona|qu[eé] deber[ií]a', re.I)
SE_REGALA = re.compile(r'___|s[ií] o no|respond[eé] (solo )?(con )?(s[ií]|el n[uú]mero|una (sola )?palabra)|complet[aá]', re.I)

def razonamiento_carpeta(ruta, M, nivel):
    u = ubicar(ruta)
    if nivel != 'avanzado' or not u or u['familia'] not in RAZONAR_FAMILIAS: return []
    lista = os.path.join(AQUI, 'carpeta_razonamiento_existentes.txt')
    if os.path.exists(lista) and u['ruta'] in {l.strip() for l in open(lista, encoding='utf-8')}: return []
    out = []
    for k, N in sorted((M.get('niveles') or {}).items()):
        cons = [str(c if isinstance(c, str) else (c or {}).get('consigna', '')) for c in (N.get('carpeta') or [])]
        if not cons: continue
        sol = (N.get('soluciones') or {}).get('carpeta') or []
        ok = []
        for i, c in enumerate(cons):
            x = str(sol[i] if i < len(sol) else '')
            ok.append(len(c.split()) >= RAZONAR_PALABRAS and bool(PIDE_RAZONAR.search(c)) and not SE_REGALA.search(c)
                      and len(x.split()) >= 10)     # la solución explica, no es una palabra suelta
        if sum(ok) < RAZONAR_MIN or not ok[-1]:
            cumplen = ', '.join(str(i + 1) for i, v in enumerate(ok) if v) or 'ninguna'
            out.append(f'nivel {k} · carpeta: tiene que haber al menos {RAZONAR_MIN} consignas de razonamiento y una ser la última (cumplen: {cumplen}). '
                       f'Cada una: caso con datos ({RAZONAR_PALABRAS} palabras o más), pide explicar, concluir o comparar y decir qué significa, '
                       'no se resuelve con sí o no ni completando una palabra, y su solución explica el porqué (10 palabras o más)')
    return out

# 29/11/2026 (Gabriel): carpeta de Arte (Avanzado): en cada nivel, dos preguntas y, al final, una producción guiada en la que el
# alumno termina una obra concreta (no un ejercicio suelto de técnica). Cada paso tiene su dibujo, ningún dibujo se repite
# y la dificultad sube un poco lección a lección.
PRODUCCION_CAMPOS = ('titulo', 'que_vas_a_crear', 'consigna', 'desafio', 'tu_version', 'ejemplo_alt', 'ejemplo_pie', 'detalle')
PRODUCCION_PASOS = (4, 6)


def _dibujo(ref):
    """Contenido de la imagen de un paso (archivo del repo o data:), o None si no está."""
    ref = str(ref or '')
    if ref.startswith('data:image/'):
        return ref.encode()
    if ref.startswith('/assets/'):
        f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ref.split('?')[0].lstrip('/'))
        if os.path.isfile(f):
            with open(f, 'rb') as h:
                return h.read()
    return None


def _producciones(M):
    for k, N in sorted((M.get('niveles') or {}).items(), key=lambda x: int(x[0])):
        cons = N.get('carpeta') or []
        if cons and isinstance(cons[-1], dict) and cons[-1].get('tipo') == 'produccion':
            yield k, cons[-1]


def produccion_carpeta(ruta, M, nivel):
    u = ubicar(ruta)
    if nivel != 'avanzado' or not u or u['familia'] != 'arte': return []
    out = []
    # Lo que ya está en las otras misiones de la materia: para no repetir obras ni dibujos y seguir la dificultad.
    titulos, dibujos, previas = set(), set(), []
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(ruta)))
    yo = int(u['mision'])
    for d in os.listdir(raiz):
        m = re.fullmatch(r'mision-(\d+)', d)
        f = os.path.join(raiz, d, d + '.json')
        if not m or int(m.group(1)) == yo or not os.path.isfile(f): continue
        with open(f, encoding='utf-8') as h:
            otras = list(_producciones(json.load(h)))
        for k, x in otras:
            titulos.add(str(x.get('titulo') or '').strip().lower())
            for p in x.get('pasos') or []:
                if isinstance(p, dict) and _dibujo(p.get('imagen')): dibujos.add(_dibujo(p.get('imagen')))
            if int(m.group(1)) < yo: previas.append((int(m.group(1)), int(k), x))
    antes = max(previas, key=lambda v: v[:2])[2] if previas else {}
    dificultad = antes.get('dificultad') if isinstance(antes.get('dificultad'), int) else 0
    cant = len(antes.get('pasos') or [])
    desafios = set()
    for k, N in sorted((M.get('niveles') or {}).items(), key=lambda x: int(x[0])):
        cons = N.get('carpeta') or []
        if not cons: continue
        es = [isinstance(c, dict) and c.get('tipo') == 'produccion' for c in cons]
        if es != [False, False, True]:
            out.append(f'nivel {k} · carpeta: en Arte van dos preguntas y, al final, una producción ("tipo": "produccion")'); continue
        x = cons[-1]
        falta = [c for c in PRODUCCION_CAMPOS if not str(x.get(c) or '').strip()]
        if not [m for m in x.get('materiales') or [] if str(m).strip()]: falta.append('materiales')
        if len([r for r in x.get('revisa') or [] if str(r).strip()]) < 3: falta.append('lista para revisar (revisa, 3 o más)')
        pasos = x.get('pasos') or []
        if not (PRODUCCION_PASOS[0] <= len(pasos) <= PRODUCCION_PASOS[1]) or not all(isinstance(p, dict) for p in pasos):
            falta.append(f'pasos guiados (de {PRODUCCION_PASOS[0]} a {PRODUCCION_PASOS[1]}, cada uno con titulo, texto e imagen)')
        else:
            for i, p in enumerate(pasos, 1):
                img = _dibujo(p.get('imagen'))
                if not str(p.get('titulo') or '').strip() or len(str(p.get('texto') or '').split()) < 15:
                    falta.append(f'paso {i}: título y explicación de 15 palabras o más')
                if img is None:
                    falta.append(f'paso {i}: su dibujo')
                elif img in dibujos:
                    falta.append(f'paso {i}: dibujo propio (ese ya está en otro paso u otra producción)')
                else:
                    dibujos.add(img)
        titulo = str(x.get('titulo') or '').strip().lower()
        if titulo in titulos: falta.append('una obra distinta (el título ya se usó)')
        titulos.add(titulo)
        desafio = str(x.get('desafio') or '').strip().lower()
        if desafio and desafio in desafios: falta.append('un desafío nuevo (se repite el de otra lección)')
        desafios.add(desafio)
        d = x.get('dificultad')
        if not isinstance(d, int) or d <= dificultad:
            falta.append(f'"dificultad" mayor que la de la lección anterior (más de {dificultad})')
        else:
            dificultad = d
        if len(pasos) < cant: falta.append(f'no tener menos pasos que la lección anterior ({cant})')
        cant = max(cant, len(pasos))
        if falta: out.append(f'nivel {k} · carpeta: a la producción le falta: ' + ', '.join(falta))
    return out

# 29/11/2026 (Gabriel): carpeta de Inglés (Avanzado): en cada nivel, leer para resolver + practicar la lengua (los tipos van rotando)
# + escribir con modelo (1.º a 4.º año) o producción propia (5.º y 6.º).
INGLES_PRACTICA = ('relacionar', 'armar', 'completar', 'corregir')

def ingles_carpeta(ruta, M, nivel):
    u = ubicar(ruta)
    if nivel != 'avanzado' or not u or u['familia'] != 'ingles': return []
    tercero = 'producir' if u['anio'] >= 5 else 'transformar'
    out, usados = [], []
    for k, N in sorted((M.get('niveles') or {}).items()):
        cons = N.get('carpeta') or []
        if not cons: continue
        d = f'nivel {k} · carpeta'
        tipos = [str(x).lower().strip() for x in (N.get('carpeta_tipo') or [])]
        if len(cons) != 3 or len(tipos) != 3 or tipos[0] != 'leer' or tipos[1] not in INGLES_PRACTICA or tipos[2] != tercero:
            out.append(f'{d}: en Inglés van tres actividades, con "carpeta_tipo": "leer", una práctica ({", ".join(INGLES_PRACTICA)}) y "{tercero}"'); continue
        if usados and usados[-1] == tipos[1]: out.append(f'{d}: la práctica «{tipos[1]}» repite la del nivel anterior; hay que ir cambiando')
        usados.append(tipos[1])
        partes = [x for x in re.split(r'\n\s*\n', str(cons[0])) if x.strip()]
        if len(partes) < 3 or not re.search(r'«[^»]{40,}»', str(cons[0]), re.S):
            out.append(f'{d} 1: «leer» lleva, separados por una línea en blanco, para qué se lee, el texto en inglés entre « » y qué hay que resolver')
        sol = (N.get('soluciones') or {}).get('carpeta') or []
        if 'Revisá' not in str(sol[2] if len(sol) > 2 else ''): out.append(f'{d} 3: la solución lleva un ejemplo posible y la lista para revisarse («Revisá: …»)')
    if len(usados) == 4 and len(set(usados)) < 3: out.append(f'carpeta: en la misión tiene que haber al menos 3 tipos de práctica distintos (hay: {", ".join(usados)})')
    return out

LENGUA_TRABAJO = ('inferir', 'comparar', 'gramatica', 'revisar', 'organizar', 'opinar', 'transformar')


def lengua_carpeta(ruta, M, nivel):
    """Carpeta de Lengua (Avanzado): dos preguntas del tema + una de trabajar el texto o la lengua + una de escritura."""
    u = ubicar(ruta)
    if u['medio'] or u['familia'] != 'lengua':
        return []
    out, tipos, anterior = [], set(), None
    for k, N in sorted(M.get('niveles', {}).items(), key=lambda x: int(x[0])):
        car = N.get('carpeta')
        if not car:
            continue
        ct = N.get('carpeta_tipo') or []
        sol = (N.get('soluciones') or {}).get('carpeta') or []
        if len(car) != 4 or len(ct) != 4 or ct[:2] != ['pregunta', 'pregunta'] or ct[2] not in LENGUA_TRABAJO or ct[3] != 'escritura':
            out.append(f'- Nivel {k}: la carpeta de Lengua lleva 4 consignas: dos preguntas del tema, una de trabajo con el texto o la lengua y una de escritura (carpeta_tipo: pregunta, pregunta, {"/".join(LENGUA_TRABAJO)}, escritura).')
            anterior = None
            continue
        if ct[2] == anterior:
            out.append(f'- Nivel {k}: la consigna de trabajo de la carpeta repite el tipo del nivel anterior ({ct[2]}).')
        anterior = ct[2]
        tipos.add(ct[2])
        if '\n\n' not in str(car[2]):
            out.append(f'- Nivel {k}: la consigna de trabajo de la carpeta necesita el texto o las oraciones y, aparte (línea en blanco), la tarea.')
        if len(sol) != 4 or 'Revisá' not in str(sol[3]):
            out.append(f'- Nivel {k}: la escritura de la carpeta necesita un ejemplo posible y preguntas para revisar ("Revisá").')
    con = sum(1 for N in M.get('niveles', {}).values() if N.get('carpeta'))
    if con >= 3 and len(tipos) < 3:
        out.append('- La carpeta de Lengua tiene que usar al menos tres tipos distintos de trabajo en la misión.')
    return out


# 29/11/2026 (Gabriel): carpeta de Tecnología (Avanzado): dos preguntas del tema + un trabajo técnico que rota + un desafío de
# diseño que termina en algo hecho por el alumno, con más pasos propios a medida que avanza la materia.
TEC_TRABAJO = ('analizar', 'comparar', 'representar', 'diagrama', 'ensayo', 'falla', 'calcular')


def tecnologia_carpeta(ruta, M, nivel):
    u = ubicar(ruta)
    if u['medio'] or u['familia'] != 'tecnologia':
        return []
    out, tipos, anterior, pasos_antes = [], set(), None, 0
    minimo = 4 + min(2, (int(M.get('tema') or 1) - 1) // 2)  # misiones 1-2: 4 pasos; 3-4: 5; 5 en adelante: 6
    for k, N in sorted(M.get('niveles', {}).items(), key=lambda x: int(x[0])):
        car = N.get('carpeta')
        if not car:
            continue
        ct = N.get('carpeta_tipo') or []
        sol = (N.get('soluciones') or {}).get('carpeta') or []
        if len(car) != 4 or len(ct) != 4 or ct[:2] != ['pregunta', 'pregunta'] or ct[2] not in TEC_TRABAJO or ct[3] != 'diseno':
            out.append(f'- Nivel {k}: la carpeta de Tecnología lleva 4 consignas: dos preguntas del tema, un trabajo técnico y un desafío de diseño (carpeta_tipo: pregunta, pregunta, {"/".join(TEC_TRABAJO)}, diseno).')
            anterior = None
            continue
        if ct[2] == anterior:
            out.append(f'- Nivel {k}: el trabajo técnico de la carpeta repite el tipo del nivel anterior ({ct[2]}).')
        anterior = ct[2]
        tipos.add(ct[2])
        if '\n\n' not in str(car[2]):
            out.append(f'- Nivel {k}: el trabajo técnico de la carpeta necesita los datos o la situación y, aparte (línea en blanco), la tarea.')
        pasos = len(re.findall(r'(?m)^\d+\. ', str(car[3])))
        if pasos < minimo or pasos < pasos_antes:
            out.append(f'- Nivel {k}: el desafío de diseño de la carpeta necesita pasos numerados: al menos {minimo} en esta misión y no menos que en el nivel anterior (tiene {pasos}).')
        pasos_antes = pasos
        if len(sol) != 4 or len(str(sol[2]).split()) < 10 or 'Un diseño posible' not in str(sol[3]) or 'Revisá' not in str(sol[3]):
            out.append(f'- Nivel {k}: la carpeta de Tecnología deja la solución explicada del trabajo técnico y, en el desafío, un diseño posible y preguntas para revisar ("Revisá").')
    con = sum(1 for N in M.get('niveles', {}).values() if N.get('carpeta'))
    if con >= 3 and len(tipos) < 3:
        out.append('- La carpeta de Tecnología tiene que usar al menos tres tipos distintos de trabajo técnico en la misión.')
    return out


def _sin_pdf_nuevo(ruta, M):
    # 26/11/2026: lo que tiene PDF va tal cual a Recursos; lo que tiene lección y no PDF, no lleva PDF. Las reglas del PDF no aplican.
    if os.path.relpath(os.path.abspath(ruta), os.path.dirname(AQUI)).replace('\\', '/') in existentes(): return True
    N = M.get('niveles') or {}
    return all((N.get(str(k)) or {}).get('leccion') for k in (1, 2, 3, 4))

def revisar(ruta, forzar=False):
    M = json.load(open(ruta, encoding='utf-8'))
    nivel = tipo_nivel(ruta, M); R = REGLAS[nivel]
    err, avi = [], []
    # 26/11/2026: en una misión existente el PDF ya está publicado y la lección lo reemplaza: no se le agrega texto.
    # Lo que es del PDF (secciones y carpeta) queda como aviso; lección, actividades y examen siguen frenando.
    err_pdf = avi if _sin_pdf_nuevo(ruta, M) else err
    # Carpeta de cada nivel: actividades propias del tema, se controlan siempre (26/11/2026)
    for k, N in sorted((M.get('niveles') or {}).items(), key=lambda x: int(x[0]) if str(x[0]).isdigit() else 0):
        if N.get('pdf_en_otra_mision'): continue
        cons = N.get('carpeta') or []; tags = [str(x).lower().strip() for x in (N.get('carpeta_nivel') or [])]
        sol = (N.get('soluciones') or {}).get('carpeta') or []
        d = f'nivel {k} · carpeta'
        if len(tags) != len(cons): err.append(f'{d}: "carpeta_nivel" tiene que tener una etiqueta por consigna ({len(cons)})'); continue
        if any(x not in NIVELES for x in tags): err.append(f'{d}: etiqueta inválida (vale recordar, aplicar, analizar o error)')
        for i, (c, tg) in enumerate(zip(cons, tags)):
            texto = c if isinstance(c, str) else (c or {}).get('consigna', '')
            if tg in PENSADAS and MEMORIA.search(texto): err.append(f'{d} {i + 1}: está como "{tg}" pero pide recordar un nombre o un sí/no')
            # 29/11/2026 (Gabriel): la carpeta NO se corrige; el alumno la hace en papel y la app solo muestra las soluciones.
            if not str(sol[i] if i < len(sol) else '').strip(): err.append(f'{d} {i + 1}: falta la solución en soluciones.carpeta')
        p = sum(t in PENSADAS for t in tags)
        if p < R['carpeta']: err.append(f'{d}: {p} consigna(s) pensada(s); el mínimo es {R["carpeta"]} (caso nuevo, causa y consecuencia, comparar o error típico)')
        if nivel != 'primeros' and 'error' not in tags: avi.append(f'{d}: ninguna consigna apunta a un error típico (regla del PDF)')
    for aviso in razonamiento_carpeta(ruta, M, nivel): err.append(aviso)
    for aviso in produccion_carpeta(ruta, M, nivel): err.append(aviso)
    for aviso in ingles_carpeta(ruta, M, nivel): err.append(aviso)
    for aviso in tecnologia_carpeta(ruta, M, nivel): err.append(aviso)
    for aviso in lengua_carpeta(ruta, M, nivel):
        err.append(aviso)
    for k, N in sorted((M.get('niveles') or {}).items()):
        for i, c in enumerate(N.get('carpeta') or []):
            t = c if isinstance(c, str) else (c or {}).get('consigna', '')
            if _carpeta_depende(t): err.append(f'nivel {k} · carpeta {i + 1}: no se entiende sola (depende de un dibujo, una tabla, el PDF u otro texto): «{str(t)[:80]}». Poné el caso o los datos en la consigna')
    # Actividades (niveles 1 a 4; el 5 es Relámpago)
    pens = 0
    for k, lista in (M.get('act') or {}).items():
        for j, q in enumerate(lista or []):
            n = revisar_pregunta(q, f'actividad {k}.{j + 1}', nivel, err, avi)
            if str(k) != '5' and n in PENSADAS: pens += 1
    # Cantidad fija (regla acordada): 4 actividades después de cada lección (niveles 1 a 4) y 4 generales (nivel 5)
    A = M.get('act') or {}
    for k in ['1', '2', '3', '4', '5']:
        cant = len(A.get(k) or A.get(int(k)) or [])
        if cant != 4: err.append(f'actividades del nivel {k}: hay {cant}; tienen que ser 4' + (' (las generales)' if k == '5' else ' (las que van después de la lección)'))
    if M.get('act') and pens < R['act']: err.append(f'actividades: {pens} pensada(s) en los niveles 1 a 4; el mínimo es {R["act"]}')
    # Nivel del libro (26/11/2026): misión de género con libro → nivel 5 «Libro: …», todo actividad sobre el libro (mínimo 4, pensadas)
    if 'libro' in M:
        LB = M.get('libro') or {}
        if not str(LB.get('titulo') or '').strip(): err.append('libro: falta el título del libro')
        la = LB.get('act') or []
        if len(la) < 4: err.append(f'libro: hay {len(la)} actividad(es) sobre el libro; tienen que ser 4 o más')
        lp = 0
        for j, q in enumerate(la):
            n = revisar_pregunta(q, f'libro {j + 1}', nivel, err, avi)
            if n in PENSADAS: lp += 1
        if la and lp < (len(la) + 1) // 2: err.append(f'libro: solo {lp} actividad(es) pensadas; al menos la mitad tienen que pensar el libro con lo aprendido del género')
    # Examen (banco del nivel jefe)
    ex = M.get('examen') or []
    if ex:
        pens = elec = no_elec_pens = 0
        for j, it in enumerate(ex):
            q = it[1] if isinstance(it, list) and len(it) > 1 else it
            n = revisar_pregunta(q, f'examen {j + 1}', nivel, err, avi)
            pens += n in PENSADAS; elec += q.get('t') in ELECCION
            no_elec_pens += (n in PENSADAS and q.get('t') not in ELECCION)
        if pens < R['examen']: err.append(f'examen: {pens} pregunta(s) pensada(s) de {len(ex)}; el mínimo es {R["examen"]}')
        if elec > R['eleccion_max'] * len(ex): err.append(f'examen: {elec} de {len(ex)} son opción múltiple o V/F; el tope es {int(R["eleccion_max"] * 100)} %')
        if no_elec_pens < R['examen_no_eleccion_pensada']: err.append('examen: falta al menos 1 pregunta pensada que no sea de elegir (keywords, numeric, short_answer, classify, ordering…)')
    # VARIEDAD DE TIPOS (regla del 23/11/2026, solo misiones nuevas): actividades (niveles 1 a 4) + examen.
    # Ningún tipo de pregunta puede pasar del tope, y tiene que haber un mínimo de tipos distintos.
    if forzar or os.path.relpath(os.path.abspath(ruta), os.path.dirname(AQUI)).replace('\\', '/') not in existentes():
        V = {'avanzado': (.40, 5), 'medio': (.50, 4), 'primeros': (.60, 3)}[nivel]
        ts = [q.get('t') for k, l in (M.get('act') or {}).items() if str(k) != '5' for q in (l or [])]
        ts += [(it[1] if isinstance(it, list) and len(it) > 1 else it).get('t') for it in (M.get('examen') or [])]
        if ts:
            c = {}
            for t in ts: c[t] = c.get(t, 0) + 1
            top = max(c, key=c.get)
            if c[top] > V[0] * len(ts): err.append(f'variedad: «{top}» es {c[top]} de {len(ts)} preguntas (más del {int(V[0] * 100)} %); usá otros tipos (ordenar, unir, clasificar, completar, tocá el texto, fichas, numérica, palabras clave, crucigrama, sopa…)')
            if len(c) < V[1]: err.append(f'variedad: solo {len(c)} tipos de pregunta distintos; el mínimo es {V[1]}')
    # TODAS LAS ACTIVIDADES VARÍAN (regla del 28/11/2026): cada grupo (cada nivel y las generales). Las ya hechas solo reciben aviso.
    pendiente = os.path.relpath(os.path.abspath(ruta), os.path.dirname(AQUI)).replace('\\', '/') in actividades_pendientes()
    for aviso in variedad_actividades(M, nivel) + variedad_interactiva(M): (avi if pendiente else err).append(aviso)
    # PROFUNDIDAD Y NO REPETICIÓN (mismo control, solo misiones nuevas)
    if forzar or os.path.relpath(os.path.abspath(ruta), os.path.dirname(AQUI)).replace('\\', '/') not in existentes():
        try: revisar_profundidad(ruta, M, nivel, err, avi, forzar=True)
        except Exception as ex: avi.append(f'profundidad: no se pudo revisar ({ex})')
    return nivel, err, avi

def main():
    args = sys.argv[1:]
    informe = '--todas' in args
    if informe:
        base = os.path.join(os.path.dirname(AQUI), 'contenido')
        args = sorted(os.path.relpath(os.path.join(r, f), os.path.dirname(AQUI)) for r, _, fs in os.walk(base) for f in fs if re.fullmatch(r'mision-\d+\.json', f))
    # Regla 26/11/2026: lección, actividades, examen y carpeta se controlan SIEMPRE, también en misiones existentes.
    # Lo único que se saltea en las existentes son las clases animadas (ver revisar_clases).
    viejas = set()
    frenar = False
    for ruta in args:
        rel = ruta.replace('\\', '/')
        if rel in viejas: print(f'{rel}: misión anterior a la regla, no se revisa'); continue
        nivel, err, avi = revisar(ruta, forzar=True)
        if err:
            frenar = True
            print(f'\n✗ {rel} ({nivel}): {len(err)} problema(s) — NO se carga')
            for e in err: print('   -', e)
        else:
            print(f'✓ {rel} ({nivel}): cumple la regla de calidad')
        for a in avi: print('   (aviso)', a)
    sys.exit(1 if frenar and not informe else 0)

if __name__ == '__main__':
    main()
