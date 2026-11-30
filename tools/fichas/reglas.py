"""REGLAS DE LECTURA Y ESCRITURA (primer ciclo). Se controlan solas: la actividad que no cumple no entra en la ficha.
1º: mirar, pintar, unir, encerrar, dibujar, contar, trazar y pegar. Solo letras, números, sílabas o palabras sueltas.
2º: además, palabras y oraciones muy cortas. En 1º y 2º no hay tablas para escribir, definiciones, entrevistas ni preguntas largas."""
import re
NO_EN_1 = {'caritas-verdad','tarjetas-memotest','pintar-la-respuesta','unir-pregunta-y-respuesta','recortar-la-respuesta','dibujar-la-respuesta',
  'repasar-la-respuesta','juego-de-preguntas','soc-quien-hace-que','soc-entrevista','problemas-con-dibujo','tienda-y-vuelto','completar-con-banco',
  'copiar-la-igual','separar-palabras','recortar-oraciones','mini-libro','en-dialogo-con-globos','sopa-de-letras'}
NO_EN_2 = {'caritas-verdad','tarjetas-memotest','soc-quien-hace-que','soc-entrevista','repasar-la-respuesta','juego-de-preguntas','mini-libro','recortar-la-respuesta'}
MAX = {1: (3, 24), 2: (7, 48)}       # (palabras por frase, palabras en toda la actividad)

def trozos(cuerpo):
    return [t.strip() for t in re.sub(r'<[^>]+>', '\n', cuerpo).split('\n') if t.strip() and t.strip() != 'EJEMPLO']

def palabras(t): return re.findall(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,}', t)

def motivo(grado, recurso, acto):
    """None si la actividad puede ir; si no, por qué no."""
    if grado > 2: return None
    if grado == 1 and recurso != 'calculadora':
        visible = '\n'.join(trozos(re.sub(r'<style.*?</style>', '', acto.cuerpo, flags=re.S))) + '\n' + acto.orden
        if re.search(r'[×÷]|\bTABLA DEL\b', visible, re.I): return 'en 1º no se multiplica ni se divide'
        if any(int(n.replace('.', '')) > 100 for n in re.findall(r'(?<!\d)\d{1,3}(?:\.\d{3})+|\d+', visible)): return 'en 1º los números llegan hasta 100'
    if recurso in (NO_EN_1 if grado == 1 else NO_EN_2): return 'pide leer o escribir de más para ese grado'
    if 'class="tabla' in acto.cuerpo and 'sentidos' not in acto.cuerpo: return 'tiene una tabla para escribir'
    por, total = MAX[grado]; ts = trozos(acto.cuerpo)
    largo = next((t for t in ts if len(palabras(t)) > por), None)
    if largo: return f'frase larga: {largo[:50]}'
    if sum(len(palabras(t)) for t in ts) > total: return 'demasiado texto'
    if len(palabras(acto.orden)) > 5: return 'orden larga'
    if grado == 1 and recurso in ('recortar-y-clasificar', 'unir-parejas', 'numerar-en-orden'):
        suelto = next((t for t in ts if len(palabras(t)) > 1), None)
        if suelto: return f'en 1º no se lee más de una palabra: {suelto[:50]}'


# ═══ REGLA OBLIGATORIA: toda actividad tiene que practicar lo que enseña la lección ═══
# Variedad SIEMPRE dentro del tema: nada entra para rellenar ni para variar. Lo que no está habilitado acá, NO ENTRA.
# Vale para TODAS las materias y años: o la actividad se arma con los ejercicios de la propia lección (automático),
# o, donde las actividades son por tema (PRACTICA), el tema tiene que coincidir con el de la lección.
DE_LA_PROPIA_LECCION = {'unir-parejas', 'numerar-en-orden', 'juego-camino-correcto', 'recortar-y-clasificar'}   # usan sus ejercicios
DE_SUS_EJERCICIOS = {'l-encerrar', 'l-decidir', 'l-dibujar', 'l-escribir', 'l-recortar', 'l-repasar', 'l-unir', 'l-elegir-numero', 'l-si-no', 'l-resultado', 'l-decir', 'l-escribir-bien-la-oracion',
                     'clasificar-en-tabla', 'ordenar-y-explicar', 'completar-con-banco'}
