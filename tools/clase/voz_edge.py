# -*- coding: utf-8 -*-
"""Genera la voz de una clase animada como AUDIO (voces neuronales de Microsoft vía edge-tts, gratis).
Lee las frases de tools/clase/lecciones/<slug>.json y guarda tools/clase/voz/<leccion>.json con un mp3 por frase
y el momento de cada palabra (para los subtítulos). No repite frases que ya tienen audio con la misma voz.
Lo corre GitHub Actions (.github/workflows/voz-clases.yml). Variables: VOZ (es-MX-JorgeNeural), RATE (+8%)."""
import variar, asyncio, base64, glob, hashlib, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neutro import convertir, argentino
import edge_tts

VOZ = os.environ.get('VOZ', 'es-MX-JorgeNeural')
RATE = os.environ.get('RATE', '+25%')
AQUI = os.path.dirname(os.path.abspath(__file__))


U = 'cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve'.split()
D = {3: 'treinta', 4: 'cuarenta', 5: 'cincuenta', 6: 'sesenta', 7: 'setenta', 8: 'ochenta', 9: 'noventa'}
C = ['', 'ciento', 'doscientos', 'trescientos', 'cuatrocientos', 'quinientos', 'seiscientos', 'setecientos', 'ochocientos', 'novecientos']


def _menos_de_mil(n):
    if n == 100: return 'cien'
    c, r = divmod(n, 100); out = [C[c]] if c else []
    if r:
        if r < 30: out.append(U[r])
        else:
            d, u = divmod(r, 10); out.append(D[d] + (' y ' + U[u] if u else ''))
    return ' '.join(out)


def en_letras(n):  # 4205 -> cuatro mil doscientos cinco
    if n < 1000: return U[n] if n < 30 else _menos_de_mil(n)
    if n < 1_000_000:
        m, r = divmod(n, 1000)
        pre = 'mil' if m == 1 else re.sub(r'uno$', 'ún', en_letras(m)).replace('veintiún', 'veintiún') + ' mil'
        return pre + (' ' + en_letras(r) if r else '')
    m, r = divmod(n, 1_000_000)
    pre = 'un millón' if m == 1 else re.sub(r'uno$', 'ún', en_letras(m)) + ' millones'
    return pre + (' ' + en_letras(r) if r else '')


LETRA = {'M': 'eme', 'D': 'de', 'C': 'ce', 'L': 'ele', 'X': 'equis', 'V': 've', 'I': 'i'}


def decir_numeros(s):
    s = re.sub(r'\b[MDCLXVI]{2,}\b', lambda m: ', '.join(LETRA[c] for c in m.group(0)), s)  # romanos: letra por letra
    def num(m):
        n = int(m.group(0).replace('.', ''))
        sig = s[m.end():m.end() + 3]
        w = en_letras(n)
        return 'un' if n == 1 and re.match(r' (?![yoeu]\b|[a-z]\b)[a-záéíóú]', sig) else w  # "1 grupo" -> "un grupo"
    return re.sub(r'\d{1,3}(?:\.\d{3})+(?!\d)|\d+', num, s)


ORD = {2: 'medio', 3: 'tercio', 4: 'cuarto', 5: 'quinto', 6: 'sexto', 7: 'séptimo', 8: 'octavo', 9: 'noveno', 10: 'décimo'}


def fraccion(m):  # 3/4 -> tres cuartos · 1/2 -> un medio · 5/12 -> cinco doceavos
    a, b = int(m.group(1)), int(m.group(2))
    if b == 1 or ' ' in en_letras(b) and b not in (100, 1000):
        return en_letras(a) + ' sobre ' + en_letras(b)
    den = ORD.get(b) or {100: 'centésimo', 1000: 'milésimo'}.get(b) or (en_letras(b) + 'avo')
    return ('un ' + den) if a == 1 else (en_letras(a) + ' ' + den + 's')


