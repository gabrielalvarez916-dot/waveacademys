# -*- coding: utf-8 -*-
"""Imprime las misiones en las que, desde <commit_base>, cambió SOLO la carpeta. De esas se carga únicamente la carpeta
(con su control, en cargar_carpeta.py): lo demás no se tocó, así que no se vuelve a revisar ni a cargar.
Uso: python tools/solo_carpeta.py <commit_base> archivo [...]"""
import json, subprocess, sys
CLAVES = ('carpeta', 'respuestas_carpeta', 'carpeta_nivel', 'carpeta_neutro', 'carpeta_tipo')
def sin_carpeta(M):
    for N in (M.get('niveles') or {}).values():
        for k in CLAVES: N.pop(k, None)
        sol = N.get('soluciones')
        if isinstance(sol, dict): sol.pop('carpeta', None)
    return M
base, out = sys.argv[1], []
for f in sys.argv[2:]:
    try: antes = json.loads(subprocess.run(['git', 'show', f'{base}:{f}'], capture_output=True, text=True, check=True).stdout)
    except Exception: continue  # misión nueva: va entera
    ahora = json.load(open(f, encoding='utf-8'))
    if antes != ahora and sin_carpeta(antes) == sin_carpeta(ahora): out.append(f)
print(' '.join(out))
