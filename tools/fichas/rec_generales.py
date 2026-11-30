"""Recursos que sirven en todas las materias. Salen de las actividades y el vocabulario de cada lección."""
import re, unicodedata
from base import *
from registro import recurso
from datos import sin_marcas, dibujo_de, EMO
import letras

def corto(L, t, c1=26, c2=70): return len(sin_marcas(t)) <= (c1 if L.ciclo == 1 else c2)
def T(L, t): return esc(L.M(sin_marcas(t)))
def con_pic(L, t, mm=11):
    """Texto de una opción; si trae dibujo (o la palabra tiene uno), lo muestra."""
    s = sin_marcas(t); es = [e for e in EMO.findall(s) if archivo(e)]; s2 = EMO.sub('', s).strip()
    if not es and L.ciclo == 1 and dibujo_de(s2): es = [dibujo_de(s2)]
    return ''.join(img(e, mm) for e in es[:6]) + (f'<b>{T(L, s2)}</b>' if s2 else '')
def lineas(n=1, alto=9): return ''.join(f'<div class="renglon" style="height:{alto}mm"></div>' for _ in range(n))
def palabras_glos(L, maxlen=11):
    out = []
    for w, sig in L.glos:
        p = w.strip().upper()
        if 3 <= len(p) <= maxlen and ' ' not in p and p.isalpha(): out.append((p, sig))
    return out

@recurso('unir-parejas', 'todas', (1, 2), 'unir', 2)
def unir_parejas(L):
    for a in L.alguna(L.acts('matching'), 9):
        o = a['o']; iz = o.get('izquierda', []); par = a['r'].get('pares', {})
        iz = [i for i in iz if i in par][:4]
        if len(iz) < 3 or not all(corto(L, x, 22, 55) for x in iz + [par[i] for i in iz]) or len({par[i] for i in iz}) < len(iz): continue
        der = [par[i] for i in iz]
        while der == [par[i] for i in iz]: L.rng.shuffle(der)
        if L.materia == 'matematica' and all(re.search(r'[+−-]\s*$', i) for i in iz):
            ver = lambda i: i.strip() + ' __'
        else: ver = lambda i: i
        h = ''.join(f'<div class="fu"><div class="a">{con_pic(L, ver(i))}<i></i></div><div class="z"><i></i>{con_pic(L, d)}</div></div>' for i, d in zip(iz, der))
        return Act('unir-parejas', 'unir', L.M('Uní con una línea.'), 'lean juntos las dos columnas.', f'<div class="unir">{h}</div>')

@recurso('recortar-y-clasificar', 'todas', (1,), 'recortar', 2)
def recortar_clasificar(L):
    for a in L.alguna(L.acts('classify'), 9):
        o = a['o']; cats = o['categorias']; mapa = a['r']['categorias']
        if len(cats) != 2: continue
        els = [x for c in cats for x in [e for e in o['elementos'] if mapa.get(e) == c][:3]]
        if len(els) < 3 or not all(corto(L, x, 18) for x in els) or not all(corto(L, c, 22) for c in cats): continue
        L.rng.shuffle(els)
        h = '<div class="cajones">' + ''.join(f'<div><b>{T(L, c)}</b></div>' for c in cats) + '</div><div class="corte">' + ''.join(f'<span>{con_pic(L, e, 12)}</span>' for e in els) + '</div>'
        return Act('recortar-y-clasificar', 'recortar', L.M('Recortá y pegá.'), 'imprima a una sola cara y ayude con la tijera. Lean los carteles.', h)

@recurso('clasificar-en-tabla', 'todas', (2,), 'clasificar', 2)
def clasificar_tabla(L):
    for a in L.alguna(L.acts('classify'), 9):
        o = a['o']; cats = o['categorias']
        if not 2 <= len(cats) <= 3: continue
        els = L.alguna(o['elementos'], 8)
        h = '<div class="banco">' + ''.join(f'<span>{T(L, e)}</span>' for e in els) + '</div><table class="tabla"><tr>' + ''.join(f'<th>{T(L, c)}</th>' for c in cats) + '</tr>' + ('<tr>' + '<td></td>' * len(cats) + '</tr>') * 4 + '</table>'
        h += '<p class="pregunta">¿En qué te fijaste para ubicar uno de ellos?</p>' + lineas(2)
        return Act('clasificar-en-tabla', 'escribir', 'Escribí cada uno en su columna.', 'puede tachar de la lista lo que ya ubicó.', h)