# Nombres extranjeros: cómo se dicen en castellano (solo cambia la voz, no el subtítulo)
PRONUNCIA = {'Arusha': 'Arusha', 'Bangladesh': 'Bangladésh', 'Jujuy': 'Jujúi', 'Schengen': 'Shéngen', 'Tawantinsuyu': 'Tauantinsúyu', 'Wittenberg': 'Vítemberg', 'Worms': 'Vorms', 'Knox': 'Nox', 'Lucy': 'Lúsi', 'Lamarck': 'Lamárk', 'Darwin': 'Dárguin', 'Cuvier': 'Cuvié', 'Lyell': 'Láiel', 'Mendel': 'Méndel', 'John Snow': 'Yon Snóu', 'Snow': 'Snóu', 'Mary Shelley': 'Méri Shéli', 'Walton': 'Uálton', 'Shelley': 'Shéli', 'Mary': 'Méri', 'Čapek': 'Chápek', 'Karel': 'Kárel', 'Asimov': 'Ásimov', 'H. G. Wells': 'Ache Ge Uéls', 'Wells': 'Uéls', 'Gilgamesh': 'Guílgamesh', 'Beowulf': 'Béovulf', 'Grendel': 'Gréndel', 'Dashiell Hammett': 'Dáshil Jámet', 'Dashiell': 'Dáshil', 'Hammett': 'Jámet', 'Sherlock Holmes': 'Shérlok Jolms', 'Holmes': 'Jolms', 'Watson': 'Uátson', 'Conan Doyle': 'Conan Doil', 'Oscar Wilde': 'Óscar Uáild', 'Wilde': 'Uáild', 'Baker Street': 'Béiker Strit', 'Canterville': 'Cánterwil', 'Jabez Wilson': 'Yábez Uílson', 'Wilson': 'Uílson', 'John Clay': 'Yon Cléi', 'Clay': 'Cléi', 'Spaulding': 'Spólding', 'Edgar Allan Poe': 'Édgar Álan Pou', 'Poe': 'Pou', 'Dupin': 'Dipán', 'Agatha Christie': 'Ágata Cristi', 'Poirot': 'Puaró', 'Walsh': 'Uolsh', 'Morgue': 'Morg', 'Bioy': 'Bióy', 'Arthur': 'Ártur', 'Greenwich': 'Grínich', 'Ushuaia': 'Ushuáia', 'Washington': 'Guáshington', 'Erythrina': 'Eritrína', 'Australopithecus': 'Australopitécus', 'Deshielo': 'Desyélo', 'deshielo': 'desyélo', 'crista-galli': 'crista gali'}
def pronuncia(s):
    for a, b in PRONUNCIA.items(): s = re.sub(r'\b' + re.escape(a) + r'\b', b, s)
    return s

def sin_huecos(s):  # un hueco para completar («___») se dice como una pausa, nunca «guion bajo»
    return re.sub(r'\s*_{2,}\s*', ' … ', s)


def limpio(s):  # igual que en el reproductor: lo que se DICE
    s = pronuncia(sin_huecos(s.replace('*', '')))
    s = re.sub(r'\b(\d+) (?=\d+/\d+)', r'\1 y ', s)  # 1 3/4 -> 1 y tres cuartos
    s = re.sub(r'\b(\d+)/(\d+)\b', fraccion, s)
    s = re.sub(r'(\d),(0*)(?=\d)', lambda m: m.group(1) + ' coma ' + 'cero ' * len(m.group(2)), s)  # 0,075 -> 0 coma cero 75
    s = re.sub(r'\s*−\s*', ' menos ', s)
    s = re.sub(r'\s*÷\s*', ' dividido ', s)
    s = re.sub(r'\s*%', ' por ciento', s)
    s = s.replace('°', ' grados').replace('′', ' minutos')
    s = re.sub(r'\s*=\s*', ' igual a ', s)
    s = re.sub(r'(\d)([a-zA-Z])\b', r'\1 \2', s)  # 3n -> 3 n
    s = re.sub(r'\s*\+\s*', ' más ', s)
    s = re.sub(r'\s*×\s*', ' por ', s)
    return decir_numeros(s.replace('\\u2026', '…')).strip()


