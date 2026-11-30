"""Lee una lección de cualquier materia del Nivel Medio y deja los datos listos para el banco."""
import re, glob, os, json, random, hashlib
from base import archivo
EMO = re.compile(r'((?:[\U0001F000-\U0001FAFF☀-➿⬀-⯿⌀-⏿]️?(?:‍[\U0001F000-\U0001FAFF☀-➿]️?)*))')
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
# dibujos que en blanco y negro no se reconocen bien: no se usan para que el chico los nombre
FLOJOS = {'ABEJA','COCO','LORO','MAPA','TOMATE','HOJA','BANANA','PERRO','SAPO',
          'CAPERUCITA','CAZADOR','ABUELA','RICITOS','NENA','NENE','MAMÁ','PAPÁ'}
MATERIAS = [('matematica','matematica'),('lengua','lengua'),('naturales','naturales'),('sociales','sociales'),('ingles','ingles'),
            ('ciudadana','ciudadana'),('formacion','ciudadana'),('tecnologia','tecnologia')]
NOMBRES = {'matematica':'Matemática','lengua':'Lengua','naturales':'Ciencias Naturales','sociales':'Ciencias Sociales','ingles':'Inglés','ciudadana':'Formación Ciudadana','tecnologia':'Tecnología'}

def dicc():
    d = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, 'contenido/medio/**/mision-*.json'), recursive=True)):
        t = open(f, encoding='utf-8').read()
        for w, e in re.findall(r'\[\[(?:armar|silabas):([A-ZÁÉÍÓÚÑ]+):([^\]]+)\]\]', t): d.setdefault(w, e)
        for e, w in re.findall(EMO.pattern + r' ([A-ZÁÉÍÓÚÑ]{3,})(?=["\]·.,|])', t): d.setdefault(w, e)
    return d
_DIC = None
def dibujo_de(palabra):
    global _DIC
    if _DIC is None: _DIC = dicc()
    w = palabra.upper().strip()
    e = _DIC.get(w)
    return e if e and w not in FLOJOS and archivo(e) else None
def con_dibujo():
    dibujo_de('x'); return {w: e for w, e in _DIC.items() if dibujo_de(w)}

def sin_marcas(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|\[\[[^\]]*\]\]', ' ', str(s))).strip()

class Leccion:
    def __init__(s, ruta, M, nivel):
        carpeta = os.path.relpath(ruta, RAIZ).split(os.sep)[2]          # contenido/medio/<materia>-<año>/...
        m = re.match(r'(.+)-(\d+)$', carpeta); clave = m.group(1)
        s.materia = next(v for k, v in MATERIAS if clave.startswith(k)); s.grado = int(m.group(2))
        if s.materia == 'tecnologia': s.grado += 2          # Tecnología 1 es de 3º
        if s.materia == 'ciudadana': s.grado += 4           # Formación Ciudadana 1 es de 5º
        s.ciclo = 1 if s.grado <= 2 else 2
        s.anio_materia = int(m.group(2))
        s.mision = int(re.search(r'mision-(\d+)\.json$', ruta).group(1)); s.nivel = int(nivel)
        V = M['niveles'][str(nivel)]; s.V = V; s.A = M.get('act', {}).get(str(nivel), [])
        s.nombre = re.sub(r'^(Nivel jefe|Práctica general):\s*', '', M.get('examen_titulo') or M.get('practica') or f'Misión {s.mision}')
        temas = (V.get('leccion') or {}).get('temas', [])
        s.modos, s.motores = [], []
        for t in temas:
            e = t.get('ejercicio') or {}
            if str(e.get('motor', '')).startswith('primeros'): s.modos.append(e.get('p', {}))
            elif e.get('motor'): s.motores.append((e['motor'].replace('_x', ''), e.get('p', {})))
        s.objetivo = V.get('objetivo', '')
        s.titulo = ' · '.join(t['titulo'] for t in temas)[:60] or (V.get('vas_a_ver') or [s.nombre])[0]
        s.glos = [(g['palabra'], g['significado']) for g in V.get('glosario', [])]
        s.texto = (s.objetivo + ' ' + s.titulo + ' ' + ' '.join(V.get('vas_a_ver', []))).lower()
        s.clave = f'{carpeta}/mision-{s.mision}/leccion-{s.nivel}'
        s.rng = random.Random(int(hashlib.md5(s.clave.encode()).hexdigest()[:8], 16))
        # si la lección enseña mayúscula y minúscula, no se puede pasar todo a mayúsculas
        s.mayus = s.ciclo == 1 and not (s.materia == 'lengua' and s.grado == 2 and re.search(r'mayúscula', s.objetivo + ' ' + s.titulo, re.I))

    def M(s, t): return str(t).upper() if s.mayus else str(t)
    def acts(s, *tipos):
        """Actividades de la lección que sirven en papel (sin audio, sin juegos de pantalla)."""
        out = []
        for a in s.A:
            if a['t'] not in tipos: continue
            p = a['p']
            if re.search(r'\[\[(escuchar|sopa|crucigrama|comparar|armar|silabas)|ESCUCH|Escuch|AUDIO|PANTALLA|ARRASTR|LA CLASE', p): continue
            out.append(a)
        return out
    def alguna(s, lista, n):
        l = list(lista); s.rng.shuffle(l); return l[:n]
    def emojis(s):
        """Dibujos que aparecen en las actividades de la lección (para contar con cosas del tema)."""
        t = json.dumps([s.A, s.V.get('leccion'), s.V.get('carpeta')], ensure_ascii=False)
        return [e for e in dict.fromkeys(EMO.findall(t)) if archivo(e)]

def lecciones(rutas=None):
    rutas = rutas or sorted(glob.glob(os.path.join(RAIZ, 'contenido/medio/*/mision-*/mision-*.json')))
    for ruta in sorted(rutas, key=lambda r: (os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(r)))), int(re.search(r'(\d+)\.json$', r).group(1)))):
        try:
            M = json.load(open(ruta, encoding='utf-8'))
            hechas = [Leccion(os.path.abspath(ruta), M, n) for n in sorted(M.get('niveles', {}), key=int)
                      if (M['niveles'][n] or {}).get('glosario') or M.get('act', {}).get(n)]
        except Exception as e:      # una misión con formato inesperado no frena a las demás
            print(f'::warning::no se pudo leer {ruta}: {type(e).__name__}: {e}'); continue
        yield from hechas