@recurso('numerar-en-orden', 'todas', (1,), 'ordenar', 2)
def numerar(L):
    for a in L.alguna(L.acts('ordering'), 9):
        bien = a['r'].get('orden') or a['o'].get('items') or []
        if not 3 <= len(bien) <= 4 or not all(corto(L, x, 30) for x in bien): continue
        mez = list(bien)
        while mez == bien: L.rng.shuffle(mez)
        h = ''.join(f'<div class="ordenf"><span class="caja"></span>{con_pic(L, x, 13)}</div>' for x in mez)
        return Act('numerar-en-orden', 'escribir', L.M('Numerá en orden.'), f'lean la consigna de la lección: «{sin_marcas(a["p"]).capitalize()[:90]}»', h)

@recurso('ordenar-y-explicar', 'todas', (2,), 'ordenar', 2)
def ordenar_flechas(L):
    for a in L.alguna(L.acts('ordering'), 9):
        bien = a['r'].get('orden') or a['o'].get('items') or []
        if not 3 <= len(bien) <= 5 or not all(corto(L, x, 0, 70) for x in bien): continue
        mez = list(bien)
        while mez == bien: L.rng.shuffle(mez)
        h = f'<p class="pregunta">{T(L, a["p"])}</p><div class="banco col">' + ''.join(f'<span>{T(L, x)}</span>' for x in mez) + '</div>'
        h += '<div class="flujo">' + '<em>↓</em>'.join(f'<div><b>{i+1}</b></div>' for i in range(len(bien))) + '</div>'
        return Act('ordenar-y-explicar', 'escribir', 'Escribí los pasos en orden.', 'que los copie completos.', h)

@recurso('pintar-la-respuesta', 'todas', (1,), 'pintar', 1)
def pintar_respuesta(L):
    qs = [a for a in L.acts('multiple_choice') if corto(L, a['p'], 48) and len(a['o']) <= 3 and all(corto(L, o, 18) for o in a['o'])]
    if len(qs) < 2: return None
    h = ''
    for a in L.alguna(qs, 3):
        ops = L.alguna(a['o'], 3)
        h += f'<div class="preg"><p>{con_pic(L, a["p"], 9)}</p><div>' + ''.join(f'<span class="globo">{con_pic(L, o, 10)}</span>' for o in ops) + '</div></div>'
    return Act('pintar-la-respuesta', 'pintar', L.M('Pintá la respuesta.'), 'lea cada pregunta en voz alta.', h)

@recurso('caritas-verdad', ['naturales','sociales','ingles'], (1,), 'decidir', 1)
def caritas(L):
    fr = [(a['p'], a['r'].get('correcta')) for a in L.acts('true_false') if corto(L, a['p'], 48)]
    fr += [(f'{w}: {s}', 'VERDADERO') for w, s in L.glos if corto(L, f'{w}: {s}', 52)]
    if len(L.glos) >= 2:
        for (w, _), (_, s2) in zip(L.glos, L.glos[1:] + L.glos[:1]):
            if corto(L, f'{w}: {s2}', 52): fr.append((f'{w}: {s2}', 'FALSO'))
    vs = [f for f in fr if str(f[1]).upper().startswith('V')]; fs = [f for f in fr if str(f[1]).upper().startswith('F')]
    if not vs or not fs: return None
    sel = L.alguna(vs, 2) + L.alguna(fs, 2); L.rng.shuffle(sel)
    h = ''.join(f'<div class="preg fila2"><p>{T(L, p)}</p><div>{img("🙂", 13)}{img("🙁", 13)}</div></div>' for p, _ in sel)
    return Act('caritas-verdad', 'pintar', L.M('¿Sí o no? Pintá.'), 'lea cada frase. Carita contenta: es así; carita triste: no es así.', h)

@recurso('verdadero-o-corregir', 'todas', (2,), 'decidir', 1)
def v_corregir(L):
    qs = L.acts('true_false')
    fr = [(a['p'],) for a in qs if corto(L, a['p'], 0, 110)]
    for (w, _), (_, s2) in zip(L.glos[::2], L.glos[1::2]): fr.append((f'{w}: {s2}',))
    for w, s in L.glos: fr.append((f'{w}: {s}',))
    if len(fr) < 3: return None
    h = ''.join(f'<div class="vf"><span>V</span><span>F</span><p>{T(L, f[0])}</p></div>{lineas(1)}' for f in L.alguna(fr, 4))
    return Act('verdadero-o-corregir', 'encerrar', 'Marcá V o F. Si es falsa, escribila bien.', 'no se adelanten las respuestas: que justifique.', h)