# INGLÉS: lo que va entre {llaves} en una frase de voz lo dice una voz nativa en inglés, más lento.
VOZ_INGLES = 'en-US-JennyNeural'
RATE_INGLES = os.environ.get('RATE_INGLES', '-18%')


def tramos(s):  # 'Se dice {I am twelve}.' -> [(False, 'Se dice'), (True, 'I am twelve.')]
    out = []
    for i, x in enumerate(re.split(r'\{([^{}]*)\}', s)):
        en = i % 2 == 1
        t = sin_huecos(x.replace('*', '')).strip() if en else limpio(x)
        if not re.search(r'\w', t):  # solo signos: se pegan al tramo anterior (conserva la entonación de la pregunta)
            if out and t: out[-1] = (out[-1][0], out[-1][1] + t)
            continue
        out.append((en, t))
    return out


def frases(L):  # cada frase: texto, o lista de tramos si tiene partes en inglés
    return [[tramos(x) if '{' in x else limpio(x) for x in e['voz']] for e in L['escenas']]


VOZ_NEUTRA = {'naturales': 'es-MX-DaliaNeural', 'lengua': 'es-CO-GonzaloNeural', 'sociales': 'es-US-AlonsoNeural', 'otra': 'es-MX-JorgeNeural'}  # versión neutra (alumnos de otros países)
VOZ_MATERIA = {'naturales': 'es-AR-ElenaNeural', 'lengua': 'es-AR-TomasNeural', 'sociales': 'es-UY-MateoNeural'}  # cada materia con su voz (Matemática: Jorge)


def voz_de(L, neutra=False):
    m = (L.get('materia') or '').lower()
    if neutra:
        if L.get('voz_neutra'): return L['voz_neutra']
        if 'natural' in m or 'biolog' in m: return VOZ_NEUTRA['naturales']
        if 'lengua' in m or 'literatura' in m: return VOZ_NEUTRA['lengua']
        if 'social' in m or 'historia' in m or 'geograf' in m: return VOZ_NEUTRA['sociales']
        return VOZ_NEUTRA['otra']
    if L.get('voz'): return L['voz']
    if 'natural' in m or 'biolog' in m: return VOZ_MATERIA['naturales']
    if 'lengua' in m or 'literatura' in m: return VOZ_MATERIA['lengua']
    if 'social' in m or 'historia' in m or 'geograf' in m: return VOZ_MATERIA['sociales']
    return VOZ


async def tts(texto, voz=None, rate=None, fines=None):
    try:
        c = edge_tts.Communicate(texto, voz or VOZ, rate=rate or RATE, boundary='WordBoundary')
    except TypeError:
        c = edge_tts.Communicate(texto, voz or VOZ, rate=rate or RATE)
    audio, w = b'', []
    async for ch in c.stream():
        if ch['type'] == 'audio':
            audio += ch['data']
        elif ch['type'] == 'WordBoundary':
            w.append(round(ch['offset'] / 10000))  # en milisegundos
            if fines is not None: fines.append(round((ch['offset'] + ch.get('duration', 0)) / 10000))
    if not audio:
        raise RuntimeError('sin audio para: ' + texto)
    return {'a': base64.b64encode(audio).decode(), 'w': w}


BYTES_MS, CUADRO = 6, 144  # el audio es mp3 de 48 kbps y 24 kHz: 6 bytes por milisegundo, cuadros de 144 bytes


