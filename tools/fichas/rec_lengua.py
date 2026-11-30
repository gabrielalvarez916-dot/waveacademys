"""Recursos de Lengua: salen de las letras, sílabas, nombres y palabras de cada lección."""
import re
from base import *
from registro import recurso
from datos import sin_marcas, dibujo_de, con_dibujo, EMO
from rec_generales import T, corto, lineas, palabras_glos, plano
import letras

LE = ['lengua']
VOC = 'AEIOU'
def motor(L, *ms):
    for m, p in L.motores:
        if m in ms: return p
def palabras_leccion(L, lo=3, hi=9):
    """Palabras que la lección usa de verdad (en sus actividades y ejercicios)."""
    import json
    t = json.dumps([L.A, L.V.get('leccion'), L.V.get('glosario')], ensure_ascii=False)
    t = re.sub(r'\[\[(?:armar|silabas):([A-ZÁÉÍÓÚÑ]+):[^\]]+\]\]', r' \1 ', t)
    return [w for w in dict.fromkeys(re.findall(r'\b[A-ZÁÉÍÓÚÑ]+\b', t)) if lo <= len(w) <= hi]
def trabaja_letras(L):
    return bool(motor(L, 'letras', 'silabas', 'armar_palabra', 'completar', 'abecedario')) or bool(re.search(r'\bletras?\b|vocal|sílaba|silaba|sonido|abecedario|empieza|rima', L.texto))
def con_pic_lista(L, lo=3, hi=9):
    if not trabaja_letras(L): return []
    pics = con_dibujo(); ws = [w for w in palabras_leccion(L, lo, hi) if w in pics]
    return ws
def letras_foco(L):
    p = motor(L, 'letras')
    if p: return [c.upper() for c in p.get('letras', [])]
    m = re.findall(r'\b(?:LETRA|LETRAS|LA|EL) ([A-ZÑ])\b', (L.titulo + ' ' + L.objetivo).upper())
    if 'vocal' in L.texto: return list(VOC)
    return list(dict.fromkeys(m))[:5]

@recurso('repasar-letras', LE, (1,), 'trazar', 3)
def repasar(L):
    ls = [l for l in letras_foco(L) if letras.se_puede(l)][:5]
    if not ls: return None
    h = ''
    for l in ls:
        g = linea(0, 4, 690, 4, 1, '#999') + linea(0, 66, 690, 66, 1, '#999') + linea(0, 35, 690, 35, 1, '#bbb', 'stroke-dasharray="4 5"') + letras.glifo(l, 8, 8, .56, True)
        for i in range(6): g += letras.glifo(l, 100 + i * 75, 8, .56)
        h += svg(690, 80, g)
    return Act('repasar-letras', 'escribir', 'REPASÁ Y SEGUÍ.', 'empiecen en el punto y digan el sonido.', h)

@recurso('unir-dibujo-y-letra', LE, (1,), 'unir', 3)
def unir_inicial(L):
    pics = con_dibujo(); foco = letras_foco(L); elegidas = {}
    if not trabaja_letras(L): return None
    for w in L.alguna(con_pic_lista(L), 99) + sorted(pics):
        i = plano(w)[0]
        if i not in elegidas and (not foco or i in foco): elegidas[i] = w
        if len(elegidas) == 4: break
    if len(elegidas) < 3: return None
    ks = list(elegidas); ds = [elegidas[k] for k in ks]; mez = ds[:]
    while mez == ds: L.rng.shuffle(mez)
    n = len(ks); paso = 680 // n; X = lambda i: paso // 2 + i * paso; h = ''
    for i, w in enumerate(mez): h += dibujo_svg(pics[w], X(i) - 45, 0, 90) + circ(X(i), 100, 6, '#111')
    for i, k in enumerate(ks): h += circ(X(i), 192, 6, '#111') + rect(X(i) - 36, 204, 72, 66, 12) + txt(X(i), 252, k, 44)
    h += linea(X(mez.index(ds[0])), 100, X(0), 192, 5, '#999')
    return Act('unir-dibujo-y-letra', 'unir', 'UNÍ CON SU LETRA.', 'nombren los dibujos: ' + ', '.join(w.lower() for w in mez) + '. Cada uno va con la letra con la que empieza.', svg(690, 276, h))