@recurso('completar-con-banco', 'todas', (1, 2), 'completar', 1)
def completar_banco(L):
    items = []
    for a in L.acts('fill_blank'):
        hs = a['r'].get('huecos', [])
        txt_ = sin_marcas(a['p']); txt_ = re.sub(r'^[^:]{0,25}:\s*(?=.*___)', '', txt_)
        if len(hs) == 1 and txt_.count('___') == 1 and corto(L, txt_, 40, 100): items.append((txt_, hs[0][0]))
    if len(items) < 2: return None
    items = L.alguna(items, 4); banco = L.alguna([r for _, r in items], 9)
    h = '<div class="banco">' + ''.join(f'<span>{T(L, b)}</span>' for b in banco) + '</div>'
    h += ''.join(f'<p class="frase">{T(L, t).replace("___", "<u></u>")}</p>' for t, _ in items)
    return Act('completar-con-banco', 'escribir', L.M('Completá con las palabras.'), 'cada palabra del recuadro se usa una vez.', h)

@recurso('repasar-palabras', 'todas', (1,), 'trazar', 1)
def repasar_palabras(L):
    if L.materia == 'matematica':
        from comun import vocab
        ps = vocab(L, 8)
    else: ps = [w for w, _ in palabras_glos(L, 8) if letras.se_puede(w)]
    if L.materia != 'matematica': ps += [w for w in re.findall(r'[A-ZÁÉÍÓÚÑ]{3,8}', ' '.join(sin_marcas(a['p']) for a in L.A)) if dibujo_de(w) and w not in ps]
    ps = list(dict.fromkeys(ps))[:3]
    if not ps: return None
    h = ''
    for w in ps:
        g = linea(0, 4, 680, 4, 1, '#999') + linea(0, 52, 680, 52, 1, '#999'); x = 6
        e = dibujo_de(w)
        if e: g += dibujo_svg(e, 2, 3, 48); x = 60
        paso = 31
        for modelo in (True, False):
            if x + len(w) * paso > 678: break
            for c in w: g += letras.glifo(c, x, 9, .42, modelo, punto=False); x += paso
            x += 26
        h += svg(680, 62, g)
    return Act('repasar-palabras', 'escribir', L.M('Repasá las palabras.'), 'digan cada palabra antes de escribirla: ' + ', '.join(w.lower() for w in ps) + '.', h)

@recurso('escribir-y-dibujar', 'todas', (1,), 'dibujar', 1)
def escribir_dibujar(L):
    ps = palabras_glos(L, 10)[:2] or [(w.upper(), s) for w, s in L.glos[:2]]
    if len(ps) < 2: return None
    h = '<div class="dos">' + ''.join(f'<div class="marco"><div class="dib"></div><b>{esc(w)}</b>{lineas(1, 11)}</div>' for w, _ in ps) + '</div>'
    adulto = ' '.join(f'{w.capitalize()}: {sin_marcas(s)}' for w, s in ps)
    return Act('escribir-y-dibujar', 'dibujar', L.M('Dibujá y copiá.'), 'conversen qué es cada cosa antes de dibujar. ' + adulto[:150], h)

def sopa_de(L, ps, n, diagonal=False):
    dirs = [(1, 0), (0, 1)] + ([(1, 1)] if diagonal else [])
    for _ in range(200):
        g = [[''] * n for _ in range(n)]; ok = True
        for w in ps:
            for _ in range(80):
                dx, dy = L.rng.choice(dirs); x = L.rng.randrange(n - dx * (len(w) - 1)); y = L.rng.randrange(n - dy * (len(w) - 1))
                if all(g[y+dy*i][x+dx*i] in ('', c) for i, c in enumerate(w)):
                    for i, c in enumerate(w): g[y+dy*i][x+dx*i] = c
                    break
            else: ok = False; break
        if ok:
            return [[c or L.rng.choice('ABCDEFGHILMNOPRSTU') for c in f] for f in g]

def plano(w): return ''.join(c if c == 'Ñ' else unicodedata.normalize('NFD', c)[0] for c in w)

