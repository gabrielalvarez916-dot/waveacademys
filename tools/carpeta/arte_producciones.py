# Producciones de Arte I (Avanzado · 29/11/2026): obra terminada, un dibujo por paso y dificultad que sube lección a lección.
# Los dibujos están en tools/carpeta/arte/mN.py. Solo cambia la tercera consigna de la carpeta.
import base64, hashlib, importlib, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte'))
from dibujo import lienzo

DESTINO = 'assets/producciones/arte-1'   # la app los carga solo cuando se ven (la carpeta no pesa)
os.makedirs(DESTINO, exist_ok=True)


def guardar_dibujo(nombre, data_uri):
    svg = base64.b64decode(data_uri.split(',', 1)[1])
    open(f'{DESTINO}/{nombre}.svg', 'wb').write(svg)
    return f'/{DESTINO}/{nombre}.svg?v={hashlib.sha256(svg).hexdigest()[:8]}'


total = 0
for m in range(1, 7):
    obras = importlib.import_module(f'm{m}').OBRAS
    ruta = f'contenido/arte-1/mision-{m}/mision-{m}.json'
    raw = open(ruta).read(); M = json.loads(raw)
    for k, o in obras.items():
        N = M['niveles'][k]
        N['carpeta'][2] = {
            'tipo': 'produccion', 'dificultad': (m - 1) * 4 + int(k), 'titulo': o['titulo'], 'que_vas_a_crear': o['que'], 'consigna': o['consigna'],
            'desafio': o['desafio'], 'materiales': o['materiales'],
            'pasos': [{'titulo': t, 'texto': x, 'imagen': guardar_dibujo(f'm{m}-{k}-paso{i + 1}', lienzo(o['capas'], i + 1))} for i, (t, x) in enumerate(o['pasos'])],
            'tu_version': o['version'], 'revisa': o['revisa'], 'detalle': o['detalle'],
            'ejemplo_alt': f'Ejemplo terminado: {o["titulo"]}', 'ejemplo_pie': 'Es un ejemplo para entender el proceso: tu obra lleva tus propias decisiones.'}
        assert len(o['capas']) == len(o['pasos']), (m, k)
        N['soluciones']['carpeta'][2] = 'No hay una única solución. Revisá tu obra con la lista «Revisá antes de entregar».'
        N.pop('carpeta_neutro', None)
        total += 1
    ind = re.search(r'\n( +)"', raw)
    open(ruta, 'w').write(json.dumps(M, ensure_ascii=False, indent=len(ind.group(1)) if ind else None) + ('\n' if raw.endswith('\n') else ''))
    print(ruta, os.path.getsize(ruta) // 1024, 'KB')
print('producciones:', total)
