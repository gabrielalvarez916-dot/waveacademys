# Grilla para mirar los pasos: python tools/carpeta/arte/ver.py salida.html m1 m2
import sys, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dibujo import lienzo
h = '<body style="margin:6px;font:12px sans-serif;width:1600px">'
for nom in sys.argv[2:]:
    for k, o in importlib.import_module(nom).OBRAS.items():
        h += f'<div style="display:grid;grid-template-columns:90px repeat(6,1fr);gap:5px;margin-bottom:5px"><b>{nom}.{k}<br>{o["titulo"]}</b>'
        h += ''.join(f'<img style="width:100%" src="{lienzo(o["capas"], i + 1)}">' for i in range(len(o['capas']))) + '</div>'
open(sys.argv[1], 'w').write(h)
