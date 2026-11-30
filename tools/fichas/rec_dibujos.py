"""Primer ciclo: actividades que se resuelven mirando dibujos (Naturales, Sociales, Inglés y Formación). El tema sale de la lección."""
import re
from base import *
from registro import recurso

TEMAS = {  # nombre: (palabras de la lección que lo activan, dibujos que se reconocen en blanco y negro)
 'cuerpo': (('cuerpo','sentidos','diente','my body','body'), [('✋','MANO','HAND'),('🦶','PIE','FOOT'),('👁️','OJO','EYE'),('👂','OREJA','EAR'),('👃','NARIZ','NOSE'),('👄','BOCA','MOUTH'),('🦷','DIENTE','TOOTH')]),
 'animales': (('animal','granja','mascota','pets'), [('🐱','GATO','CAT'),('🐟','PEZ','FISH'),('🦆','PATO','DUCK'),('🐴','CABALLO','HORSE'),('🐮','VACA','COW'),('🐷','CERDO','PIG'),('🦋','MARIPOSA','BUTTERFLY'),('🐢','TORTUGA','TURTLE'),('🐘','ELEFANTE','ELEPHANT'),('🦁','LEÓN','LION')]),
 'plantas': (('planta','semilla','árbol','flor','huerta','fruto'), [('🌳','ÁRBOL','TREE'),('🌸','FLOR','FLOWER'),('🌵','CACTUS','CACTUS'),('🌱','BROTE','PLANT'),('🍎','MANZANA','APPLE'),('🍇','UVA','GRAPES'),('🥕','ZANAHORIA','CARROT'),('🌻','GIRASOL','SUNFLOWER')]),
 'tiempo': (('tiempo atmos','clima','viento','lluvia','estacion','cielo','weather'), [('☀️','SOL','SUN'),('☁️','NUBE','CLOUD'),('🌧️','LLUVIA','RAIN'),('❄️','NIEVE','SNOW'),('🌈','ARCOÍRIS','RAINBOW'),('🌙','LUNA','MOON'),('⭐','ESTRELLA','STAR'),('☂️','PARAGUAS','UMBRELLA')]),
 'familia': (('familia','family','abuel'), [('👶','BEBÉ','BABY'),('👧','NENA','GIRL'),('👦','NENE','BOY'),('👩','MUJER','WOMAN'),('👨','HOMBRE','MAN'),('👵','ABUELA','GRANDMA'),('👴','ABUELO','GRANDPA')]),
 'transportes': (('transporte','tránsito','transport'), [('🚗','AUTO','CAR'),('🚌','COLECTIVO','BUS'),('🚲','BICICLETA','BIKE'),('✈️','AVIÓN','PLANE'),('🚂','TREN','TRAIN'),('⛵','BARCO','BOAT'),('🚚','CAMIÓN','TRUCK'),('🚁','HELICÓPTERO','HELICOPTER')]),
 'casa': (('vivienda','house','mueble','partes de la casa','mi casa'), [('🛏️','CAMA','BED'),('🪑','SILLA','CHAIR'),('🚪','PUERTA','DOOR'),('🛁','BAÑERA','BATH'),('🏠','CASA','HOUSE'),('🔑','LLAVE','KEY'),('💡','LAMPARITA','LIGHT')]),
 'escuela': (('escuela','school','útiles','aula','classroom'), [('✏️','LÁPIZ','PENCIL'),('📖','LIBRO','BOOK'),('✂️','TIJERA','SCISSORS'),('🎒','MOCHILA','BAG'),('🪑','SILLA','CHAIR'),('📏','REGLA','RULER'),('🖍️','CRAYÓN','CRAYON')]),
 'comidas': (('aliment','comida','food','fruta','leche','tambo'), [('🍎','MANZANA','APPLE'),('🥛','LECHE','MILK'),('🧀','QUESO','CHEESE'),('🍞','PAN','BREAD'),('🥚','HUEVO','EGG'),('🥕','ZANAHORIA','CARROT'),('🍇','UVA','GRAPES'),('🍦','HELADO','ICE CREAM')]),
 'campo': (('campo','rural','tambo'), [('🚜','TRACTOR','TRACTOR'),('🐮','VACA','COW'),('🌳','ÁRBOL','TREE'),('🌾','TRIGO','WHEAT'),('🐴','CABALLO','HORSE'),('🐔','GALLINA','HEN')]),
 'ciudad': (('ciudad','barrio','urban'), [('🏢','EDIFICIO','BUILDING'),('🚦','SEMÁFORO','TRAFFIC LIGHT'),('🚌','COLECTIVO','BUS'),('🏥','HOSPITAL','HOSPITAL'),('🏫','ESCUELA','SCHOOL'),('🚓','PATRULLERO','POLICE CAR')]),
 'ropa': (('ropa','vest','clothes','abrig'), [('👕','REMERA','T-SHIRT'),('👖','PANTALÓN','TROUSERS'),('👗','VESTIDO','DRESS'),('🧦','MEDIAS','SOCKS'),('👟','ZAPATILLA','SHOE'),('🧤','GUANTES','GLOVES'),('🧣','BUFANDA','SCARF'),('🎩','GALERA','HAT')]),
}
MATS = ['naturales','sociales','ingles','ciudadana']