@recurso('globos-de-letras', LE, (1,), 'pintar', 3)
def globos(L):
    foco = [l for l in letras_foco(L) if len(l) == 1]
    if not foco: return None
    obj = foco[:1] if len(foco) < 5 else foco; otras = [c for c in 'MSLPTNDRBFCG' if c not in obj]
    pool = [L.rng.choice(obj) for _ in range(4)] + L.rng.sample(otras, 4); L.rng.shuffle(pool)
    i0 = next(i for i, c in enumerate(pool) if c in obj); h = ''
    for i, c in enumerate(pool):
        x, y = 85 + (i % 4) * 170, 66 + (i // 4) * 146
        h += f'<ellipse cx="{x}" cy="{y}" rx="50" ry="58" fill="{"#bbb" if i == i0 else "#fff"}" stroke="#111" stroke-width="3"/><path d="M{x} {y+58} q-9 8 0 15 t0 12" fill="none" stroke="#111" stroke-width="3"/>' + txt(x, y + 21, c, 58)
    que = 'LAS VOCALES' if len(obj) == 5 else 'LA ' + obj[0]
    return Act('globos-de-letras', 'pintar', f'PINTÁ {que}.', 'el globo gris es el ejemplo.', svg(690, 296, h))

@recurso('camino-de-letras', LE, (1,), 'seguir', 3)
def camino(L):
    foco = [l for l in letras_foco(L) if len(l) == 1]
    if not foco: return None
    ruta = [(0,0),(0,1),(1,1),(1,2),(1,3),(2,3),(2,4),(2,5)]; otras = [c for c in 'MSLPTNDRBFCG' if c not in foco]; h = ''
    for f in range(3):
        for c in range(6):
            l = foco[ruta.index((f, c)) % len(foco)] if (f, c) in ruta else L.rng.choice(otras)
            x, y = 100 + c * 80, 6 + f * 72; h += rect(x, y, 80, 72, 0, '#bbb' if (f, c) == (0, 0) else '#fff') + txt(x + 40, y + 52, l, 40)
    h += txt(50, 48, 'SALIDA', 17) + txt(635, 194, '¡LLEGUÉ!', 17)
    que = 'LAS VOCALES' if len(foco) > 1 else 'LA ' + foco[0]
    return Act('camino-de-letras', 'pintar', f'SEGUÍ {que}.', 'se avanza de a una casilla, al costado o para abajo.', svg(690, 230, h))

@recurso('encerrar-letra-en-palabras', LE, (1,), 'encerrar', 3)
def encerrar_letra(L):
    foco = [l for l in letras_foco(L) if len(l) == 1]
    if not foco: return None
    l = L.rng.choice(foco); pics = con_dibujo()
    ws = [w for w in con_pic_lista(L, 3, 7) if l in plano(w)] ; ws += [w for w in sorted(pics) if trabaja_letras(L)] and [w for w in sorted(pics) if l in plano(w) and w not in ws and 3 <= len(w) <= 6]
    ws = ws[:4]
    if len(ws) < 3: return None
    h = ''
    for i, w in enumerate(ws):
        x = i * (690 // len(ws)); an = 690 // len(ws); h += rect(x + 4, 4, an - 8, 160, 12) + dibujo_svg(pics[w], x + an//2 - 42, 12, 84)
        paso = min(26, (an - 24) // len(w)); x0 = x + an//2 - paso * (len(w) - 1) / 2
        for j, c in enumerate(w):
            h += txt(x0 + j * paso, 142, c, 28)
            if i == 0 and plano(c) == l and plano(w).index(l) == j: h += circ(x0 + j * paso, 132, 17, 'none', 3.5)
    return Act('encerrar-letra-en-palabras', 'encerrar', f'ENCERRÁ LA {l}.', 'nombren los dibujos: ' + ', '.join(w.lower() for w in ws) + '.', svg(690, 170, h))

def faltantes(L, vocal):
    pics = con_dibujo(); ws = []
    for w in con_pic_lista(L, 3, 6):
        idx = [i for i, c in enumerate(w) if (plano(c) in VOC) == vocal]
        if idx: ws.append((w, idx[0] if vocal else idx[0]))
    return ws

@recurso('letra-que-falta', LE, (1,), 'escribir', 2)
def letra_falta(L):
    vocal = L.rng.random() < .6; ws = L.alguna(faltantes(L, vocal), 4)
    if len(ws) < 3: return None
    pics = con_dibujo(); h = ''
    for i, (w, p) in enumerate(ws):
        x, y = (i % 2) * 345, (i // 2) * 150; h += rect(x + 5, y + 4, 330, 140, 14) + dibujo_svg(pics[w], x + 130, y + 10, 76)
        x0 = x + 170 - 21 * (len(w) - 1)
        for j, c in enumerate(w):
            if j == p: h += rect(x0 + j*42 - 19, y + 92, 38, 44, 6) + (txt(x0 + j*42, y + 126, c, 34, True) if i == 0 else '')
            else: h += txt(x0 + j*42, y + 126, c, 34)
        if i == 0: h += ej(x + 50, y + 26)
    return Act('letra-que-falta', 'escribir', 'ESCRIBÍ LA ' + ('VOCAL.' if vocal else 'LETRA.'), 'digan despacio: ' + ', '.join(w.lower() for w, _ in ws) + '.', svg(690, 150 * ((len(ws) + 1) // 2), h))

def ej(x, y): return txt(x, y, 'EJEMPLO', 12, True, 400)

def silabas_de(w):
    """Separa palabras simples en sílabas (consonante + vocal y grupos comunes)."""
    s = plano(w); V = 'AEIOUÜ'; cortes = []; i = 1
    vs = [i for i, c in enumerate(s) if c in V]
    for a, b in zip(vs, vs[1:]):
        cons = s[a+1:b]
        if not cons:
            if s[a] in 'AEO' and s[b] in 'AEO': cortes.append(b)
            continue
        if len(cons) == 1: cortes.append(a + 1)
        elif cons[-2:] in ('BR','BL','CR','CL','DR','FR','FL','GR','GL','PR','PL','TR','CH','LL','RR'): cortes.append(b - 2)
        else: cortes.append(b - 1)
    out, k = [], 0
    for c in cortes: out.append(w[k:c]); k = c
    return out + [w[k:]]

def silabeo(L): return 'sílaba' in L.texto or 'silaba' in L.texto or motor(L, 'silabas', 'armar_palabra') or L.rng.random() < .35

@recurso('palmas-y-silabas', LE, (1,), 'contar', 2)
def palmas(L):
    ws = L.alguna(con_pic_lista(L), 4)
    if len(ws) < 3 or not silabeo(L): return None
    pics = con_dibujo(); h = ''
    for i, w in enumerate(ws):
        y = i * 70; n = len(silabas_de(w)); h += dibujo_svg(pics[w], 20, y + 4, 62) + txt(100, y + 46, w, 26, ancla='start')
        for k in range(5): h += circ(420 + k * 56, y + 36, 23, '#bbb' if i == 0 and k < n else '#fff')
        if i == 0: h += ej(360, y + 72)
    return Act('palmas-y-silabas', 'pintar', 'APLAUDÍ Y PINTÁ.', 'digan cada palabra dando una palma por sílaba; pinta un círculo por cada palma.', svg(690, 70 * len(ws) + 6, h))

@recurso('armar-con-silabas', LE, (1,), 'recortar', 3)
def armar_sil(L):
    ws = [w for w in con_pic_lista(L, 4, 8) if 2 <= len(silabas_de(w)) <= 3]
    if len(ws) < 3 or not silabeo(L): return None
    ws = L.alguna(ws, 3); pics = con_dibujo(); h = ''; fichas = []
    for w in ws:
        s = silabas_de(w); fichas += s
        h += '<div class="armarf">' + img(pics[w], 20) + ''.join('<span></span>' for _ in s) + '</div>'
    L.rng.shuffle(fichas)
    h += '<div class="corte">' + ''.join(f'<span class="sil">{f}</span>' for f in fichas) + '</div>'
    return Act('armar-con-silabas', 'recortar', 'ARMÁ CADA PALABRA.', 'imprima a una sola cara. Nombren los dibujos: ' + ', '.join(w.lower() for w in ws) + '.', h)

@recurso('letras-desordenadas', LE, (1,), 'ordenar', 2)
def desordenadas(L):
    ws = L.alguna(con_pic_lista(L, 3, 5), 3)
    if len(ws) < 3: return None
    pics = con_dibujo(); h = ''
    for i, w in enumerate(ws):
        mez = list(w)
        while ''.join(mez) == w: L.rng.shuffle(mez)
        y = i * 92; h += dibujo_svg(pics[w], 10, y + 6, 76)
        for k, c in enumerate(mez): h += circ(140 + k * 50, y + 44, 22) + txt(140 + k * 50, y + 54, c, 28)
        for k, c in enumerate(w): h += rect(420 + k * 52, y + 18, 48, 56, 6) + (txt(444 + k*52, y + 58, c, 32, True) if i == 0 else '')
        if i == 0: h += ej(380, y + 14)
    return Act('letras-desordenadas', 'escribir', 'ORDENÁ LAS LETRAS.', 'nombren los dibujos: ' + ', '.join(w.lower() for w in ws) + '.', svg(690, 282, h))

def pares_de(L, nombre):
    for m, p in L.motores:
        if m == nombre: return [it for it in p.get('items', [])]
    return []

@recurso('copiar-la-igual', LE, (1,), 'encerrar', 3)
def copia_igual(L):
    h = ''; n = 0
    for it in pares_de(L, 'marcar'):
        ops = re.findall(r'\[\[([^|\]]+)\|(\d)\]\]', it.get('texto', ''))
        if len(ops) == 3 and ' ' in ops[0][0]:
            bien = next((o for o, v in ops if v == '1'), None)
            if bien:
                h += f'<div class="preg"><p><b>{esc(bien)}</b></p><div class="col">' + ''.join(f'<span class="globo">{esc(o)}</span>' for o, _ in ops) + '</div></div>'; n += 1
        if n == 2: break
    if n < 2: return None
    return Act('copiar-la-igual', 'encerrar', 'ENCERRÁ LA IGUAL.', 'que mire letra por letra y los espacios entre palabras.', h)

@recurso('separar-palabras', LE, (1,), 'separar', 2)
def separar(L):
    if not any(w in L.texto for w in ('oración', 'oracion', 'palabras de una', 'espacio', 'verso')): return None
    frases = [sin_marcas(x) for a in L.A for x in ([a['p']] + [o for o in (a.get('o') or []) if isinstance(o, str)])]
    fr = [f for f in dict.fromkeys(frases) if re.fullmatch(r'[A-ZÁÉÍÓÚÑ ]+\.?', f) and 3 <= len(f.split()) <= 5 and len(f) <= 26][:3]
    if len(fr) < 2: return None
    h = ''.join(f'<p class="pegada">{esc(f.replace(" ", ""))}</p><div class="renglon" style="height:14mm"></div>' for f in fr)
    return Act('separar-palabras', 'escribir', 'SEPARÁ Y ESCRIBÍ.', 'lean la oración juntos. Primero que marque con una rayita dónde termina cada palabra. Las oraciones son: ' + ' / '.join(f.lower() for f in fr), h)

def oraciones(L):
    out = []
    for a in L.A:
        if a['t'] == 'ordering':
            bien = a['r'].get('orden') or []
            if 3 <= len(bien) <= 6 and len(' '.join(bien)) <= 40 and all(len(x.split()) == 1 for x in bien): out.append(bien)
    for it in pares_de(L, 'armar'):
        if not it.get('junto') and 2 <= len(it.get('piezas', [])) <= 5: out.append(it['piezas'])
    return out

@recurso('recortar-oraciones', LE, (1,), 'recortar', 3)
def recortar_oracion(L):
    ors = L.alguna(oraciones(L), 2)
    if not ors: return None
    h = ''
    for o in ors:
        mez = list(o)
        while mez == o: L.rng.shuffle(mez)
        h += '<div class="renglon" style="height:20mm"></div><div class="corte">' + ''.join(f'<span class="sil">{esc(x)}</span>' for x in mez) + '</div>'
    return Act('recortar-oraciones', 'recortar', 'ARMÁ LA ORACIÓN.', 'imprima a una sola cara. Que recorte, ordene sobre el renglón, pegue y lea.', h)

@recurso('dibujar-y-escribir-oracion', LE, (1,), 'crear', 1)
def dibujo_oracion(L):
    ws = L.alguna(con_pic_lista(L), 1)
    tema = f'con {ws[0]}' if ws else 'sobre la lección'
    h = '<div class="marco"><div class="dib" style="height:58mm"></div></div>' + '<div class="renglon" style="height:15mm"></div>' * 2
    return Act('dibujar-y-escribir-oracion', 'dibujar', 'DIBUJÁ Y ESCRIBÍ.', f'que dibuje algo {tema.lower()} y escriba como pueda una palabra u oración; después que la lea.', h)

# ───────── segundo ciclo
@recurso('corregir-mayusculas-y-puntos', LE, (2,), 'corregir', 3)
def corregir(L):
    if not any(w in L.texto for w in ('mayúscula', 'punto', 'coma', 'puntuación', 'signo', 'oración', 'ortograf')): return None
    fr = []
    for w, s in L.glos:
        s = sin_marcas(s)
        if 20 <= len(s) <= 90: fr.append(s)
    if len(fr) < 2: return None
    h = ''.join(f'<p class="pegada sin">{esc(re.sub(r"[.,;:¿?¡!]", "", f).lower())}</p><div class="renglon" style="height:12mm"></div>' for f in L.alguna(fr, 3))
    return Act('corregir-mayusculas-y-puntos', 'escribir', L.M('Copiá bien.'), 'faltan mayúsculas y signos de puntuación.', h)

@recurso('plan-de-escritura', LE, (2,), 'crear', 2)
def plan(L):
    if any(w in L.texto for w in ('cuento', 'narr', 'relato', 'leyenda', 'fábula', 'novela')): cajas, t = ['Inicio: quién, dónde, cuándo', 'Conflicto: qué problema aparece', 'Final: cómo se resuelve'], 'un relato'
    elif any(w in L.texto for w in ('noticia', 'diario', 'periodí')): cajas, t = ['Qué pasó y quiénes', 'Cuándo y dónde', 'Cómo y por qué'], 'una noticia'
    elif any(w in L.texto for w in ('poe', 'verso', 'rima')): cajas, t = ['Sobre qué voy a escribir', 'Palabras que riman', 'Comparaciones que se me ocurren'], 'un poema'
    elif any(w in L.texto for w in ('opin', 'argument', 'debate')): cajas, t = ['Lo que opino', 'Dos razones', 'Cierre'], 'una opinión'
    elif any(w in L.texto for w in ('texto', 'escrib', 'carta', 'mensaje', 'instructivo', 'descri')): cajas, t = ['Para quién y para qué escribo', 'Ideas que no pueden faltar', 'En qué orden las cuento'], 'un texto'
    else: return None
    h = ''.join(f'<div class="plan"><b>{c}</b></div>' for c in cajas) + '<p class="pregunta">Ahora escribí tu texto:</p>' + '<div class="renglon" style="height:9mm"></div>' * 9
    h += '<p class="pregunta">Revisá: ☐ mayúsculas &nbsp; ☐ puntos &nbsp; ☐ se entiende &nbsp; ☐ no repito siempre la misma palabra</p>'
    return Act('plan-de-escritura', 'escribir', f'Planificá y escribí {t}.', 'primero el plan, después el texto y al final la revisión.', h)

@recurso('familia-de-palabras', LE, (2,), 'organizar', 2)
def familia(L):
    ps = [w for w, _ in L.glos[:3]]
    if len(ps) < 3 or not any(w in L.texto for w in ('palabra', 'sustantivo', 'adjetivo', 'verbo', 'sinónimo', 'antónimo', 'sufijo', 'prefijo', 'vocabulario')): return None
    h = '<table class="tabla alto"><tr><th>Palabra</th><th>Una que signifique parecido o se relacione</th><th>Una oración mía</th></tr>' + ''.join(f'<tr><th>{esc(w)}</th><td></td><td></td></tr>' for w in ps) + '</table>'
    return Act('familia-de-palabras', 'escribir', 'Investigá las palabras.', 'puede usar un diccionario.', h)

@recurso('lupa-sobre-un-texto', LE, (2,), 'leer', 1)
def lupa(L):
    parr = []
    for s in L.V.get('secciones', []):
        for b in s.get('bloques', []):
            if b.get('tipo') == 'parrafo': parr.append(sin_marcas(b['texto']))
    frs = [f for f in re.split(r'(?<=[.!?])\s+', ' '.join(parr)) if not re.search(r'carpeta|clase|pantalla|[Mm]irá|[Vv]as a|[Tt]ocá|[Aa]hora', f)]
    txt_ = ' '.join(frs)[:420]
    if len(txt_) < 120: return None
    txt_ = txt_[:txt_.rfind('.') + 1] or txt_
    h = f'<div class="globo-texto">{esc(txt_)}</div><p class="pregunta">1. Subrayá la idea más importante.</p><p class="pregunta">2. Escribila con tus palabras:</p>{lineas(2)}<p class="pregunta">3. Hacé una pregunta que se pueda contestar con este texto:</p>{lineas(2)}'
    return Act('lupa-sobre-un-texto', 'escribir', 'Leé y trabajá el texto.', 'lean una vez en voz alta y después en silencio.', h)
