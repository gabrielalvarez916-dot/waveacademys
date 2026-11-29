# Carpetas de Lengua y Literatura I y II (Avanzado · 29/11/2026):
# dos preguntas de las que ya estaban + una de texto/lengua (rota) + una de escritura.
# Solo toca los campos de la carpeta. Los textos están en tools/carpeta/lengua/*.txt
import json, re, sys, glob, os, subprocess
sys.path.insert(0, 'tools')
AQUI = os.path.join('tools', 'carpeta', 'lengua')
CERRADAS = ('inferir', 'comparar', 'gramatica', 'organizar', 'revisar')

def leer():
    d = {}
    for f in sorted(glob.glob(AQUI + '/*.txt')):
        for bloque in open(f).read().strip().split('\n@'):
            cab, trabajo, escritura = [x for x in bloque.lstrip('@').split('\n') if x.strip()]
            nivel, quedan = cab.split()
            tipo, texto, tarea, _, sol = trabajo.split('|', 4)
            consigna, modelo, revisa = escritura[1:].split('|')
            d[nivel] = ([int(x) - 1 for x in quedan.split(',')], tipo, texto, tarea, sol, consigna, modelo, revisa)
    return d

def real(t):
    return t.replace('\\n', '\n')

def aplicar():
    datos = leer(); archivos = {}
    for nivel, v in datos.items():
        mat, resto = nivel.split('-'); mis, k = resto.split('.')
        archivos.setdefault(f'contenido/lengua-{mat}/mision-{mis}/mision-{mis}.json', []).append((k, mat, int(mis), v))
    hechos = 0
    for ruta, niveles in sorted(archivos.items()):
        raw = open(ruta).read(); M = json.loads(raw)
        for k, mat, mis, (quedan, tipo, texto, tarea, sol, consigna, modelo, revisa) in niveles:
            N = M['niveles'][k]
            if N.get('carpeta_editada') or N.get('carpeta_tipo'):
                continue
            viejas = N['carpeta']; sols = N['soluciones']['carpeta']
            niv = N.get('carpeta_nivel') or ['aplicar'] * len(viejas)
            trabajo = real(texto) + '\n\n' + real(tarea)
            if tipo == 'opinar':
                sol_t = 'Ejemplo posible:\n' + real(sol) + '\nRevisá: ¿se entiende tu postura? ¿Las razones la sostienen? ¿Respondiste la objeción?'
            elif tipo in ('transformar', 'revisar'):
                sol_t = 'Ejemplo posible:\n' + real(sol).replace('Posible: ', '').replace('Respuesta posible: ', '') + '\nRevisá: ¿cumpliste lo que pide la consigna? ¿Podés explicar tus cambios?'
            else:
                sol_t = real(sol)
            sol_e = 'Ejemplo posible:\n' + real(modelo) + '\nRevisá: ' + revisa
            N['carpeta'] = [viejas[i] for i in quedan] + [trabajo, consigna]
            N['soluciones']['carpeta'] = [sols[i] for i in quedan] + [sol_t, sol_e]
            N['carpeta_nivel'] = [niv[i] for i in quedan] + ['error' if tipo == 'revisar' else 'analizar' if tipo in ('inferir', 'comparar', 'organizar', 'opinar') else 'aplicar', 'aplicar']
            N['carpeta_tipo'] = ['pregunta', 'pregunta', tipo, 'escritura']
            vr = N.get('respuestas_carpeta') or [[]] * len(viejas)
            N['respuestas_carpeta'] = [vr[i] for i in quedan] + [[], []]
            N.pop('carpeta_neutro', None)
            hechos += 1
        ind = re.search(r'\n( +)"', raw)
        out = json.dumps(M, ensure_ascii=False, indent=len(ind.group(1)) if ind else None) + ('\n' if raw.endswith('\n') else '')
        open(ruta, 'w').write(out)
    print('niveles rehechos:', hechos, 'archivos:', len(archivos))

if __name__ == '__main__':
    aplicar()