def temas_de(L):
    """Temas cuyo vocabulario aparece en el objetivo, título o misión de la lección (el que más coincide, primero)."""
    t = f'{L.texto} {L.nombre}'.lower()
    if re.search(r'instituci|dañ|conflicto|acuerdo|norma|derecho', t): return []
    puntos = [(sum(len(re.findall(r'\b' + re.escape(w), t)) for w in ws), k) for k, (ws, _) in TEMAS.items()]
    return [k for p, k in sorted(puntos, key=lambda x: -x[0]) if p]
def dibs(k): return [d for d in TEMAS[k][1] if archivo(d[0])]
def nombre_de(L, d): return d[2] if L.materia == 'ingles' else d[1]
def tomar(L, n):
    ts = temas_de(L)
    if not ts: return None, None
    pool = dibs(ts[0])
    return (ts[0], L.alguna(pool, n)) if len(pool) >= n else (None, None)
def otros(L, k, n):
    propios = {d[0] for d in dibs(k)}; ajenos = ['casa','transportes','ropa','animales','escuela','comidas']
    pool = [d for a in ajenos if a != k for d in dibs(a) if d[0] not in propios]
    relacionados = {'animales': ('campo',), 'campo': ('animales','plantas'), 'plantas': ('campo','comidas'), 'comidas': ('plantas',), 'ciudad': ('transportes',), 'transportes': ('ciudad',), 'casa': ('escuela',), 'escuela': ('casa',)}.get(k, ())
    prohibidos = {d[0] for r in relacionados for d in dibs(r)}
    return L.alguna([d for d in pool if d[0] not in prohibidos], n)
def tarjeta(x, y, w, h, e, t=84, relleno='#fff'): return rect(x, y, w, h, 14, relleno) + dibujo_svg(e, x + (w - t) / 2, y + (h - t) / 2, t)