SUMA = 'sumar/juntar sumar/agregar sumar/palitos sumar/cuenta'
RESTA = 'restar/sacar restar/atras restar/cuenta'
PRACTICA = {('matematica', 1): {
  'unir-los-puntos': 'contar falta saltos redondos',
  'pintar-la-cantidad': 'contar grupo leer',
  'dibujar-la-cantidad': 'contar grupo escribir',
  'contar-y-escribir': 'contar grupo',
  'unir-grupo-y-numero': 'contar grupo',
  'repasar-numeros': 'contar falta leer escribir',
  'encerrar-el-que-tiene-mas': 'mas_menos igual',
  'igual-o-distinto': 'mas_menos igual',
  'dibujar-para-igualar': 'igual agregar',
  'unir-de-a-uno': 'parejas alcanza restar/comparar',
  'tren-de-numeros': 'falta redondos saltos decenas_op/contar10 decenas_op/atras10',
  'camino-de-saltos': 'falta redondos saltos decenas_op/contar10 decenas_op/atras10 calcu/uno_diez',
  'anterior-y-siguiente': 'anterior_siguiente redondo',
  'globos-en-orden': 'falta ordenar3 mayor_menor',
  'signo-mayor-menor': 'comparar2 mayor_menor',
  'mate-pintar-numeros-y-descubrir': 'comparar2 mayor_menor',
  'cuadro-de-numeros': 'cuadro',
  'recta-numerica': 'recta100',
  'mate-ubicar-en-la-recta': 'recta100',
  'mate-saltos-en-la-recta': 'recta100 decenas_op/contar10',
  'bloques-y-numero': 'decena decenas',
  'dibujar-en-bloques': 'decenas',
  'armar-con-tarjetas': 'decenas',
  'mate-encerrar-la-cifra': 'decenas',
  'contar-plata': 'dinero',
  'pagar-justo': 'dinero',
  'sumar-con-dibujos': SUMA + ' problema/juntar problema/agregar problema/avanzar',
  'cuentas-con-lugar': SUMA + ' ' + RESTA + ' decenas_op/sumar decenas_op/restar problema/quitar calcu/teclas',
  'pintar-segun-resultado': 'sumar/cuenta sumar/agregar restar/cuenta restar/sacar dobles/tabla dobles/iguales decenas_op/sumar decenas_op/restar',
  'piramide': 'sumar/cuenta',
  'mate-pintar-cuentas-y-descubrir': 'sumar/cuenta sumar/juntar',
  'mate-dados': 'diez/dados sumar/juntar sumar/cuenta',
  'mate-domino': 'sumar/cuenta restar/cuenta restar/sacar',
  'mate-casitas-de-numeros': 'diez sumar/juntar sumar/cuenta decenas_op/sumar problema/completar',
  'restar-tachando': 'quitar problema/quitar ' + RESTA,
  'tachar-para-que-queden': 'quitar problema/quitar restar/sacar restar/cuenta',
  'caja-de-diez': 'decena diez/cuadro diez/falta',
  'amigos-del-diez': 'diez',
  'espejo-de-dobles': 'dobles/espejo dobles/iguales dobles/tabla',
  'inventar-un-problema': 'problema',
  'calculadora': 'calcu/partes calcu/teclas',
  'mate-maquina-de-cambiar': 'calcu/uno_diez',
}}
_M1 = ('decenas/cuantas decenas/armar parejas alcanza restar/comparar problema/comparar agregar quitar cuadro/fila cuadro/falta cuadro/columna cuadro/bajar anterior_siguiente redondo '
       'redondos saltos ordenar3/desc ordenar3/asc recta100/saltar dinero/contar dinero/pagar dinero/falta diez/falta dobles/espejo dobles/iguales dobles/casi '
       'decenas_op/restar decenas_op/sumar problema/juntar problema/agregar problema/avanzar problema/quitar problema/operacion problema/mezcla '
       'calcu/partes calcu/controlar calcu/uno_diez')
for _n in ('m1-encerrar-la-respuesta', 'm1-unir-con-la-respuesta', 'm1-resolver-y-escribir', 'm1-recortar-y-pegar'):
    PRACTICA[('matematica', 1)][_n] = _M1       # el ejercicio se arma con el tema de la propia lección
RESTAN = {'quitar', 'restar/sacar', 'restar/atras', 'restar/comparar', 'restar/cuenta', 'decenas_op/restar', 'decenas_op/atras10',
          'problema/quitar', 'problema/comparar', 'problema/falta_resta'}

def temas_de(modos):
    out = set()
    for d in modos:
        m = d.get('modo'); q = d.get('que') or d.get('tipo') or d.get('orden')
        if m: out |= {m} | ({f'{m}/{q}'} if q else set())
    return out

def no_practica(L, recurso, acto):
    """None si la actividad practica lo que enseña la lección; si no, el motivo. Por defecto NO entra."""
    tabla = PRACTICA.get((L.materia, L.grado))
    if tabla is None:          # sin lista a mano: solo lo que se arma con los ejercicios de la propia lección
        if recurso in DE_LA_PROPIA_LECCION or recurso in DE_SUS_EJERCICIOS: return None
        return 'no se arma con los ejercicios de esta lección'
    if recurso in DE_SUS_EJERCICIOS: return 'esta materia usa sus actividades por tema'
    if recurso in DE_LA_PROPIA_LECCION: return None
    temas = temas_de(L.modos)
    mixta = 'SUMA O RESTA' in L.titulo.upper()
    if mixta and recurso.startswith('m1-'): return None
    if not temas & set(tabla.get(recurso, '').split()): return 'no practica lo que enseña esta lección'
    especificos = {t for t in temas if '/' in t or t == 'quitar'}
    if especificos and especificos <= RESTAN and re.search(r'\d\s*\+\s*\d', '\n'.join(trozos(acto.cuerpo))): return 'pone sumas en una lección de resta'