async def tts_tramos(partes, voz):  # une los tramos en castellano e inglés en un solo audio por frase
    audio, w = b'', []
    for i, (en, texto) in enumerate(partes):
        fines = []
        r = await tts(texto, VOZ_INGLES if en else voz, RATE_INGLES if en else RATE, fines)
        a = base64.b64decode(r['a'])
        if i < len(partes) - 1 and fines:  # se recorta el silencio final para que no quede cortado al hablar
            a = a[:min(len(a), (fines[-1] + 220) * BYTES_MS // CUADRO * CUADRO)]
        corrido = len(audio) // BYTES_MS
        w += [corrido + x for x in r['w']]
        audio += a
    return {'a': base64.b64encode(audio).decode(), 'w': w}


PARALELO = int(os.environ.get('VOZ_PARALELO', '4'))  # frases que se graban a la vez
INICIO = time.time(); MINUTOS = float(os.environ.get('VOZ_MINUTOS', '0') or 0)  # tope de tiempo por corrida (0 = sin tope)
PENDIENTES = []


async def grabar(L, nombre, suf, vz):
    destino = os.path.join(AQUI, 'voz', nombre + suf + '.json')
    cache = {}
    for v in {nombre + '.json', nombre + '.neutro.json'}:  # se reusan frases iguales entre las dos versiones (misma voz)
        pv = os.path.join(AQUI, 'voz', v)
        if os.path.exists(pv): cache.update({f.get('h'): f for esc in json.load(open(pv)) for f in esc if isinstance(f, dict)})
    F = frases(L)
    res, nuevas = [], 0
    # se graban EN PARALELO (de a PARALELO frases a la vez): mismo audio, mismo orden, mucho más rápido
    sem = asyncio.Semaphore(PARALELO)
    async def grabar_una(t):
        async with sem:
            for intento in range(6):
                try:
                    return await (tts_tramos(t, vz) if isinstance(t, list) else tts(t, vz))
                except Exception as e:
                    if intento == 5: raise
                    await asyncio.sleep(5 * (intento + 1))  # Microsoft a veces corta por muchos pedidos seguidos
    pedidos = {}  # hash -> tarea (una frase repetida se graba una sola vez)
    for esc in F:
        fila = []
        for t in esc:
            clave = t if isinstance(t, str) else VOZ_INGLES + RATE_INGLES + json.dumps(t, ensure_ascii=False)
            h = hashlib.md5((vz + RATE + clave).encode()).hexdigest()[:12]
            if h in cache:
                fila.append(cache[h])
            else:
                if MINUTOS and time.time() - INICIO > MINUTOS * 60:
                    PENDIENTES.append(nombre + suf); return
                if h not in pedidos: pedidos[h] = asyncio.ensure_future(grabar_una(t))
                fila.append(h)
        res.append(fila)
    hechos = dict(zip(pedidos, await asyncio.gather(*pedidos.values())))
    for h, r in hechos.items(): r['h'] = h
    nuevas = len(hechos)
    res = [[hechos[f] if isinstance(f, str) else f for f in fila] for fila in res]
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    json.dump(res, open(destino, 'w'), separators=(',', ':'))
    print(nombre + suf, ':', sum(len(e) for e in F), 'frases,', nuevas, 'nuevas, voz', vz, RATE)


async def una(src_path):
    crudo = json.load(open(src_path, encoding='utf-8'))
    nombre = crudo.get('slug') or os.path.basename(src_path)[:-5]
    L = argentino(crudo); variar.preparar(L)
    N = convertir(crudo); variar.preparar(N)  # versión en español neutro, con sus partes "neutro"
    await grabar(L, nombre, '', voz_de(L))
    await grabar(N, nombre, '.neutro', voz_de(L, True))


async def main():
    for p in (sys.argv[1:] or sorted(glob.glob(os.path.join(AQUI, 'lecciones', '*.json')))):
        try:
            await una(p)
        except Exception as e:  # una clase que falla no frena a las demás: queda sin voz y se graba en la próxima corrida
            print('ERROR', os.path.basename(p), ':', e)
    marca = os.path.join(AQUI, 'voz', '.pendiente')
    if PENDIENTES:
        open(marca, 'w').write('\n'.join(PENDIENTES)); print('Quedan para la próxima corrida:', len(PENDIENTES))
    elif os.path.exists(marca): os.remove(marca)

asyncio.run(main())
