#!/usr/bin/env python3
"""PUBLICA las fichas en la carpeta de cada lección (solo las materias de activas.txt).
Arma las que faltan o cuya misión cambió, guarda PDF + vista de cada hoja en assets/fichas/medio/ y las anota en assets/fichas/fichas.json
con la misma dirección que usa la carga de la carpeta: materia / misión / nivel. La que no pasa los controles no se publica y queda
anotada en tools/fichas/pendientes.txt; nunca frena la carga de la clase (corre aparte, después)."""
import os, sys, json, glob, hashlib, shutil, subprocess, argparse, tempfile, re
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
ap = argparse.ArgumentParser(); ap.add_argument('--raiz-salida', default=RAIZ, help='dónde escribir (para probar sin tocar el repo)'); ap.add_argument('--activas', default=os.path.join(AQUI, 'activas.txt'))
a = ap.parse_args()

def md5(ruta): return hashlib.md5(open(ruta, 'rb').read()).hexdigest()[:8]
def version_maquina():
    h = hashlib.md5()
    for f in sorted(glob.glob(os.path.join(AQUI, '*.py')) + glob.glob(os.path.join(AQUI, '*.js')) + glob.glob(os.path.join(AQUI, '*.css'))): h.update(open(f, 'rb').read())
    return h.hexdigest()[:8]
activas = [l.strip() for l in open(a.activas, encoding='utf-8') if l.strip() and not l.startswith('#')]
if not activas: print('No hay materias aprobadas en activas.txt: no se publica nada.'); sys.exit(0)

indice_ruta = os.path.join(a.raiz_salida, 'assets', 'fichas', 'fichas.json')
original = os.path.join(RAIZ, 'assets', 'fichas', 'fichas.json')
indice = json.load(open(indice_ruta if os.path.exists(indice_ruta) else original, encoding='utf-8'))

faltan, datos_leccion, sin_carpeta = {}, {}, []
for carpeta in activas:
    misiones = glob.glob(os.path.join(RAIZ, 'contenido', 'medio', carpeta, 'mision-*', 'mision-*.json'))
    if not misiones: print(f'::warning::{carpeta}: no tiene misiones en contenido/medio')
    for ruta in misiones:
        try: M = json.load(open(ruta, encoding='utf-8')); n_mision = int(re.search(r'mision-(\d+)\.json$', ruta).group(1))
        except Exception as e: print(f'::warning::{ruta}: no se pudo leer ({e})'); continue
        if not M.get('subject_id') or not M.get('tema'): continue
        fuente = md5(ruta) + '-' + version_maquina()   # cambia la misión, la regla o la máquina: se rehace
        for nivel, V in (M.get('niveles') or {}).items():
            if not (V or {}).get('glosario') and not M.get('act', {}).get(nivel): continue
            clave = f'{carpeta}/mision-{n_mision}/leccion-{int(nivel)}'
            if not V.get('carpeta'): sin_carpeta.append(clave); continue   # sin carpeta cargada la app no deja marcarla como hecha
            posicion = 6 if 'libro' in M and str(nivel) == '5' else int(nivel)
            llave = f'{M["subject_id"]}/{int(M["tema"])}/{posicion}'
            vieja = indice.get(llave, {})
            enteros = all(os.path.exists(os.path.join(a.raiz_salida, x.split('?')[0])) for x in [vieja.get('pdf', 'no-hay')] + vieja.get('hojas', []))
            if vieja.get('fuente') == fuente and enteros: continue      # ya publicada, completa y sin cambios: no se toca
            faltan.setdefault(ruta, []).append(clave); datos_leccion[clave] = (llave, fuente)

if not faltan and not sin_carpeta: print('Todo lo aprobado ya está publicado.'); sys.exit(0)
rechazadas = [(c, 'la misión no trae consignas de carpeta') for c in sin_carpeta]
informe = []
if faltan:
    tmp = tempfile.mkdtemp()
    subprocess.run([sys.executable, os.path.join(AQUI, 'maquina.py'), *faltan, '--salida', tmp], check=True)
    informe = json.load(open(os.path.join(tmp, 'informe.json'), encoding='utf-8'))
    for linea in open(os.path.join(tmp, 'rechazadas.txt'), encoding='utf-8'):
        c, motivo = linea.rstrip('\n').split(': ', 1)
        if c in datos_leccion: rechazadas.append((c, motivo))

publicadas = 0
for f in informe:
    if f['clave'] not in datos_leccion: continue
    llave, fuente = datos_leccion[f['clave']]
    rel = f'assets/fichas/medio/{f["clave"]}'; destino = os.path.join(a.raiz_salida, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    for viejo in glob.glob(destino + '-[0-9].jpg'): os.remove(viejo)
    shutil.copy(f['pdf'], destino + '.pdf')
    subprocess.run(['pdftoppm', '-jpeg', '-r', '80', '-jpegopt', 'quality=72', destino + '.pdf', destino], check=True)
    hojas = sorted(glob.glob(destino + '-[0-9].jpg'))
    indice[llave] = {'pdf': f'{rel}.pdf?v={md5(destino + ".pdf")}', 'hojas': [f'{rel}-{os.path.basename(h).rsplit("-", 1)[1]}?v={md5(h)}' for h in hojas], 'fuente': fuente}
    publicadas += 1

# si una misión cambió y su ficha nueva no pasó, se saca la vieja (la lección vuelve a mostrar sus consignas de carpeta)
hechas = {f['clave'] for f in informe}
for c, _ in rechazadas:
    if c in datos_leccion and c not in hechas: indice.pop(datos_leccion[c][0], None)

os.makedirs(os.path.dirname(indice_ruta), exist_ok=True)
json.dump(indice, open(indice_ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
pend = os.path.join(a.raiz_salida, 'tools', 'fichas', 'pendientes.txt'); os.makedirs(os.path.dirname(pend), exist_ok=True)
open(pend, 'w', encoding='utf-8').write('# Fichas que NO se publicaron y por qué (se reescribe en cada corrida)\n' + ''.join(f'{c}: {m}\n' for c, m in rechazadas))
for c, m in rechazadas: print(f'::warning::ficha NO publicada {c}: {m}')
print(f'fichas publicadas: {publicadas} · sin publicar: {len(rechazadas)}')