@recurso('sopa-de-letras', 'todas', (1, 2), 'buscar', 1)
def sopa(L):
    n = 8 if L.ciclo == 1 else 12
    ps = [plano(w) for w, _ in palabras_glos(L, n - 1)]
    if L.ciclo == 1:
        if L.grado == 1: return None          # en 1º la sopa es difícil
        ps = ps[:3]
    ps = ps[:6]
    if len(ps) < 3: return None
    g = sopa_de(L, ps, n, diagonal=L.grado >= 5)
    if not g: return None
    h = '<table class="sopa">' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in g) + '</table><div class="banco">' + ''.join(f'<span>{p}</span>' for p in ps) + '</div>'
    return Act('sopa-de-letras', 'encerrar', L.M('Buscá y encerrá.'), 'las palabras van acostadas, paradas' + (' o en diagonal.' if L.grado >= 5 else '.'), h)

@recurso('adivina-la-palabra', 'todas', (2,), 'deducir', 2)
def crucigrama(L):
    ps = [(plano(w), s) for w, s in palabras_glos(L, 12)]
    if len(ps) < 3: return None
    ps = ps[:6]
    # acróstico: cada palabra en un renglón, con su definición
    h = ''
    for i, (w, s) in enumerate(ps):
        celdas = ''.join(f'<td>{w[0] if j == 0 else ""}</td>' for j in range(len(w)))
        h += f'<div class="pista"><p><b>{i+1}.</b> {esc(sin_marcas(s))}</p><table class="casillas"><tr>{celdas}</tr></table></div>'
    return Act('adivina-la-palabra', 'escribir', 'Descubrí la palabra de cada pista.', 'la primera letra ya está puesta.', h)

@recurso('tarjetas-memotest', 'todas', (1, 2), 'jugar', 1)
def memotest(L):
    pares = [(w, s) for w, s in L.glos if corto(L, s, 30, 60)]
    if L.ciclo == 1:
        if len(pares) < 2: return None
    elif len(pares) < 4: return None
    pares = pares[:3 if L.ciclo == 1 else 5]
    cartas = [T(L, w) for w, _ in pares] + [T(L, s) for _, s in pares]; L.rng.shuffle(cartas)
    h = '<div class="cartas">' + ''.join(f'<span>{c}</span>' for c in cartas) + '</div>'
    return Act('tarjetas-memotest', 'recortar', L.M('Recortá y jugá a las parejas.'), 'cada palabra va con lo que quiere decir. Den vuelta las cartas y busquen parejas.', h)

@recurso('cuadro-de-conceptos', 'todas', (2,), 'organizar', 1)
def cuadro_conceptos(L):
    if len(L.glos) < 2: return None
    h = '<table class="tabla alto"><tr><th>Concepto</th><th>Con tus palabras</th><th>Un ejemplo tuyo</th></tr>' + ''.join(f'<tr><th>{esc(w)}</th><td></td><td></td></tr>' for w, _ in L.glos[:4]) + '</table>'
    return Act('cuadro-de-conceptos', 'escribir', 'Completá el cuadro.', 'sin copiar del libro: primero que lo cuente en voz alta.', h)

@recurso('detective-del-error', 'todas', (2,), 'corregir', 2)
def detective(L):
    qs = [a for a in L.A if a.get('n') == 'error' and a['t'] in ('multiple_choice', 'numeric', 'short_answer') and not re.search(r'\[\[', a['p']) and len(sin_marcas(a['p'])) < 170 and re.search(r'DICE|PENS|ESCRIB|CREE|dice|pens|escrib|cree', a['p'])]
    if not qs: return None
    a = L.alguna(qs, 1)[0]
    h = f'<div class="globo-texto">{T(L, a["p"])}</div><p class="pregunta">¿Qué está mal?</p>{lineas(2)}<p class="pregunta">¿Cómo es lo correcto? ¿Por qué?</p>{lineas(3)}'
    return Act('detective-del-error', 'escribir', 'Encontrá el error y explicalo.', 'lo importante es que justifique.', h)

@recurso('explico-con-ejemplo', 'todas', (2,), 'explicar', 0)
def explico(L):
    if not L.glos: return None
    w = L.alguna([w for w, _ in L.glos], 1)[0]
    h = f'<p class="pregunta">Explicale a alguien de tu casa qué es <b>{esc(w)}</b>. Después escribilo y sumá un ejemplo.</p>' + lineas(5)
    return Act('explico-con-ejemplo', 'escribir', 'Explicá con tus palabras.', 'escuche la explicación antes de que la escriba.', h)
