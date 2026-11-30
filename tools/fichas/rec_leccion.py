"""Actividades armadas SOLO con los ejercicios de la propia lección (sirven para cualquier materia y año de Medio).
La relación con la lección está dada por construcción: cada pregunta, opción y respuesta sale de la lección.
En 1º y 2º la pregunta la lee quien acompaña; el chico encierra, pinta, dibuja, pega, traza o escribe poco.
Una misma pregunta no se usa dos veces en la ficha (L.usados)."""
import re
from base import *
from datos import sin_marcas, EMO
from registro import recurso
from comun import desordenar
import letras

NOMBRES = {'l-encerrar', 'l-decidir', 'l-dibujar', 'l-escribir', 'l-recortar', 'l-repasar', 'l-unir', 'l-elegir-numero', 'l-si-no', 'l-resultado', 'l-decir', 'l-escribir-bien-la-oracion'}
PANTALLA = re.compile(r'\[\[|AUDIO|PANTALLA|ARRASTR|LA CLASE|MEMOR|T[OÓ]CAL|(?<![A-ZÁÉÍÓÚa-záéíóú])(TOCÁ|Tocá|tocá)(?![A-Za-záéíóú])', re.I if False else 0)
PANTALLA_ = re.compile(r'audio|pantalla|arrastr|la clase|memor|escuch[aá](?!\w)', re.I)
# preguntas que solo se entienden junto con otra: sueltas no tienen sentido
DEPENDE = re.compile(r'^¿?\s*Y\s|ORACI[OÓ]N \d|\b(ANTERIOR PREGUNTA|LO MISMO|EL MISMO CUENTO)\b', re.I)

def en_pantalla(q): return bool(PANTALLA.search(q) or PANTALLA_.search(q))

def en_papel(L, q):
    """Saca la marca del juego de pantalla; la pregunta queda igual."""
    return re.sub(r'\[\[(?:memorama|sopa|comparar|ruleta|crucigrama)[^\]]*\]\]\s*', '', str(q or ''))

SINO = {'SI', 'SÍ', 'NO', 'VERDADERO', 'FALSO', 'BIEN', 'MAL', 'ESTÁ BIEN', 'ESTÁ MAL'}

def limpio(s): return re.sub(r'\s+', ' ', EMO.sub('', sin_marcas(s))).strip()
def emos(s): return [e for e in EMO.findall(sin_marcas(s))]
def hay_dibujos(s): return all(archivo(e) for e in emos(s))

def pozo(L):
    """Todos los ejercicios de la lección que se pueden hacer en papel."""
    if getattr(L, '_pozo', None) is not None: return L._pozo
    out = []
    igual = lambda t: re.sub(r'[^A-Z0-9ÁÉÍÓÚÑ]', '', t.upper())
    def suma(q, ok, ops=None, vf=None):
        q = en_papel(L, q)
        if not q or ok in (None, '') or en_pantalla(q) or not hay_dibujos(q): return
        qq = limpio(q)
        if not qq or any(igual(o['q']) == igual(qq) and o['emos'] == emos(q) for o in out): return
        out.append(dict(id=len(out), q=qq, emos=emos(q), ok=str(ok).strip(), ops=ops, vf=vf))
    for a in L.A:
        r, o, p = a.get('r') or {}, a.get('o'), a.get('p', '')
        if a['t'] == 'multiple_choice' and isinstance(o, list) and r.get('correcta') in o and len({(limpio(str(x)).upper(), ''.join(emos(str(x)))) for x in o}) == len(o) and all(isinstance(x, str) and hay_dibujos(x) and not en_pantalla(x) for x in o):
            suma(p, r['correcta'], o)
        elif a['t'] in ('numeric', 'short_answer') and r.get('acepta'): suma(p, r['acepta'][0])
        elif a['t'] == 'true_false' and str(r.get('correcta', '')).upper()[:1] in 'VF' and r.get('correcta'): suma(p, str(r['correcta']).upper(), vf=True)
    for a in L.A:          # cada par de un «uní» y cada opción de un «elegí varias» también es un ejercicio de la lección
        r, o, p = a.get('r') or {}, a.get('o'), en_papel(L, a.get('p', ''))
        if en_pantalla(p) or not limpio(p): continue
        base_ = limpio(p).rstrip('.')
        previo = ' '.join(f for f in re.split(r'(?<=[.!?])\s+', limpio(p)) if not re.match(r'(?i)\s*¿?(un[ií]|relacion)', f))
        if a['t'] == 'matching' and isinstance(o, dict):
            par = r.get('pares', {}); der = list({(limpio(str(v)).upper(), ''.join(emos(str(v)))): v for v in par.values()}.values())
            d_de = lambda d: next((v for v in der if limpio(v).upper() == limpio(d).upper() and emos(v) == emos(d)), d)
            if len(der) >= 2 and all(isinstance(v, str) and hay_dibujos(v) for v in der):
                for iz, d in par.items():
                    d = d_de(d)
                    if hay_dibujos(iz): suma(f'{previo} ¿Cuál va con «{iz}»?'.strip(), d, [d] + [v for v in der if v != d][:2])
        elif a['t'] == 'multi_select' and isinstance(o, list) and isinstance(r.get('correctas'), list):
            for v in o:
                if isinstance(v, str) and hay_dibujos(v) and limpio(v): suma(f'La consigna es «{base_}». ¿Va {limpio(v)}?', 'SÍ' if v in r['correctas'] else 'NO', ['SÍ', 'NO'])
    qs = L.V.get('carpeta') or []; sol = (L.V.get('soluciones') or {}).get('carpeta') or []; res = L.V.get('respuestas_carpeta') or []
    for i, q in enumerate(qs):
        if not isinstance(q, str) or DEPENDE.search(q) or len(limpio(q).split()) <= 4: continue
        ok = (res[i][0] if i < len(res) and isinstance(res[i], list) and res[i] else None) or (sol[i] if i < len(sol) and isinstance(sol[i], str) else None)
        suma(q, ok)
    L.rng_pozo = __import__('random').Random(L.clave); L.rng_pozo.shuffle(out)
    L._pozo = out; return out