@recurso('dib-pintar-los-del-tema', MATS, (1,), 'pintar', 3)
def pintar_tema(L):
    k, si = tomar(L, 4)
    if not k: return None
    items = [(d, True) for d in si] + [(d, False) for d in otros(L, k, 4)]; L.rng.shuffle(items)
    h = ''.join(tarjeta((i % 4) * 172 + 4, (i // 4) * 134 + 4, 164, 126, d[0]) for i, (d, _) in enumerate(items))
    return Act('dib-pintar-los-del-tema', 'pintar', L.M('Pintá los del tema.'), f'diga en voz alta: «pintá solo los dibujos de {k}».', svg(690, 274, h))

@recurso('dib-recortar-y-agrupar', MATS, (1,), 'recortar', 3)
def agrupar(L):
    k, si = tomar(L, 3)
    if not k: return None
    no = otros(L, k, 3); k2 = next((t for t in ('transportes','ropa','casa','animales') if t != k and set(d[0] for d in dibs(t)) and not ({d[0] for d in dibs(t)} & {d[0] for d in dibs(k)})), None)
    no = L.alguna(dibs(k2), 3)
    cartas = si[1:] + no[1:]; L.rng.shuffle(cartas)
    h = f'<div class="cajones"><div>{img(si[0][0], 22)}</div><div>{img(no[0][0], 22)}</div></div><div class="corte">' + ''.join(f'<span>{img(d[0], 18)}</span>' for d in cartas) + '</div>'
    return Act('dib-recortar-y-agrupar', 'recortar', L.M('Recortá y pegá.'), f'imprima a una sola cara. Cada caja tiene un dibujo de ejemplo: una es de {k} y la otra de {k2}.', h)

@recurso('dib-pintar-y-repasar', MATS, (1,), 'trazar', 3)
def pintar_repasar(L):
    import letras
    k, ds = tomar(L, 3)
    if not k: return None
    h = ''
    for i, d in enumerate(ds):
        y = i * 92; w = nombre_de(L, d); h += tarjeta(4, y + 4, 100, 82, d[0], 70)
        g = linea(125, y + 22, 686, y + 22, 1, '#999') + linea(125, y + 70, 686, y + 70, 1, '#999'); x = 132; paso = 31
        for modelo in (True, False):
            if x + len(w) * paso > 688: break
            for c in w:
                if c not in ' -': g += letras.glifo(c, x, y + 26, .42, modelo, punto=False)
                x += paso
            x += 24
        h += g
    return Act('dib-pintar-y-repasar', 'pintar', L.M('Pintá y repasá.'), 'nombren cada dibujo: ' + ', '.join(nombre_de(L, d).lower() for d in ds) + '.', svg(690, 280, h))

@recurso('dib-unir-con-su-palabra', MATS, (1,), 'unir', 3)
def unir_palabra(L):
    if L.grado == 1 and L.materia != 'ingles': return None     # en 1º no se une leyendo palabras en castellano
    k, ds = tomar(L, 4)
    if not k or L.grado == 1: return None
    ws = [nombre_de(L, d) for d in ds]; mez = ws[:]
    while mez == ws: L.rng.shuffle(mez)
    X = lambda i: 86 + i * 172; h = ''.join(tarjeta(X(i) - 70, 4, 140, 108, d[0], 80) + circ(X(i), 128, 6, '#111') for i, d in enumerate(ds))
    h += ''.join(circ(X(i), 206, 6, '#111') + txt(X(i), 242, w, 20 if len(w) < 10 else 15) for i, w in enumerate(mez)) + linea(X(0), 128, X(mez.index(ws[0])), 206, 5, '#999')
    return Act('dib-unir-con-su-palabra', 'unir', L.M('Uní.'), 'la primera ya está unida.', svg(690, 254, h))

@recurso('dib-encerrar-los-iguales', MATS, (1,), 'encerrar', 2)
def iguales(L):
    k, ds = tomar(L, 4)
    if not k: return None
    h = ''
    for i in range(3):
        mod = ds[i]; fila = [mod] * 2 + [d for d in ds if d != mod][:3]; L.rng.shuffle(fila); y = i * 88
        h += tarjeta(4, y + 4, 96, 80, mod[0], 62, '#ddd') + linea(115, y + 6, 115, y + 82, 4)
        h += ''.join(dibujo_svg(d[0], 135 + j * 112, y + 10, 68) for j, d in enumerate(fila))
    return Act('dib-encerrar-los-iguales', 'encerrar', L.M('Encerrá los iguales.'), 'que encuentre los que son iguales al primero y los nombre.', svg(690, 270, h))

@recurso('dib-contar-cada-uno', MATS, (1,), 'contar', 2)
def contar_cada(L):
    k, ds = tomar(L, 3)
    if not k: return None
    cant = L.rng.sample(range(2, 7), 3); todos = [d[0] for d, n in zip(ds, cant) for _ in range(n)]; L.rng.shuffle(todos)
    celdas = L.rng.sample(range(24), len(todos)); h = rect(4, 4, 682, 232, 16)
    for e, c in zip(todos, celdas): h += dibujo_svg(e, 24 + (c % 8) * 82 + L.rng.randint(0, 12), 18 + (c // 8) * 72 + L.rng.randint(0, 8), 56)
    for i, (d, n) in enumerate(zip(ds, cant)):
        x = 60 + i * 220; h += dibujo_svg(d[0], x, 252, 62) + rect(x + 76, 256, 62, 54, 8) + (txt(x + 107, 296, n, 34, True) if i == 0 else '')
    h += txt(90, 336, 'EJEMPLO', 12, True, 400)
    return Act('dib-contar-cada-uno', 'escribir', L.M('Contá y anotá.'), 'puede ir tachando lo que ya contó.', svg(690, 344, h))

@recurso('dib-laberinto', MATS + ['lengua','matematica'], (1,), 'seguir', 1)
def laberinto(L):
    k, ds = tomar(L, 2) if L.materia in MATS else (None, None)
    if not k:
        es = [e for e in L.alguna(L.emojis(), 9)][:2]
        if len(es) < 2: return None
        ds = [(e,) for e in es]
    W, H, c = (9, 5, 60) if L.grado == 1 else (13, 7, 42)
    abiertas = set(); vis = {(0, 0)}; pila = [(0, 0)]
    while pila:
        x, y = pila[-1]; v = [(x+a, y+b) for a, b in ((1,0),(-1,0),(0,1),(0,-1)) if 0 <= x+a < W and 0 <= y+b < H and (x+a, y+b) not in vis]
        if not v: pila.pop(); continue
        n = L.rng.choice(v); abiertas.add(frozenset(((x, y), n))); vis.add(n); pila.append(n)
    ox = (690 - W * c) / 2; h = ''
    for y in range(H + 1):
        for x in range(W):
            if y in (0, H) or frozenset(((x, y-1), (x, y))) not in abiertas: h += linea(ox + x*c, 4 + y*c, ox + (x+1)*c, 4 + y*c, 4)
    for x in range(W + 1):
        for y in range(H):
            if (x == 0 and y == 0) or (x == W and y == H - 1): continue
            if x in (0, W) or frozenset(((x-1, y), (x, y))) not in abiertas: h += linea(ox + x*c, 4 + y*c, ox + x*c, 4 + (y+1)*c, 4)
    h += dibujo_svg(ds[0][0], ox - 58, 8, 50) + dibujo_svg(ds[1][0], ox + W*c + 8, 8 + (H-1)*c, 50)
    return Act('dib-laberinto', 'dibujar', L.M('Hacé el camino.'), 'sin levantar el lápiz y sin cruzar las paredes.', svg(690, H * c + 12, h))
