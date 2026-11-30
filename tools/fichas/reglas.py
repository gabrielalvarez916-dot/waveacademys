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