def libres(L, cond, n, minimo):
    n = max(minimo, min(n, len(pozo(L)) // 4))          # reparte los ejercicios para que alcancen para varias actividades
    veces = getattr(L, 'veces', {})
    el = [x for x in pozo(L) if x['id'] not in getattr(L, 'usados', set()) and cond(x)]
    el = sorted(el, key=lambda x: veces.get(x['id'], 0))[:n]          # primero las que todavía no están en la ficha
    return el if len(el) >= minimo else None

def corta(t, palabras=3, largo=22):
    s = limpio(t); return bool(s or emos(t)) and len(s.split()) <= palabras and len(s) <= largo

def figuras(es, mm=10): return ''.join(img(e, mm) for e in es[:8])
def opcion(L, t):
    return figuras(emos(t), 9) + (f'<b>{esc(L.M(limpio(t)))}</b>' if limpio(t) else '')
def num(i): return f'<b class="nn">{i}</b>'
def leer(intro, filas): return intro + '\n' + '\n'.join(f'{i}) {f}' for i, f in enumerate(filas, 1))
def enunciado(L, x, i):
    """En 3º en adelante la pregunta va impresa; en 1º y 2º solo el número y sus dibujos."""
    q = f'<span>{esc(x["q"])}</span>' if L.ciclo == 2 else ''
    return f'<p>{num(i)}{q}{figuras(x["emos"])}</p>'
def armar(L, nombre, verbo, orden, adulto, h, items):
    a = Act(nombre, verbo, L.M(orden), adulto, h); a.items = {x['id'] for x in items}
    return a
def nota(L, que, items, extra=None):
    if L.ciclo == 2: return que
    return leer(f'lea cada pregunta en voz alta; {que}', [x['q'] + (extra[k] if extra else '') for k, x in enumerate(items)])

@recurso('l-encerrar', 'todas', (1, 2), 'encerrar', 2)
def l_encerrar(L):
    def ok(x):
        return x['ops'] and 2 <= len(x['ops']) <= 4 and all(corta(o, 3 if L.ciclo == 1 else 12, 22 if L.ciclo == 1 else 80) for o in x['ops'])
    it = libres(L, ok, 3, 2)
    if not it: return None
    while L.ciclo == 1 and len(it) > 1 and sum(len(limpio(o).split()) for x in it for o in x['ops']) > 22: it = it[:-1]
    h = ''
    for i, x in enumerate(it, 1):
        h += f'<div class="preg">{enunciado(L, x, i)}<div>' + ''.join(f'<span class="globo">{opcion(L, o)}</span>' for o in desordenar(L, x['ops'])) + '</div></div>'
    return armar(L, 'l-encerrar', 'encerrar', 'Encerrá la respuesta.', nota(L, 'que encierre una opción.', it), h, it)

@recurso('l-decidir', 'todas', (1, 2), 'decidir', 2)
def l_decidir(L):
    it = libres(L, lambda x: x['vf'] or (x['ops'] and not all(limpio(o).upper() in SINO for o in x['ops'])), 4, 2)
    if not it: return None
    bien = [True, False] * 2; L.rng.shuffle(bien)
    props = []
    for k, x in enumerate(it):
        if x['vf']: props.append(None); continue
        o = x['ok'] if bien[k] else L.rng.choice([o for o in x['ops'] if o != x['ok']])
        props.append(o)
    if L.ciclo == 1:
        if any(p is not None and not limpio(p) for p in props): return None
        h = '<div class="caritas">' + ''.join(f'<div>{num(i)}{figuras(x["emos"], 8)}<span>{img("🙂", 14)}{img("🙁", 14)}</span></div>' for i, x in enumerate(it, 1)) + '</div>'
        filas = [x['q'] if p is None else f'{x["q"]} Respuesta: {limpio(p)}.' for x, p in zip(it, props)]
        return armar(L, 'l-decidir', 'pintar', '¿Está bien? Pintá.', leer('lea en voz alta; carita contenta: está bien; carita triste: está mal.', filas), h, it)
    h = ''
    for i, (x, p) in enumerate(zip(it, props), 1):
        frase = x['q'] + ('' if p is None else f' → {limpio(p)}')
        h += f'<div class="vf"><span>V</span><span>F</span><p>{esc(frase)}</p></div>'
    return armar(L, 'l-decidir', 'encerrar', 'Marcá V si está bien y F si no.', 'pídale que explique por qué.', h, it)

NO_DIBUJABLE = re.compile(r'^¿?\s*(CU[AÁ]NT|CU[AÁ]L ES LA (PRIMERA|[UÚ]LTIMA))|RAZ[OÓ]N|EST[AÁ] BIEN|EST[AÁ] MAL|LETRA|VOCAL|S[IÍ]LABA|SUENA|PALABRA| O |SE DICE|DEC[IÍ]|DICE|DEBAJO|NOMBRE|N[UÚ]MERO|ESCRIB|SERIE', re.I)
@recurso('l-dibujar', 'todas', (1,), 'dibujar', 2)
def l_dibujar(L):
    if L.materia in ('matematica', 'ingles'): return None
    it = libres(L, lambda x: not x['vf'] and x['ok'].upper().strip(' .') not in SINO and not NO_DIBUJABLE.search(x['q']) and not re.fullmatch(r'[\d.$ ]+|.', x['ok']), 2, 1)
    if not it: return None
    h = '<div class="dos">' + ''.join(f'<div class="marco">{num(i)}{figuras(x["emos"])}<div class="dib"></div></div>' for i, x in enumerate(it, 1)) + '</div>'
    return armar(L, 'l-dibujar', 'dibujar', 'Escuchá y dibujá.', nota(L, 'que responda dibujando y lo cuente.', it), h, it)

def para_escribir(x):
    s = limpio(x['ok']).strip(' .')
    return not x['ops'] and not x['vf'] and (re.fullmatch(r'\$?\s?[\d.]{1,7}', s) or (len(s.split()) == 1 and len(s) <= 10))

@recurso('l-escribir', 'todas', (1, 2), 'completar', 2)
def l_escribir(L):
    corto2 = lambda x: para_escribir(x) or (L.grado == 2 and not x['vf'] and not x['ops'] and len(limpio(x['ok']).split()) <= 5 and len(limpio(x['ok'])) <= 32)
    it = libres(L, (corto2 if L.ciclo == 1 else lambda x: not x['vf'] and not x['ops']), 3, 1)
    if not it: return None
    if L.ciclo == 1:
        h = ''.join(f'<div class="escr{"" if para_escribir(x) else " largo"}">{num(i)}<div class="figs">{figuras(x["emos"])}</div><span></span></div>' for i, x in enumerate(it, 1))
    else:
        h = ''.join(f'<div class="preg">{enunciado(L, x, i)}<div class="renglon" style="height:11mm"></div></div>' for i, x in enumerate(it, 1))
    return armar(L, 'l-escribir', 'escribir', 'Escuchá y escribí.' if L.ciclo == 1 else 'Resolvé y escribí.', nota(L, 'que escriba la respuesta en el recuadro.', it), h, it)

@recurso('l-recortar', 'todas', (1, 2), 'recortar', 2)
def l_recortar(L):
    vistos = []
    def ok(x):
        s = limpio(x['ok']).upper().strip(' .'); clave = s + ''.join(emos(x['ok']))
        if x['vf'] or not clave or s in SINO or clave in vistos or not corta(x['ok'], 3 if L.ciclo == 1 else 8, 20 if L.ciclo == 1 else 60): return False
        vistos.append(clave); return True
    it = libres(L, ok, 3, 2)
    if not it: return None
    h = ''.join(f'<div class="pegar">{num(i)}<div>' + (f'<span>{esc(x["q"])}</span>' if L.ciclo == 2 else '') + f'{figuras(x["emos"])}</div><i></i></div>' for i, x in enumerate(it, 1))
    cartas = desordenar(L, [x['ok'] for x in it])
    h += '<div class="corte">' + ''.join(f'<span>{opcion(L, c.strip(" ."))}</span>' for c in cartas) + '</div>'
    return armar(L, 'l-recortar', 'recortar', 'Recortá y pegá.', nota(L, 'que pegue cada respuesta en su número; lean juntos las tarjetas.', it), h, it)

@recurso('l-repasar', 'todas', (1,), 'trazar', 2)
def l_repasar(L):
    def ok(x):
        s = limpio(x['ok']).upper().strip(' .')
        return not x['vf'] and s not in SINO and s.isalpha() and len(s) <= 8 and letras.se_puede(s)
    it = libres(L, ok, 2, 1)
    if not it: return None
    h = ''
    for i, x in enumerate(it, 1):
        w = limpio(x['ok']).upper().strip(' .'); paso = 31
        g = linea(0, 4, 680, 4, 1, '#999') + linea(0, 52, 680, 52, 1, '#999'); px = 44; modelo = True
        g += circ(18, 28, 14) + txt(18, 34, i, 17)
        for _ in range(3):
            if px + len(w) * paso > 678: break
            for c in w: g += letras.glifo(c, px, 9, .42, modelo, punto=False); px += paso
            px += 26; modelo = False
        h += (f'<div class="figs">{figuras(x["emos"], 8)}</div>' if x['emos'] else '') + svg(680, 62, g)
    return armar(L, 'l-repasar', 'escribir', 'Escuchá y repasá la respuesta.', nota(L, 'esa es la respuesta: que la diga mientras la repasa.', it), h, it)

@recurso('l-unir', 'todas', (2,), 'unir', 2)
def l_unir(L):
    vistos = set()
    def ok(x):
        s = limpio(x['ok']).upper()
        if x['vf'] or s in SINO or s in vistos or len(s) > 40 or len(x['q']) > 80: return False
        vistos.add(s); return True
    it = libres(L, ok, 4, 3)
    if not it: return None
    der = desordenar(L, [limpio(x['ok']) for x in it])
    h = ''.join(f'<div class="fu"><div class="a"><span>{esc(x["q"])}</span>{figuras(x["emos"], 8)}<i></i></div><div class="z"><i></i>{esc(d)}</div></div>' for x, d in zip(it, der))
    return armar(L, 'l-unir', 'unir', 'Uní cada pregunta con su respuesta.', 'que lea todas antes de unir.', f'<div class="unir">{h}</div>', it)

@recurso('l-elegir-numero', 'todas', (1,), 'elegir', 2)
def l_elegir_numero(L):
    it = libres(L, lambda x: x['ops'] and 2 <= len(x['ops']) <= 4 and all(limpio(o) for o in x['ops']), 3, 1)
    if not it: return None
    h, filas = '<div class="caritas">', []
    for i, x in enumerate(it, 1):
        ops = desordenar(L, x['ops'])
        h += f'<div>{num(i)}{figuras(x["emos"], 8)}<span>' + ''.join(f'<em class="op">{k}</em>' for k in range(1, len(ops) + 1)) + '</span></div>'
        filas.append(x['q'] + ' ' + '  '.join(f'[{k}] {limpio(o)}' for k, o in enumerate(ops, 1)))
    return armar(L, 'l-elegir-numero', 'pintar', 'Escuchá y pintá el número.', leer('lea la pregunta y cada opción con su número; que pinte el de la respuesta.', filas), h + '</div>', it)

def tope(L):
    """Cuántas veces puede estar una pregunta en una ficha: una; si la lección tiene pocas, dos y en actividades distintas."""
    return 1 if len(pozo(L)) >= 8 else 2

@recurso('l-si-no', 'todas', (1, 2), 'responder', 2)
def l_si_no(L):
    it = libres(L, lambda x: not x['ops'] and not x['vf'] and x['ok'].upper().strip(' .') in ('SI', 'SÍ', 'NO'), 3, 1)
    if not it: return None
    h = '<div class="caritas">' + ''.join(f'<div>{num(i)}{figuras(x["emos"], 8)}<span><em class="op">SÍ</em><em class="op">NO</em></span></div>' for i, x in enumerate(it, 1)) + '</div>'
    if L.ciclo == 2: h = ''.join(f'<div class="vf"><span>SÍ</span><span>NO</span><p>{esc(x["q"])}</p></div>' for x in it)
    return armar(L, 'l-si-no', 'pintar', '¿Sí o no? Pintá.', nota(L, 'que pinte SÍ o NO y diga por qué.', it), h, it)

def entero(t):
    s = limpio(t).strip(' .$').replace('.', '')
    return int(s) if s.isdigit() else None

@recurso('l-resultado', 'todas', (1, 2), 'buscar', 2)
def l_resultado(L):
    it = libres(L, lambda x: not x['ops'] and not x['vf'] and entero(x['ok']) is not None, 3, 2)
    if not it: return None
    h = ''
    for i, x in enumerate(it, 1):
        v = entero(x['ok']); paso = 1 if v < 20 else 10 if v < 200 else 100
        posibles = list(dict.fromkeys([v - paso, v + paso, v + 2 * paso, v - 2 * paso, v + 1, v - 1]))
        otros = L.rng.sample([n for n in posibles if n >= 0 and n != v and (L.grado > 1 or n <= 100)], 2)
        ops = desordenar(L, [v] + otros)
        h += f'<div class="preg">{enunciado(L, x, i)}<div>' + ''.join(f'<span class="globo"><b>{n:,}</b></span>'.replace(',', '.') for n in ops) + '</div></div>'
    return armar(L, 'l-resultado', 'encerrar', 'Encerrá el número.', nota(L, 'que encierre el número que corresponde.', it), h, it)

@recurso('l-decir', ['ingles'], (1, 2), 'hablar', 0)
def l_decir(L):
    """Inglés es oral: lo que se contesta con una frase se dice en voz alta."""
    it = libres(L, lambda x: not x['vf'], 3, 1)
    if not it: return None
    h = '<div class="caritas">' + ''.join(f'<div>{num(i)}{figuras(x["emos"], 8)}<span>{img("⭐", 14)}</span></div>' for i, x in enumerate(it, 1)) + '</div>'
    filas = [f'{x["q"]} (Respuesta: {limpio(x["ok"]).strip(" .")})' for x in it]
    return armar(L, 'l-decir', 'pintar', 'Escuchá y decilo.', leer('lea en voz alta; que conteste hablando y después pinte la estrella.', filas), h, it)

@recurso('l-escribir-bien-la-oracion', ['lengua'], (1,), 'corregir', 2)
def l_oracion(L):
    """Lecciones de mayúscula y punto: se reescriben bien las oraciones de los ejemplos de la propia lección."""
    tema = (L.objetivo + ' ' + L.titulo).lower()
    if L.grado != 2 or 'mayúscula' not in tema or 'punto' not in tema: return None
    ops = [limpio((L.V.get(k) or {}).get('planteo', '')) for k in ('ejemplo_completo', 'ejemplo_incompleto')]
    ops = [o for o in ops if o and o == o.lower() and not o.endswith('.') and len(o.split()) <= 5]
    if not ops: return None
    h = ''.join(f'<div class="preg"><p>{num(i)}<b>{esc(o)}</b></p><div class="renglon" style="height:13mm"></div></div>' for i, o in enumerate(ops, 1))
    return Act('l-escribir-bien-la-oracion', 'escribir', 'Escribí bien la oración.', 'que ponga la mayúscula al principio y el punto al final.', h)
