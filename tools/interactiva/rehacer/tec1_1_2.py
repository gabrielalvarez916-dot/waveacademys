# -*- coding: utf-8 -*-
# Tecnología I (Avanzado) · Misiones 1 y 2: lección interactiva (escrita en sesión), 4 actividades por nivel, generales y examen.
# Las clases animadas y la carpeta NO se tocan.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from armar import *

def MC(p, o, c, e, n='aplicar'): return {"t": "multiple_choice", "p": p, "o": o, "r": {"correcta": c}, "e": e, "n": n}
def TF(p, c, e, n='recordar'): return {"t": "true_false", "p": p, "o": ["Verdadero", "Falso"], "r": {"correcta": c}, "e": e, "n": n}
def ORD(p, orden, e, n='aplicar'): return {"t": "ordering", "p": p, "o": list(orden), "r": {"orden": list(orden)}, "e": e, "n": n}
def UNI(p, pares, e, n='aplicar'): return {"t": "matching", "p": p, "o": {"izquierda": [a for a, b in pares], "derecha": [b for a, b in pares]}, "r": {"pares": dict(pares)}, "e": e, "n": n}
def CLA(p, cats, el, e, n='aplicar'): return {"t": "classify", "p": p, "o": {"elementos": [a for a, b in el], "categorias": cats}, "r": {"categorias": dict(el)}, "e": e, "n": n}
def LIN(p, seg, tocar, e, n='error'): return {"t": "tap_text", "p": p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": tocar}, "e": e, "n": n}
def MS(p, o, cs, e, n='analizar'): return {"t": "multi_select", "p": p, "o": o, "r": {"correctas": cs}, "e": e, "n": n}
def SA(p, acepta, e, n='aplicar'): return {"t": "short_answer", "p": p, "r": {"acepta": acepta}, "e": e, "n": n}
def KW(p, ayuda, grupos, minimo, e, n='aplicar'): return {"t": "keywords", "p": p, "o": {"ayuda": ayuda}, "r": {"grupos": grupos, "minimo": minimo}, "e": e, "n": n}
def FB(p, huecos, e, n='aplicar'): return {"t": "fill_blank", "p": p, "r": {"huecos": huecos}, "e": e, "n": n}

_rng = random.Random(1202)
def _distinta(a):
    b = list(a)
    for _ in range(200):
        _rng.shuffle(b)
        if all(x != y for x, y in zip(a, b)): return b
    return a[1:] + a[:1]
def mezclar_pregunta(q):
    t = q['t']
    if t in ('multiple_choice', 'multi_select') and '[[vistas' not in q['p']: _rng.shuffle(q['o'])
    elif t == 'ordering': q['o'] = _distinta(q['o'])
    elif t == 'matching': q['o']['derecha'] = _distinta(q['o']['derecha'])
    elif t == 'classify': _rng.shuffle(q['o']['elementos'])

def eleg(cons, items): return m('elegir_x', consigna=cons, items=[{'cons': a, 'ops': b, 'ayuda': c} for a, b, c in items])
def clas(cons, cajas, items): return m('clasificar_x', consigna=cons, cajas=cajas, items=items, cuantos=5)

# =====================================================================================================
# MISIÓN 1
# =====================================================================================================
L1 = {}
L1['1'] = {'temas': [
 T('El recorrido de un diseño',
   m('proceso_diseno', modo='fases', det=['En la entrada de la casa, las zapatillas embarradas ensucian el piso.', 'Tiene que frenar el barro y entrar en el espacio de la puerta.', 'Un felpudo, un estante afuera o una rejilla para raspar la suela.', 'Se comparan las tres ideas con lo que tienen que cumplir.', 'Armamos una primera rejilla de prueba con listones sobrantes.', 'La usamos con barro de verdad; si no alcanza, volvemos atrás.']),
   m('proceso_diseno_x'),
   ('Proceso de diseño', 'El proceso de diseño es un camino ordenado para pasar de un problema a una solución que funcione y se pueda comprobar.'),
   'Seguir fases evita construir lo primero que se nos ocurre y descubrir al final que no servía. El orden tiene una lógica: cada fase usa lo que se decidió antes, aunque se puede volver atrás cuando algo falla.',
   ['Primero se entiende el problema y qué debe cumplir la solución.', 'Después se proponen ideas, se elige una y se arma un prototipo.', 'El ensayo muestra qué mejorar; ahí se puede volver a una fase anterior.']),
 T('Definir bien el problema',
   m('versiones', rotulo='Enunciado', items=[
     {'nombre': 'La bici', 'texto': '{{Quiero hacer un gancho.|Nombra una solución antes de explicar qué pasa.}} → {{En el pasillo, la bicicleta se cae|Cuenta qué pasa y dónde.}} {{cada vez que alguien pasa por al lado|Dice cuándo pasa.}} {{y golpea a las personas.|Muestra a quién afecta.}}'},
     {'nombre': 'Las pinturas', 'texto': '{{Hay que comprar una caja.|Ya decidió la respuesta: una caja.}} → {{En el taller, los frascos de témpera ruedan|Qué pasa y dónde.}} {{cuando se mueve la mesa|Cuándo pasa.}} {{y el grupo pierde tiempo juntándolos.|A quién afecta y por qué importa.}}'}]),
   eleg('Elegí la frase que plantea el problema sin decidir todavía la solución.', [
     ('En la puerta de casa hay un problema con la lluvia.', ['Al llegar con el paraguas mojado, el agua forma un charco en la entrada', 'Hay que construir un paragüero de madera', 'Quiero pintar la puerta'], 'Buscá la frase que cuenta qué pasa, no qué objeto hacer.'),
     ('En el aula pasa algo con los abrigos.', ['Los abrigos apilados en las sillas se caen y se pisan', 'Hay que atornillar diez percheros', 'Vamos a comprar un armario'], 'La solución todavía no se elige.'),
     ('En la cocina pasa algo al cocinar.', ['La hoja de la receta se moja y se mancha mientras cocinamos', 'Hay que hacer un atril de alambre', 'Quiero plastificar todo'], 'El problema describe la situación.')]),
   ('Problema', 'El problema es la situación que molesta o la necesidad sin resolver; se describe diciendo qué pasa, dónde, cuándo y a quién afecta.'),
   'Si el problema se escribe como una solución, las demás ideas quedan afuera sin haberlas pensado. Describir la situación con detalle abre varias respuestas posibles y después ayuda a comprobar si la elegida sirvió.',
   ['Preguntate qué pasa, dónde, cuándo y a quién afecta.', 'No nombres todavía el objeto que querés construir.', 'Error típico: empezar con «quiero hacer…» en lugar de contar la situación.']),
 T('Requisitos y restricciones',
   m('proceso_diseno', modo='elegir', filtro={'alts': [['🟫', 'felpudo grande'], ['🪜', 'rejilla de listones'], ['🛒', 'mueble comprado']], 'filas': [['Frena el barro (requisito)', '✅', '✅', '✅'], ['Entra en 60 cm de ancho (restricción)', '❌', '✅', '✅'], ['Sin gastar plata (restricción)', '✅', '✅', '❌']], 'fin': 'Solo B cumple todo'}),
   clas('¿Es un requisito (lo que debe lograr) o una restricción (un límite)?', ['Requisito', 'Restricción'], [['Que la bicicleta quede parada', 0], ['Que sostenga el paraguas y junte el agua', 0], ['Que la hoja de la receta se pueda leer', 0], ['Que los frascos no rueden', 0], ['Solo hay 40 cm de espacio libre', 1], ['Usar únicamente materiales que ya tenemos', 1], ['Terminarlo en dos clases', 1], ['No se puede agujerear la pared', 1]]),
   ('Requisito y restricción', 'Un requisito es algo que la solución tiene que lograr; una restricción es un límite que hay que respetar, como el espacio, el tiempo o los materiales.'),
   'Escribirlos antes de pensar ideas da una vara para juzgarlas: una idea linda que no cumple un requisito o rompe un límite no resuelve el problema. Conviene que se puedan comprobar mirando, midiendo o probando.',
   ['Requisito: responde «¿qué tiene que hacer?».', 'Restricción: responde «¿qué límite no puedo pasar?» (espacio, tiempo, materiales, costo).', 'Mejor «entra en 60 cm» que «que no sea muy grande».'])],
 'recuerda': [
  R('Problema', 'Un problema es una necesidad sin resolver que se describe diciendo qué pasa, dónde y a quién afecta.', 'La bicicleta se cae en el pasillo.'),
  R('Requisito', 'Un requisito es algo que la solución tiene que lograr para que sirva de verdad.', 'Que la bicicleta quede parada.'),
  R('Restricción', 'Una restricción es un límite que el diseño tiene que respetar sí o sí.', 'Hay solo 40 cm libres.'),
  R('Fases del diseño', 'Las fases del diseño son problema, requisitos, ideas, elección, prototipo y ensayo, y se puede volver atrás.', 'Si el ensayo falla, se buscan otras ideas.')]}

L1['2'] = {'temas': [
 T('Proponer alternativas distintas',
   m('esquema', items=[{'nombre': 'La puerta', 'raiz': 'La puerta se golpea con el viento', 'ramas': [['A: trabar desde abajo', ['una cuña'], 'Frena la puerta metiéndose entre ella y el piso.'], ['B: hacer peso', ['una bolsa de arena'], 'Usa el peso para que el viento no la mueva.'], ['C: sujetar desde la pared', ['una soga con gancho'], 'La sostiene abierta desde un punto fijo.']]}]),
   m('unir_x', consigna='Uní cada idea con la manera en que resuelve el problema.', items=[{'pares': [['Bolsa de arena', 'usa el peso'], ['Cuña', 'traba desde el piso'], ['Soga con gancho', 'sujeta desde la pared']]}, {'pares': [['Imán en la puerta', 'usa atracción magnética'], ['Burlete grueso en el marco', 'amortigua el golpe'], ['Pasador', 'fija con una pieza que entra en un hueco']]}]),
   ('Alternativa', 'Una alternativa es una de las distintas ideas posibles para resolver el mismo problema, pensada para compararla con otras antes de decidir.'),
   'Con una sola idea no hay nada que comparar y no sabemos si había algo mejor. Las alternativas valen cuando son distintas en su manera de funcionar, no solo en el color o el adorno.',
   ['Proponé al menos tres antes de elegir.', 'No descartes ni critiques mientras estás proponiendo.', 'Error típico: dibujar tres veces la misma idea con cambios de adorno.']),
 T('Criterios y tabla de decisión',
   m('matriz_decision', caso={'alts': [['📎', 'soga con broches'], ['🌡️', 'varillas junto a la ventana'], ['📦', 'caja con rejilla']], 'crit': ['Función: seca los guantes', 'Materiales que hay', 'Seguridad', 'Costo aproximado'], 'pts': [[2, 3, 1], [3, 2, 2], [3, 2, 3], [3, 2, 1]]}),
   m('matriz_decision_x'),
   ('Criterio', 'Un criterio es un aspecto que se usa para comparar todas las alternativas con la misma vara, como la función, los materiales, la seguridad o el costo.'),
   'La tabla de decisión pone las alternativas en columnas y los criterios en filas. Cada casillero recibe de uno a tres puntos y la suma de cada columna permite comparar sin elegir por gusto.',
   ['Tres es lo mejor y uno lo más flojo; en costo, tres es lo más barato.', 'Todas las alternativas se puntúan con los mismos criterios.', 'Cada puntaje tiene que poder explicarse.']),
 T('Desempatar y justificar',
   m('versiones', rotulo='Justificación', items=[
     {'nombre': 'Elegimos la cuña', 'texto': '{{Elegimos la cuña porque nos gustó.|No usa ningún criterio: es solo gusto.}} → {{Elegimos la cuña: sumó 10 puntos, igual que la soga.|Cuenta el resultado, incluido el empate.}} {{La función pesa más,|Dice cuál es el criterio más importante.}} {{y la cuña frenó mejor la puerta.|Desempata con ese criterio.}}'},
     {'nombre': 'Elegimos el gancho', 'texto': '{{Es la mejor y listo.|No explica nada.}} → {{El gancho sacó 11 puntos y las otras 9 y 8.|Muestra los datos de la tabla.}} {{Lo más fuerte es que usa materiales que ya tenemos;|Nombra un punto fuerte.}} {{su punto flojo es que hay que fijarlo bien.|Reconoce una desventaja.}}'}]),
   eleg('Leé el caso y elegí la decisión bien justificada.', [
     ('A y B suman 9. El criterio más importante es la seguridad: A tiene 3 y B tiene 2.', ['Elegir A, porque gana en seguridad, el criterio más importante', 'Elegir B, porque se ve más linda', 'Elegir cualquiera, porque empataron'], 'Mirá el criterio que más pesa.'),
     ('C suma 11, A suma 8 y B suma 7. C tiene 1 punto en costo.', ['Elegir C por su puntaje total y avisar que el costo es su punto flojo', 'Elegir A porque la pensé primero', 'Elegir C y ocultar que es cara'], 'Una buena justificación también cuenta lo flojo.'),
     ('A y C empatan en 10. Lo principal es que funcione: A tiene 2 y C tiene 3.', ['Elegir C, que gana en función', 'Elegir A, porque está primera en la tabla', 'Sumar un punto a la que más me gusta'], 'No se cambian los puntos para que gane una.')]),
   ('Justificación', 'Justificar una elección es explicar por qué se eligió una alternativa usando los criterios y los puntajes, incluyendo sus puntos fuertes y flojos.'),
   'Una elección justificada se puede revisar: otra persona entiende cómo se decidió y puede discutir un puntaje con razones. Cuando dos columnas empatan, manda el criterio más importante para ese problema.',
   ['En un empate, decide el criterio de más peso.', 'Nombrá los datos de la tabla, no «me gusta».', 'No cambies puntos para que gane tu favorita.'])],
 'recuerda': [
  R('Alternativas', 'Las alternativas son ideas distintas para resolver el mismo problema, que después se comparan entre sí.', 'Cuña, peso o soga.'),
  R('Criterios', 'Un criterio es un aspecto con el que se comparan todas las alternativas por igual.', 'La seguridad.'),
  R('Tabla de decisión', 'La tabla de decisión puntúa cada alternativa en cada criterio y suma cada columna.', 'A suma 11 y B suma 9.'),
  R('Desempate', 'Si dos alternativas empatan, se mira el criterio más importante para el problema.', 'Gana la que mejor funciona.')]}

L1['3'] = {'temas': [
 T('Perspectiva y tres vistas',
   m('vistas_dibujo', modo='vistas', pieza=['211', '100'], fijo=True), m('vistas_dibujo_x'),
   ('Vista', 'Una vista es el dibujo de un objeto mirado derecho desde un lado: de frente, desde arriba o de costado, sin dar sensación de volumen.'),
   'La perspectiva muestra el objeto con volumen y ayuda a imaginarlo, pero cuesta medir en ella porque las caras se ven inclinadas. Las vistas separan cada lado para dibujar formas y tamaños con precisión.',
   ['De frente se mira desde adelante; superior, desde arriba; lateral, de costado.', 'Las tres vistas tienen que corresponder al mismo objeto.', 'Error típico: dibujar una vista con volumen, como si fuera perspectiva.']),
 T('Qué medida muestra cada vista',
   m('medidas_vistas'), m('medidas_vistas_x'),
   ('Medidas de una pieza', 'Las tres medidas de una pieza son el ancho, el alto y la profundidad, y cada vista permite leer solamente dos de ellas.'),
   'Saber qué se lee en cada vista sirve para anotar las medidas donde corresponde y para revisar un plano. Como cada medida aparece en dos vistas, si no coinciden hay un error que corregir antes de construir.',
   ['Frente: ancho y alto.', 'Superior: ancho y profundidad.', 'Lateral: profundidad y alto.']),
 T('El corte: mirar por dentro',
   m('vistas_dibujo', modo='corte', fijo=True),
   eleg('Elegí el dibujo que conviene en cada caso.', [
     ('Querés mostrar qué espesor tienen las paredes de una maceta.', ['Un corte', 'Una vista de frente desde afuera', 'Solo el nombre del material'], 'El espesor está por dentro.'),
     ('Querés que alguien se imagine cómo va a quedar un banco terminado.', ['Una perspectiva', 'Un corte de una pata', 'Una lista de materiales'], 'Hace falta ver el volumen.'),
     ('Querés indicar cuánto miden el ancho y el alto del frente de un cajón.', ['La vista de frente con medidas', 'Una perspectiva sin medidas', 'Una foto del taller'], 'Las medidas se leen mejor sin inclinación.'),
     ('Un termo tiene dos paredes y querés mostrar el espacio entre ellas.', ['Un corte', 'La vista superior del termo cerrado', 'Un dibujo de la tapa'], 'Hay que ver el interior.')]),
   ('Corte', 'Un corte es un dibujo que muestra una pieza como si se la hubiera partido, para ver su interior, sus huecos y el espesor de sus paredes.'),
   'Las vistas desde afuera no cuentan qué hay adentro. El corte se usa cuando el interior importa para construir o entender el objeto. La zona que quedó partida se marca con rayitas para distinguirla del hueco.',
   ['Lo rayado es material atravesado por el corte.', 'Lo que no está rayado puede ser un hueco.', 'Se elige el dibujo según la pregunta: volumen, medidas o interior.'])],
 'recuerda': [
  R('Perspectiva', 'La perspectiva es un dibujo que muestra el objeto con volumen para imaginar cómo se ve.', 'Un banco dibujado con tres caras.'),
  R('Vista de frente', 'La vista de frente muestra el ancho y el alto del objeto mirado desde adelante.', 'El frente de un cajón.'),
  R('Vistas superior y lateral', 'La vista superior muestra ancho y profundidad; la lateral muestra profundidad y alto.', 'Una mesa vista desde arriba.'),
  R('Corte', 'Un corte muestra el interior de una pieza como si estuviera partida.', 'El espesor de una maceta.')]}

L1['4'] = {'temas': [
 T('Un criterio de aprobación claro',
   m('banco_ensayo', modo='criterio'), m('banco_ensayo_x'),
   ('Ensayo', 'Un ensayo es una prueba planificada de un prototipo, en condiciones definidas de antemano, para saber si cumple lo que se le pide.'),
   'El criterio de aprobación se escribe antes de probar para que nadie lo acomode después según el resultado. Tiene que decir qué se prueba, en qué condiciones y qué debe pasar para aprobar, con números cuando se pueda.',
   ['Un prototipo es una primera versión hecha para probar.', '«Que ande bien» no sirve: cada persona lo entiende distinto.', 'Un buen criterio da la misma respuesta a cualquiera que lo compruebe.']),
 T('Registrar lo que pasó',
   m('registro_ensayo'),
   clas('¿Es un dato que se puede registrar o una opinión suelta?', ['Dato para el registro', 'Opinión'], [['Aguantó 40 segundos', 0], ['Se volcó hacia atrás', 0], ['La base medía 9 cm', 0], ['Se dobló una pata en el intento 2', 0], ['Quedó re lindo', 1], ['Creo que ya está bien', 1], ['A mí me convence', 1], ['Es el mejor de todos', 1]]),
   ('Registro', 'El registro es la anotación ordenada de cada intento: qué versión se probó, qué se midió, qué pasó y si cumplió el criterio de aprobación.'),
   'La memoria se confunde y cambia los detalles. Con una tabla se pueden comparar los intentos, buscar la causa de una falla y mostrarle a otra persona cómo se llegó a la versión final.',
   ['Se anotan todos los intentos, también los que salen mal.', 'Los datos medidos van separados de las opiniones.', 'La falla se describe: qué pasó y cuándo.']),
 T('Mejorar y volver a ensayar',
   m('banco_ensayo', modo='mejora'),
   m('ordenar_x', consigna='Ordená los pasos para mejorar un prototipo.', items=[
     {'lista': ['Ensayar la primera versión', 'Anotar que la silla de cartón se hunde en el centro', 'Agregar un refuerzo debajo del asiento', 'Repetir el mismo ensayo']},
     {'lista': ['Probar el barrilete', 'Registrar que gira y cae', 'Alargar solamente la cola', 'Volar otra vez en el mismo lugar y comparar']},
     {'lista': ['Cargar el puente de papel con monedas', 'Anotar que se hunde con 10 monedas', 'Plegar el papel y no cambiar nada más', 'Cargarlo otra vez con las mismas monedas']}]),
   ('Mejora', 'Mejorar es cambiar el diseño según lo que mostró el ensayo y después repetir la misma prueba para comprobar si el cambio dio resultado.'),
   'Si se cambian varias cosas juntas, no se puede saber cuál produjo la diferencia. Por eso conviene modificar una sola y mantener iguales las condiciones. Que un ensayo falle da información útil para la próxima versión.',
   ['Primero se busca la causa probable de la falla.', 'Se cambia una sola cosa por vez.', 'El nuevo ensayo usa el mismo criterio y las mismas condiciones.'])],
 'recuerda': [
  R('Prototipo', 'Un prototipo es una primera versión de la solución que se hace para probarla y mejorarla.', 'Un atril de cartón.'),
  R('Criterio de aprobación', 'El criterio de aprobación dice qué tiene que pasar en el ensayo para considerar que funciona.', 'Aguanta 3 minutos sin volcarse.'),
  R('Registro', 'El registro es la anotación de cada intento, con los datos medidos y lo que pasó.', 'Intento 1: 40 segundos.'),
  R('Un cambio por vez', 'Al mejorar se cambia una sola cosa y se repite el mismo ensayo para comparar.', 'Solo se agranda la base.')]}

A1 = {
'1': [
 ORD('[[etapas]] Un grupo quiere resolver que las pelotas del patio se pierden. Ordená lo que hace, desde el principio.', ['Contar qué pasa con las pelotas', 'Escribir qué debe cumplir la solución', 'Proponer varias ideas', 'Elegir una idea', 'Armar un prototipo', 'Probarlo y mejorarlo'], 'Se parte del problema y cada fase usa lo anterior.'),
 CLA('[[esquema]] Para un soporte de mochilas, ubicá cada frase.', ['Requisito', 'Restricción'], [('Que sostenga tres mochilas', 'Requisito'), ('Que se puedan sacar fácil', 'Requisito'), ('Solo hay 50 cm de pared', 'Restricción'), ('Usar madera sobrante', 'Restricción')], 'Requisito: lo que debe lograr. Restricción: un límite.'),
 MC('[[comparar]] Cuatro compañeros escriben el problema de un comedor ruidoso. ¿Cuál lo plantea sin decidir todavía la solución?', ['Al arrastrar las sillas en el almuerzo, el ruido no deja conversar', 'Hay que pegar fieltro en las patas', 'Quiero comprar sillas nuevas de plástico'], 'Al arrastrar las sillas en el almuerzo, el ruido no deja conversar', 'Cuenta qué pasa, cuándo y a quién afecta; no nombra la solución.', 'analizar'),
 KW('El prototipo de Tomi no cumple un requisito. Él dice que entonces el proyecto fracasó y hay que abandonarlo. Corregilo: ¿qué puede hacer?', 'Pensá en el recorrido del diseño.', [['volver', 'regres*', 'revis*', 'retroced*'], ['mejor*', 'cambi*', 'otra idea', 'ideas', 'modific*']], 2, 'Se puede volver a una fase anterior, mejorar o buscar otra idea y probar de nuevo.', 'error')],
'2': [
 UNI('[[causas]] Uní cada manera de decidir con lo que suele pasar.', [('Proponer una sola idea', 'No hay con qué compararla'), ('Puntuar cada idea con criterios distintos', 'La comparación queda despareja'), ('Elegir solo por gusto', 'No se puede explicar con datos'), ('Anotar los puntos en una tabla', 'Otra persona puede revisar la decisión')], 'Las alternativas se comparan con la misma vara.', 'analizar'),
 SA('Tres ideas para secar botas se puntúan así. Función: A 2, B 3, C 1. Seguridad: A 3, B 2, C 2. Costo: A 1, B 3, C 3. ¿Qué letra suma más?', ['B', 'la B', 'b', 'la b'], 'A suma 6, B suma 8 y C suma 6.'),
 LIN('[[error]] Un grupo eligió un perchero. Tocá el paso que está mal hecho.', ['Propusimos tres ideas distintas.', 'Fijamos los criterios: función, seguridad y costo.', 'Le sumamos 2 puntos a nuestra favorita para que ganara.', 'Sumamos cada columna.'], [2], 'No se cambian los puntajes para que gane una alternativa.'),
 MC('Dos alternativas para guardar patines empatan en 10 puntos. La seguridad es lo más importante: la repisa alta tiene 1 y el cajón bajo tiene 3. ¿Qué corresponde hacer?', ['Elegir el cajón bajo, porque gana en lo más importante', 'Elegir la repisa alta, porque ocupa menos lugar', 'Elegir al azar, porque el total es el mismo'], 'Elegir el cajón bajo, porque gana en lo más importante', 'El empate se resuelve con el criterio de más peso.', 'analizar')],
'3': [
 MC('[[vistas:211/001,superior,A]] Mirá la pieza de cubos. ¿Qué dibujo es su vista superior?', ['A', 'B', 'C'], 'A', 'Desde arriba se ven los lugares ocupados por cubos.'),
 UNI('[[causas]] Uní cada necesidad con el dibujo que la resuelve.', [('Imaginar el volumen de un buzón', 'Perspectiva'), ('Medir su ancho y su alto', 'Vista de frente'), ('Medir su ancho y su profundidad', 'Vista superior'), ('Ver el espesor de su chapa', 'Corte')], 'Cada dibujo responde una pregunta distinta.'),
 CLA('Una caja mide 20 cm de ancho, 12 cm de alto y 7 cm de profundidad. ¿En qué dos vistas se lee cada medida?', ['Frente y superior', 'Frente y lateral', 'Superior y lateral'], [('20 cm', 'Frente y superior'), ('12 cm', 'Frente y lateral'), ('7 cm', 'Superior y lateral')], 'Cada medida aparece en dos vistas.', 'analizar'),
 SA('En el plano de un cofre, la vista de frente marca 30 cm de ancho y la superior marca 25 cm de ancho. Hay un error. ¿Qué medida no coincide? Escribí una palabra.', ['ancho', 'el ancho'], 'El ancho tiene que ser igual en las dos vistas.', 'error')],
'4': [
 CLA('El criterio de un portalámparas de cartón tiene tres partes. Ubicá cada frase.', ['Qué se prueba', 'En qué condiciones', 'Cuándo aprueba'], [('Que la lámpara apagada quede sostenida', 'Qué se prueba'), ('Apoyado en una mesa plana', 'En qué condiciones'), ('Durante 10 minutos', 'En qué condiciones'), ('No se inclina ni se cae', 'Cuándo aprueba')], 'Un criterio claro dice qué, cómo y cuándo aprueba.', 'analizar'),
 MC('[[comparar]] Un equipo va a probar un paraguas para macetas. ¿Qué criterio de aprobación está bien escrito?', ['Con 1 litro de agua echado desde arriba, la tierra queda seca', 'Tiene que cubrir bastante bien', 'Tiene que gustarle a todo el grupo'], 'Con 1 litro de agua echado desde arriba, la tierra queda seca', 'Dice qué se prueba, en qué condiciones y cuándo aprueba.'),
 LIN('[[error]] Revisá cómo trabajó el grupo con su avión de cartón y tocá el paso equivocado.', ['Escribimos: aprueba si planea 3 metros.', 'Lanzamos y anotamos que planeó 1 metro.', 'Cambiamos juntos las alas, el peso y el largo.', 'Repetimos el lanzamiento desde la misma altura.'], [2], 'Si se cambian tres cosas juntas, no se sabe cuál produjo la diferencia.'),
 KW('Un puente de palitos se rompió en el ensayo y Mía no quiere anotarlo porque salió mal. ¿Por qué conviene registrarlo igual?', 'Pensá para qué sirve ese dato después.', [['causa', 'por qué', 'porque falla*', 'falla'], ['mejor*', 'compar*', 'cambi*', 'arregl*', 'próxim*', 'otra versión']], 2, 'La falla anotada ayuda a buscar la causa, mejorar y comparar.', 'analizar')],
'5': [
 ORD('[[etapas]] Para un comedero de pájaros, ordená el trabajo desde el principio.', ['Describir que la comida se moja con la lluvia', 'Anotar qué debe cumplir y los límites', 'Dibujar tres ideas', 'Elegir con una tabla', 'Armar y ensayar una primera versión'], 'El recorrido va del problema a la prueba.'),
 MC('[[comparar]] Tres grupos cuentan cómo probaron su comedero de pájaros. ¿Cuál hizo un ensayo que se puede comprobar?', ['Escribió antes: aguanta 200 g durante 1 hora; probó y anotó el resultado', 'Lo colgó, lo miró un rato y dijo que estaba bien', 'Probó primero y después inventó qué tenía que pasar'], 'Escribió antes: aguanta 200 g durante 1 hora; probó y anotó el resultado', 'El criterio va antes y el resultado se registra.', 'analizar'),
 CLA('Para un banco de jardín, decidí qué es cada frase.', ['Requisito', 'Restricción', 'Criterio de aprobación'], [('Que permita sentarse', 'Requisito'), ('Usar solo madera sobrante', 'Restricción'), ('Aguanta 40 kg durante 2 minutos sin doblarse', 'Criterio de aprobación')], 'El criterio de aprobación dice cómo se comprueba.', 'analizar'),
 MS('Un equipo presenta su proyecto. ¿Qué cosas muestran que decidió y probó con orden?', ['Una tabla con tres alternativas puntuadas', 'El registro de cada intento', 'Un criterio escrito antes del ensayo', 'La frase «es la mejor porque sí»', 'Un puntaje cambiado al final para que gane una'], ['Una tabla con tres alternativas puntuadas', 'El registro de cada intento', 'Un criterio escrito antes del ensayo'], 'Hay datos que otra persona puede revisar.')],
}
E1 = [
 [1, MC('Lara escribe: «Hay que hacer un estuche rígido». Todavía no contó qué pasa. ¿Qué le falta para plantear el problema?', ['Describir la situación: qué pasa, dónde y a quién afecta', 'Elegir el color del estuche', 'Comprar los materiales antes de seguir'], 'Describir la situación: qué pasa, dónde y a quién afecta', 'El problema se describe antes de elegir la solución.', 'error')],
 [1, CLA('Se diseña un buzón para la puerta de un club. Clasificá.', ['Requisito', 'Restricción'], [('Que proteja las cartas de la lluvia', 'Requisito'), ('Que se pueda abrir para sacarlas', 'Requisito'), ('No puede pasar los 30 cm de ancho', 'Restricción'), ('Se arma en tres encuentros', 'Restricción')], 'Lo que debe lograr y los límites.')],
 [1, ORD('Ordená estas fases del diseño.', ['Problema', 'Requisitos y restricciones', 'Ideas', 'Elección', 'Prototipo', 'Ensayo y mejora'], 'Ese es el recorrido, con la posibilidad de volver atrás.', 'recordar')],
 [2, MC('Un grupo dibuja tres lámparas iguales que solo cambian de color. ¿Por qué no son buenas alternativas?', ['Porque funcionan de la misma manera', 'Porque tienen demasiados colores', 'Porque deberían ser solamente dos'], 'Porque funcionan de la misma manera', 'Las alternativas tienen que ser distintas en cómo resuelven.', 'analizar')],
 [2, SA('Para colgar herramientas: la idea A suma 3 + 2 + 2 puntos y la idea B suma 2 + 3 + 3. ¿Cuántos puntos tiene la que gana?', ['8', '8 puntos', 'ocho'], 'A suma 7 y B suma 8.')],
 [2, MS('¿Qué criterios sirven para comparar alternativas de un tendedero?', ['Que cumpla su función', 'La seguridad', 'El costo aproximado', 'Quién lo propuso primero', 'Cuál le gusta al más popular'], ['Que cumpla su función', 'La seguridad', 'El costo aproximado'], 'Los criterios se aplican igual a todas y hablan de la solución.', 'aplicar')],
 [3, UNI('Uní cada vista con las medidas que muestra.', [('De frente', 'Ancho y alto'), ('Superior', 'Ancho y profundidad'), ('Lateral', 'Profundidad y alto')], 'Cada vista muestra dos medidas.', 'recordar')],
 [3, MC('Un carpintero necesita saber qué profundidad tiene un mueble, pero solo recibió la vista de frente. ¿Qué otro dibujo le sirve?', ['La vista superior o la lateral', 'Otra copia de la vista de frente', 'El frente pintado de otro color'], 'La vista superior o la lateral', 'La profundidad aparece en la superior y en la lateral.', 'analizar')],
 [3, SA('Querés mostrar cómo es por dentro un silbato y qué espesor tienen sus paredes. ¿Cómo se llama el dibujo que conviene?', ['corte', 'un corte', 'el corte'], 'Un corte muestra el interior.')],
 [4, KW('El criterio de un portarretratos dice «tiene que quedar bien». Explicá qué problema tiene y escribí cómo lo mejorarías.', 'Pensá cómo lo comprobaría otra persona.', [['comprob*', 'medir', 'med*', 'claro', 'distint*', 'opin*'], ['segundos', 'minutos', 'sin caer*', 'sin volcar*', 'condici*', 'número*']], 2, 'No se puede comprobar. Mejor: «queda parado 5 minutos sin caerse».', 'error')],
 [4, TF('Si en un ensayo se cambian a la vez el material y el tamaño, se sabe con seguridad cuál produjo la mejora.', 'Falso', 'Con dos cambios juntos no se puede saber.', 'analizar')],
 [4, MC('El criterio dice: «el barquito flota 1 minuto con 5 monedas». En la prueba flotó 2 minutos con 3 monedas. ¿Qué se puede afirmar?', ['Todavía no se comprobó: faltaron 2 monedas', 'Aprobó, porque flotó el doble de tiempo', 'No aprobó, porque pasó más de 1 minuto'], 'Todavía no se comprobó: faltaron 2 monedas', 'El ensayo tiene que respetar las condiciones del criterio.', 'analizar')],
 [4, FB('Cada intento se anota en el ___, también cuando el prototipo falla.', [['registro']], 'El registro guarda todos los intentos.', 'recordar')],
]

# =====================================================================================================
# MISIÓN 2
# =====================================================================================================
FOTO = [['fotocopiar una hoja', [['m', 'papel y tinta'], ['e', 'electricidad'], ['i', 'cantidad: 20']], [['m', 'copias'], ['e', 'calor'], ['i', 'aviso: listo']]]]
MACETA = [['cocer macetas', [['m', 'macetas crudas'], ['e', 'gas'], ['i', 'tabla de cocción']], [['m', 'macetas cocidas'], ['m', 'macetas rotas'], ['e', 'calor que se escapa']]]]
PAPEL = {'nombre': 'reciclar papel', 'ini': 'papel y agua', 'b': [['desarmar', [['e', 'electricidad']], []], ['prensar', [['i', 'grosor pedido']], [['m', 'agua que sobra']]], ['secar', [['e', 'calor del sol']], [['m', 'vapor']]]], 'entre': ['pulpa', 'hoja húmeda'], 'fin': 'hoja'}

L2 = {}
L2['1'] = {'temas': [
 T('Un proceso transforma',
   m('flujos_bloques', proc=FOTO), m('flujos_bloques_x', proc=FOTO),
   ('Proceso', 'Un proceso es un conjunto de operaciones que transforman lo que entra, llamado insumo, en un producto que sirve para algo.'),
   'Mirar una actividad como proceso permite preguntar qué necesita y qué entrega, sin importar cómo es la máquina. Esas entradas y salidas se ordenan en tres flujos: materia, energía e información.',
   ['Materia: lo que se transforma o forma parte del producto.', 'Energía: lo que hace posible el cambio.', 'Información: lo que indica qué, cuánto, cómo o cuándo, y los avisos.']),
 T('Reconocer cada flujo',
   m('marcar', rotulo='Situación', items=[
     {'nombre': 'La impresión de remeras', 'texto': 'En un taller estampan {{remeras blancas|Materia: es lo que se transforma.}} con {{pintura|Materia: pasa a formar parte del producto.}}. La plancha usa {{electricidad|Energía: calienta la plancha.}} y la operaria mira {{el dibujo pedido|Información: indica qué estampar.}} y {{la temperatura anotada|Información: indica cómo operar.}}.'},
     {'nombre': 'La heladería', 'texto': 'Para hacer helado se usan {{leche y fruta|Materia: se transforman.}}. La máquina gira con {{electricidad|Energía: mueve las paletas.}}, siguiendo {{la receta|Información: dice qué y cuánto poner.}} hasta que suena {{la señal de aviso|Información: indica cuándo parar.}}.'}]),
   clas('¿Qué flujo es cada insumo?', ['Materia', 'Energía', 'Información'], [['Lana para tejer', 0], ['Agua para amasar arcilla', 0], ['Tela para cortar', 0], ['Electricidad de una licuadora', 1], ['Fuerza de las piernas en una máquina a pedal', 1], ['Calor de un horno de cerámica', 1], ['Molde de papel con medidas', 2], ['Orden de pedido', 2], ['Número que marca el termómetro', 2]]),
   ('Flujo de información', 'El flujo de información son los datos, órdenes y avisos que indican cómo operar o muestran cómo va el proceso, aunque no se transformen en producto.'),
   'La información no siempre se ve como un objeto: puede ser una orden hablada, un número en una pantalla o un sonido. El papel donde está escrita importa por lo que dice, no como material del producto.',
   ['¿Se transforma o queda en el producto? Es materia.', '¿Mueve, calienta o hace funcionar? Es energía.', '¿Dice o avisa algo? Es información. La energía no es solo electricidad.']),
 T('Lo que sale además del producto',
   m('flujos_bloques', proc=MACETA),
   eleg('Elegí qué representa cada salida.', [
     ('Al cortar tela para delantales quedan recortes.', ['Un desecho: materia que sale y no es el producto', 'Energía perdida', 'Un insumo de información'], 'Se puede tocar y no es lo que se quería fabricar.'),
     ('El motor de una cortadora se calienta mientras trabaja.', ['Energía que se pierde como calor', 'El producto principal', 'Un desecho de materia'], 'El calor no es lo que buscaba la cortadora.'),
     ('La balanza de una envasadora muestra cuántos paquetes salieron.', ['Información sobre el resultado', 'Materia transformada', 'Energía que hace posible el proceso'], 'Es un dato.'),
     ('De una fábrica de velas salen las velas terminadas.', ['El producto', 'Un desecho', 'Energía perdida'], 'Es lo que se quería obtener.')]),
   ('Salida', 'Una salida es todo lo que entrega un proceso: el producto buscado, los desechos, la energía que no se aprovecha y la información sobre el resultado.'),
   'Contar solo el producto deja afuera cosas que hay que guardar, limpiar o aprovechar mejor. Mirar todas las salidas ayuda a pensar cómo gastar menos material y energía en un proceso.',
   ['Un desecho es materia que sale y no es el producto buscado.', 'Parte de la energía suele salir como calor o ruido.', 'Un aviso o un conteo final son información de salida.'])],
 'recuerda': [
  R('Proceso', 'Un proceso es un conjunto de operaciones que transforman insumos en productos.', 'Fotocopiar una hoja.'),
  R('Materia', 'El flujo de materia es lo que se transforma o sale como producto o desecho.', 'Las macetas de arcilla.'),
  R('Energía', 'La energía es lo que hace posible la transformación, como el calor, la fuerza o la electricidad.', 'El gas del horno.'),
  R('Información', 'La información son datos, órdenes y avisos que indican o muestran cómo va el proceso.', 'El aviso de copias listas.')]}

L2['2'] = {'temas': [
 T('Tres industrias',
   m('rutas_industria'), m('rutas_industria_x'),
   ('Industria', 'Una industria es una actividad que transforma materias primas en productos mediante operaciones organizadas, usando personas, herramientas, máquinas y energía en cantidad.'),
   'La maderera, la textil y la alimentaria trabajan con materiales muy distintos y por eso sus operaciones cambian. Aun así, en las tres se puede seguir el camino desde la materia prima hasta el producto.',
   ['Maderera: aserrar, secar, cepillar y armar, entre otras.', 'Textil: lavar la fibra, hilar, tejer, teñir y confeccionar.', 'Alimentaria: limpiar, mezclar, calentar o enfriar y envasar.']),
 T('Una después de otra o a la vez',
   m('organizacion_produccion', modo='tiempo', fijo=True),
   eleg('¿Estas operaciones son en secuencia o simultáneas?', [
     ('En un taller de tejido, primero se hila la lana y con ese hilo se teje.', ['En secuencia', 'Simultáneas'], 'La segunda necesita lo que sale de la primera.'),
     ('Mientras una máquina envasa dulce, en otra olla se cocina la tanda siguiente.', ['Simultáneas', 'En secuencia'], 'Pasan al mismo tiempo.'),
     ('Una tabla se asierra y recién después se cepilla esa misma tabla.', ['En secuencia', 'Simultáneas'], 'Sobre la misma pieza, una espera a la otra.'),
     ('Una persona cose las mangas mientras otra cose los bolsillos.', ['Simultáneas', 'En secuencia'], 'Ninguna espera a la otra.')]),
   ('Secuencia y simultaneidad', 'Hay secuencia cuando una operación tiene que esperar a que termine otra, y hay simultaneidad cuando dos o más operaciones se hacen al mismo tiempo.'),
   'El orden depende de lo que cada operación necesita para empezar. Hacer a la vez las tareas que no se esperan entre sí puede acortar el tiempo total, si hay personas y herramientas para las dos.',
   ['Preguntá qué tiene que estar listo antes de empezar.', 'Dos tareas simultáneas necesitan sus propias manos o máquinas.', 'Unir piezas espera hasta que todas estén hechas.']),
 T('Manual, automática y el trabajo de las personas',
   m('quien_controla', modo='grados', fijo=True),
   clas('¿Qué está haciendo la persona en cada caso?', ['Hace la tarea con sus manos', 'Programa la máquina', 'Supervisa o controla'], [['Cose un botón con aguja', 0], ['Amasa a mano una masa chica', 0], ['Pinta con pincel un juguete', 0], ['Carga en la pantalla los minutos de cocción', 1], ['Elige en el tablero el dibujo que debe tejer la máquina', 1], ['Ingresa el largo al que cortará la sierra automática', 1], ['Mira que el envasado automático no se trabe', 2], ['Revisa que las prendas teñidas salgan parejas', 2], ['Detiene la línea al ver una pieza fallada', 2]]),
   ('Operación manual y automática', 'En una operación manual la persona hace y controla la tarea; en una automática una máquina la realiza siguiendo instrucciones, con menos intervención directa.'),
   'Entre un extremo y otro hay ayudas intermedias, como guías, topes o mecanismos. Cuando una máquina hace la tarea, las personas siguen participando: la preparan, la cargan, la programan, la vigilan y la reparan.',
   ['Automatizar cambia el trabajo de las personas; no hace que el proceso ande sin nadie.', 'Usar electricidad no alcanza para que algo sea automático.', 'Programar y supervisar son tareas distintas.'])],
 'recuerda': [
  R('Industria', 'Una industria transforma materias primas en productos con operaciones organizadas y en cantidad.', 'Transformar lana en bufandas.'),
  R('Secuencia', 'Dos operaciones están en secuencia cuando una necesita que la otra haya terminado.', 'Hilar y después tejer.'),
  R('Simultaneidad', 'Hay simultaneidad cuando dos o más operaciones de un proceso se hacen al mismo tiempo.', 'Coser mangas y bolsillos a la vez.'),
  R('Roles', 'En un proceso las personas pueden hacer tareas, programar máquinas, controlar y reparar.', 'Detener la línea ante una falla.')]}

L2['3'] = {'temas': [
 T('El diagrama de bloques',
   m('flujos_bloques', proc=[['afilar cuchillas', [['m', 'cuchilla gastada'], ['e', 'electricidad'], ['i', 'ángulo de filo']], [['m', 'cuchilla afilada'], ['m', 'polvo de metal'], ['e', 'calor y ruido']]]]),
   eleg('Pensá cómo se dibuja el diagrama de bloques de un molino de café.', [
     ('¿Qué va escrito adentro del bloque?', ['El proceso: moler', 'La marca del molino', 'El color de la máquina'], 'El bloque nombra la transformación.'),
     ('¿Dónde se dibuja la flecha de los granos que entran?', ['A la izquierda, apuntando al bloque', 'A la derecha, saliendo del bloque', 'Adentro del bloque, sin flecha'], 'Las entradas llegan al bloque.'),
     ('¿Dónde va el café molido?', ['En una flecha que sale del bloque', 'En una flecha que entra', 'En el nombre del bloque'], 'Es lo que entrega el proceso.'),
     ('¿Qué no hace falta dibujar?', ['La forma real del molino', 'Lo que entra', 'Lo que sale'], 'No es un dibujo del aspecto de la máquina.')]),
   ('Diagrama de bloques', 'Un diagrama de bloques representa un proceso con cajas que nombran transformaciones y flechas que muestran qué entra, qué sale y en qué dirección.'),
   'Sirve para explicar cómo funciona algo sin dibujar la máquina. Se escribe el nombre del proceso dentro del bloque, se ubican las entradas a la izquierda y las salidas a la derecha, y se nombra cada flecha.',
   ['La punta de la flecha indica hacia dónde va el flujo.', 'Flecha que llega: entrada. Flecha que se va: salida.', 'Cada flecha lleva el nombre de lo que transporta.']),
 T('Una flecha para cada flujo',
   m('versiones', rotulo='Diagrama', items=[
     {'nombre': 'Cargar un celular', 'texto': '{{Dibujamos tres flechas iguales y sin nombre.|No se sabe qué es cada una.}} → {{Usamos un trazo continuo para la materia,|Un tipo de trazo para un flujo.}} {{uno de rayas para la energía|Otro trazo distinto.}} {{y uno de puntos para la información.|Un tercer trazo.}} {{Abajo explicamos cada trazo.|La referencia permite leerlo.}}'},
     {'nombre': 'Un ventilador', 'texto': '{{La electricidad y la perilla tienen la misma flecha.|Energía e información se confunden.}} → {{La electricidad va con la flecha de energía|Muestra lo que hace posible el giro.}} {{y la posición de la perilla con la de información,|Muestra la orden.}} {{las dos explicadas en la referencia.|Cualquiera puede leerlo.}}'}]),
   m('unir_x', consigna='La referencia dice: trazo continuo = materia, rayas = energía, puntos = información. Uní.', items=[{'pares': [['Agua que entra a una pava', 'Trazo continuo'], ['Electricidad de la pava', 'Línea de rayas'], ['Botón de encendido apretado', 'Línea de puntos']]}, {'pares': [['Maíz en una pochoclera', 'Trazo continuo'], ['Calor que calienta el maíz', 'Línea de rayas'], ['Aviso de que terminó', 'Línea de puntos']]}]),
   ('Referencia', 'La referencia es el cuadro del diagrama que explica qué significa cada tipo de flecha, para distinguir materia, energía e información al leerlo.'),
   'Los colores y trazos no tienen un significado que todos adivinen: cada diagrama debe decirlo. Si todas las flechas son iguales y no tienen nombre, quien lee puede confundir una orden con la energía.',
   ['Se elige un tipo de flecha distinto para cada flujo.', 'El mismo tipo se mantiene en todo el diagrama.', 'La referencia y los nombres evitan adivinar.']),
 T('Leer una cadena de bloques',
   m('proceso_en_cadena'), m('proceso_en_cadena_x'),
   ('Cadena de bloques de un proceso', 'En un proceso con varias transformaciones se dibuja un bloque para cada una, y lo que sale de un bloque puede ser la entrada del siguiente.'),
   'Un solo bloque resume todo el proceso; varios bloques muestran dónde entra cada cosa y qué va cambiando. Se lee siguiendo las flechas desde las primeras entradas hasta el producto final.',
   ['Buscá primero dónde empieza el recorrido.', 'En cada bloque mirá qué llega y qué se va.', 'Lo que pasa de un bloque a otro todavía no es el producto final.'])],
 'recuerda': [
  R('Bloque', 'Un bloque es la caja que nombra una transformación dentro del diagrama del proceso.', 'Un bloque que dice «moler».'),
  R('Entradas y salidas', 'Las flechas que llegan al bloque son entradas y las que salen de él son salidas.', 'Entran granos y sale café molido.'),
  R('Referencia', 'La referencia explica qué flujo representa cada tipo de flecha del diagrama.', 'Rayas para la energía.'),
  R('Varios bloques', 'Cuando hay varios bloques, la salida de uno puede ser la entrada del siguiente.', 'El barro pasa a moldear.')]}

L2['4'] = {'temas': [
 T('Descomponer en operaciones',
   m('operaciones_proceso', modo='recorrido', fijo=True), m('operaciones_proceso_x'),
   ('Analizar un proceso', 'Analizar un proceso es separarlo en pasos ordenados y estudiar qué pasa en cada uno, para entender cómo se llega al producto.'),
   'Cada paso se puede clasificar y marcar con un símbolo. Solo la operación transforma el material; los otros pasos también ocupan tiempo, lugar o personas, y por eso se anotan en el análisis.',
   ['Operación (círculo): transforma. Transporte (flecha): mueve de lugar.', 'Inspección (cuadrado): controla. Demora (forma de D): espera.', 'Almacenamiento (triángulo): guarda hasta que se necesite.']),
 T('Los flujos de cada paso',
   m('proceso_en_cadena', caso=PAPEL), m('proceso_en_cadena_x', caso=PAPEL),
   ('Análisis por flujos', 'Analizar por flujos es anotar, en cada operación del proceso, qué materia, qué energía y qué información entran y qué sale de ella.'),
   'Mirar paso por paso muestra detalles que se pierden en un solo bloque: dónde se usa más energía, dónde aparecen desechos y qué dato hace falta. El diagrama reúne todo para explicárselo a otra persona.',
   ['No alcanza con seguir la materia: revisá también energía e información.', 'Anotá los desechos en la operación donde aparecen.', 'Si no conocés un dato, averigualo: no lo inventes.']),
 T('Las personas dentro del proceso',
   m('organizacion_produccion', modo='tareas', fijo=True),
   m('unir_x', consigna='En una cooperativa de dulces, uní cada tarea con el rol.', items=[{'pares': [['Pelar a mano la fruta', 'Realiza la tarea'], ['Cargar tiempo y temperatura en la olla automática', 'Programa'], ['Revisar que los frascos cierren bien', 'Controla la calidad']]}, {'pares': [['Pegar a mano las etiquetas', 'Realiza la tarea'], ['Indicar en el tablero cuántos frascos llenar', 'Programa'], ['Mirar que la llenadora no derrame', 'Supervisa la máquina']]}]),
   ('Rol', 'Un rol es la función que cumple una persona en el proceso, como realizar una operación, preparar o programar una máquina, controlar la calidad o reparar.'),
   'Un análisis completo muestra quién interviene en cada paso y con qué medios. Así se puede revisar si las tareas están bien repartidas, si faltan herramientas y si cada puesto de trabajo es seguro.',
   ['Para cada tarea anotá quién la hace y con qué.', 'Una misma persona puede cumplir más de un rol.', 'Olvidar a las personas deja el análisis incompleto.'])],
 'recuerda': [
  R('Análisis', 'Analizar un proceso es separarlo en pasos y estudiar operaciones, flujos y personas.', 'Reciclar papel en tres pasos.'),
  R('Tipos de paso', 'Los pasos pueden ser operación, transporte, inspección, demora o almacenamiento.', 'Llevar cajas es un transporte.'),
  R('Flujos por operación', 'En cada operación se anota la materia, la energía y la información que entran y salen.', 'Al secar entra calor y sale vapor.'),
  R('Roles', 'Los roles dicen qué función cumple cada persona en las distintas partes del proceso.', 'Una persona programa la olla.')]}

A2 = {
'1': [
 CLA('[[esquema]] En una rotisería se prepara el relleno de las empanadas. ¿Qué flujo es cada entrada?', ['Materia', 'Energía', 'Información'], [('Cebolla y condimentos', 'Materia'), ('Fuego de la hornalla', 'Energía'), ('Lista con las cantidades', 'Información'), ('Aceite', 'Materia')], 'Se transforma, hace posible el cambio o indica cómo.'),
 MC('[[bloques_proceso:soplar vidrio|m:vidrio blando|e:calor|i:modelo pedido>m:florero|e:calor que se va]] En el diagrama, ¿cuál es un flujo de información que entra?', ['Modelo pedido', 'Vidrio blando', 'Calor'], 'Modelo pedido', 'El modelo indica qué hay que fabricar.'),
 LIN('[[error]] Revisá el análisis de una máquina de algodón de azúcar y tocá la línea equivocada.', ['Azúcar: materia que entra.', 'Electricidad: energía que entra.', 'Calor: información que hace funcionar la máquina.', 'Algodón de azúcar: materia que sale.'], [2], 'El calor es energía, no información.'),
 SA('Al pelar papas para un comedor, las cáscaras salen del proceso y no son el producto buscado. ¿Cómo se llama esa salida?', ['desecho', 'un desecho', 'desechos', 'residuo', 'un residuo', 'residuos'], 'Es un desecho.')],
'2': [
 ORD('[[etapas]] Una fábrica de galletitas organiza su trabajo. Ordená las operaciones desde el principio.', ['Mezclar los ingredientes de la masa', 'Cortar las formas', 'Hornear las galletitas', 'Dejarlas enfriar', 'Envasarlas'], 'Cada operación necesita lo que dejó la anterior.'),
 MC('[[gantt:cortar tela,0,3|bordar parche,0,2|coser parche,3,2]] En este diagrama de tiempo de un taller textil, ¿qué dos tareas son simultáneas?', ['Cortar tela y bordar parche', 'Bordar parche y coser parche', 'Cortar tela y coser parche'], 'Cortar tela y bordar parche', 'Sus barras ocupan los mismos minutos.', 'analizar'),
 CLA('Clasificá cada operación según la industria en la que se realiza.', ['Maderera', 'Textil', 'Alimentaria'], [('Cepillar tablas', 'Maderera'), ('Hilar algodón', 'Textil'), ('Fermentar leche', 'Alimentaria'), ('Aserrar troncos', 'Maderera')], 'Cada industria transforma otra materia prima.'),
 KW('En una fábrica de galletitas pusieron un horno automático y Bruno dice que ya no hace falta ninguna persona. Corregilo con dos tareas que sigan haciendo las personas.', 'Pensá antes, durante y después del horneado.', [['program*', 'configur*'], ['control*', 'supervis*', 'vigil*', 'revis*'], ['repar*', 'arregl*', 'manten*', 'limpi*'], ['carg*', 'prepar*']], 2, 'Las personas programan, cargan, supervisan, limpian y reparan.', 'error')],
'3': [
 MC('[[bloques_proceso:tostar maní|m:maní crudo|e:gas|i:reloj>m:maní tostado|e:calor]] ¿Qué entra como energía?', ['Gas', 'Reloj', 'Maní crudo'], 'Gas', 'El gas hace posible el tostado.'),
 CLA('[[esquema]] En el diagrama de un bloque «imprimir entradas», ¿de qué lado va cada cosa?', ['Flecha que entra', 'Flecha que sale'], [('Papel en blanco', 'Flecha que entra'), ('Archivo con el diseño', 'Flecha que entra'), ('Entradas impresas', 'Flecha que sale'), ('Calor de la impresora', 'Flecha que sale')], 'Lo que necesita entra; lo que entrega sale.'),
 FB('Un diagrama tiene tres bloques: «cosechar → lavar → envasar». El tomate limpio sale de ___ y entra en envasar.', [['lavar', 'el bloque lavar']], 'La salida de un bloque es entrada del siguiente.'),
 MC('Sol hizo un diagrama con flechas de tres trazos distintos, pero nadie sabe qué significa cada trazo. ¿Qué le tiene que agregar?', ['Una referencia que explique cada trazo', 'Más bloques sin nombre', 'Un dibujo detallado de la máquina'], 'Una referencia que explique cada trazo', 'Sin referencia hay que adivinar.', 'error')],
'4': [
 MC('[[simbolo_proceso:d]] En el análisis de una lavandería, este símbolo aparece entre el lavado y el planchado. ¿Qué indica?', ['Operación', 'Transporte', 'Inspección', 'Demora', 'Almacenamiento'], 'Demora', 'Las prendas esperan.'),
 UNI('[[causas]] En una fábrica de velas, uní cada paso con su tipo.', [('Derretir la cera', 'Operación'), ('Llevar los moldes a otra mesa', 'Transporte'), ('Revisar que la mecha quede centrada', 'Inspección'), ('Guardar las cajas en el depósito', 'Almacenamiento')], 'Solo derretir transforma.'),
 MS('Un grupo analiza cómo se hace queso. Hasta ahora solo anotó la leche y el queso. ¿Qué le falta incluir?', ['La energía que usa cada operación', 'La información, como tiempos y temperaturas', 'Las tareas de las personas', 'El color de las paredes de la fábrica', 'El nombre del dueño'], ['La energía que usa cada operación', 'La información, como tiempos y temperaturas', 'Las tareas de las personas'], 'Hacen falta operaciones, flujos y personas.'),
 KW('En una imprenta, Ana prepara la máquina y Leo mira cada tanda para separar las hojas manchadas. Explicá qué rol cumple cada uno.', 'Nombrá a los dos.', [['program*', 'prepar*', 'configur*'], ['control*', 'calidad', 'inspec*', 'supervis*', 'revis*']], 2, 'Ana prepara o programa; Leo controla la calidad.', 'analizar')],
'5': [
 MC('[[gantt:hacer relleno,0,3|estirar masa,0,2|armar tartas,3,3]] Mirá el diagrama de tiempo de una cocina. ¿Qué tarea tiene que esperar a las otras?', ['Armar tartas', 'Hacer relleno', 'Estirar masa'], 'Armar tartas', 'Empieza cuando las otras dos terminaron: está en secuencia.', 'analizar'),
 MC('[[bloques_proceso:enfriar agua|m:agua|e:electricidad|i:perilla en 3>m:agua fría|e:calor expulsado]] Si cambiás la posición de la perilla, ¿qué flujo estás cambiando al entrar?', ['Información', 'Materia', 'Energía'], 'Información', 'La perilla indica cómo operar.', 'analizar'),
 ORD('[[etapas]] Ordená este proceso de dulce de frutilla.', ['Recibir las frutillas', 'Lavarlas', 'Cocinarlas con azúcar', 'Envasar el dulce caliente', 'Guardar los frascos'], 'Cada paso necesita el anterior.'),
 CLA('En un taller de camperas, ¿qué se está anotando en cada caso?', ['Un flujo', 'Una tarea de una persona', 'Una relación de orden o de tiempo'], [('Entra tela impermeable', 'Un flujo'), ('Una operaria revisa los cierres', 'Una tarea de una persona'), ('Mientras se corta, se preparan los hilos', 'Una relación de orden o de tiempo')], 'El análisis completo reúne las tres cosas.', 'analizar')],
}
E2 = [
 [1, CLA('En una peluquería se tiñe el pelo. ¿Qué flujo es cada entrada?', ['Materia', 'Energía', 'Información'], [('Tintura', 'Materia'), ('Electricidad del secador', 'Energía'), ('Tiempo de espera que indica el envase', 'Información'), ('Agua', 'Materia')], 'Se transforma, hace posible o indica.')],
 [1, MC('En una máquina de coser a pedal no se usa electricidad. ¿Qué se puede afirmar?', ['También usa energía: la fuerza de la persona', 'No es un proceso porque no se enchufa', 'La tela reemplaza a la energía'], 'También usa energía: la fuerza de la persona', 'La energía no es solo electricidad.', 'analizar')],
 [1, SA('Un surtidor muestra en la pantalla cuántos litros entregó. Ese número, ¿es materia, energía o información?', ['información', 'informacion', 'es información', 'es informacion'], 'Es información sobre el resultado.')],
 [2, ORD('Ordená cómo se fabrican barras de cereal.', ['Tostar la avena', 'Mezclarla con miel', 'Prensar la mezcla en un molde', 'Dejarla endurecer', 'Cortar las barras y envolverlas'], 'Cada operación prepara la siguiente.')],
 [2, KW('En una florería, una persona corta los tallos mientras otra prepara los moños; después arman los ramos. Explicá qué es simultáneo y qué está en secuencia.', 'Usá las dos ideas.', [['mismo tiempo', 'simultán*', 'a la vez', 'mientras'], ['después', 'despues', 'secuencia', 'luego', 'esper*']], 2, 'Cortar y preparar son simultáneas; armar va después, en secuencia.', 'analizar')],
 [2, MC('Una sierra automática corta tablas. ¿Qué situación muestra a una persona supervisando?', ['Observa los cortes y la detiene si algo falla', 'Corta cada tabla con un serrucho de mano', 'Compra una sierra del mismo color'], 'Observa los cortes y la detiene si algo falla', 'Supervisar es vigilar y actuar ante fallas.')],
 [3, FB('En un diagrama de bloques, la flecha que sale del bloque representa una ___ del proceso.', [['salida']], 'Lo que sale es una salida.', 'recordar')],
 [3, MS('¿Qué hace que un diagrama de bloques se pueda leer bien?', ['Cada flecha tiene nombre', 'Hay una referencia de los tipos de flecha', 'La punta muestra hacia dónde va el flujo', 'Todas las flechas son iguales y sin nombre', 'La máquina está dibujada con todos sus tornillos'], ['Cada flecha tiene nombre', 'Hay una referencia de los tipos de flecha', 'La punta muestra hacia dónde va el flujo'], 'Nombre, referencia y dirección.', 'aplicar')],
 [3, MC('Un diagrama muestra «exprimir caña → hervir → enfriar». El jugo sale del primer bloque. ¿A cuál entra?', ['Hervir', 'Enfriar', 'Exprimir caña'], 'Hervir', 'Es la entrada del bloque que sigue.')],
 [4, UNI('En un vivero que prepara macetas, uní cada paso con su tipo.', [('Mezclar tierra con abono', 'Operación'), ('Llevar la carretilla al galpón', 'Transporte'), ('Revisar que ninguna maceta esté rajada', 'Inspección'), ('Esperar a que se desocupe la mesa', 'Demora')], 'Cada paso se clasifica según lo que pasa.')],
 [4, MC('Un análisis de una fábrica de jabón dice qué entra y qué sale, pero no quién hace cada paso. ¿Qué le falta?', ['Los roles de las personas', 'Un nombre más largo para la fábrica', 'Borrar los flujos de energía'], 'Los roles de las personas', 'Sin las personas, el análisis queda incompleto.', 'error')],
 [4, TF('Si en un análisis no conocés la temperatura que usa una operación, conviene inventar un valor para completar la tabla.', 'Falso', 'Se averigua o se deja indicado que falta.', 'analizar')],
 [4, SA('En una fábrica de sillas, las piezas viajan en un carro desde el corte hasta el armado. ¿Qué tipo de paso es?', ['transporte', 'un transporte', 'es un transporte', 'es transporte'], 'Mueve de un lugar a otro sin transformar.')],
]

def ajustar(L, A, E):
    def f(M):
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A
        M['examen'] = E
        for k in L: M['niveles'][k]['leccion'] = L[k]
    return f

TOD = {1: (L1, A1, E1), 2: (L2, A2, E2)}
if __name__ == '__main__':
    for n in ([int(x) for x in sys.argv[1:]] or [1, 2]):
        L, A, E = TOD[n]
        print('=== MISIÓN', n)
        guardar(os.path.join(RAIZ, f'contenido/tecnologia-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E))
