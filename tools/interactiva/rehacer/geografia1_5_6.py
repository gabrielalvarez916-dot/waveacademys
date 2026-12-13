# -*- coding: utf-8 -*-
# Geografía I (Avanzado, Año 2) · Misiones 5 y 6: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(6156)
def mez(l):
    l = list(l); o = l[:]
    for _ in range(20):
        AZ.shuffle(l)
        if l != o or len(l) < 2: break
    return l
def eleg(c, items): return m('elegir_x', consigna=c, items=[{'cons': a, 'ops': b, 'ayuda': h} for a, b, h in items])
def clas(c, cajas, items): return m('clasificar_x', consigna=c, items=[list(i) for i in items], cajas=cajas, cuantos=len(items))
def unir(c, *tandas): return m('unir_x', consigna=c, items=[{'pares': [list(p) for p in t]} for t in tandas])
def orden(c, *listas): return m('ordenar_x', consigna=c, items=[{'lista': l} for l in listas])
def reco(nombre, ficha, *est): return m('recorrido', items=[{'nombre': nombre, 'ficha': ficha, 'est': [list(e) for e in est]}])
def cuenta(*cuentas): return m('cuenta_renglones', items=[{'nombre': n, 'pasos': [{'c': c, 't': t} for c, t in p]} for n, p in cuentas])
def tabla(nombre, cols, filas, cierre): return m('esquema', items=[{'nombre': nombre, 'cols': cols, 'filas': filas, 'cierre': cierre}])

def Q(t, p, o, r, e, n='aplicar'): return {'t': t, 'p': p, 'o': o, 'r': r, 'e': e, 'n': n}
def MC(p, ops, ok, e, n='aplicar'): return Q('multiple_choice', p, mez(ops), {'correcta': ok}, e, n)
def TF(p, ok, e, n='analizar'): return Q('true_false', p, ['Verdadero', 'Falso'], {'correcta': ok}, e, n)
def NUM(p, v, e, n='aplicar'): return Q('numeric', p, {}, {'acepta': [v]}, e, n)
def SA(p, ac, e, n='aplicar'): return Q('short_answer', p, {}, {'acepta': ac}, e, n)
def FB(p, huecos, e, n='aplicar'): return Q('fill_blank', p, [], {'huecos': [h if isinstance(h, list) else [h] for h in huecos]}, e, n)
def UNI(p, pares, e, n='aplicar'): return Q('matching', p, {'izquierda': [a for a, _ in pares], 'derecha': mez([b for _, b in pares])}, {'pares': dict(pares)}, e, n)
def CLA(p, cats, items, e, n='analizar'): return Q('classify', p, {'elementos': mez([a for a, _ in items]), 'categorias': cats}, {'categorias': {a: cats[i] for a, i in items}}, e, n)
def ORD(p, lista, e, n='analizar'): return Q('ordering', p, mez(lista), {'orden': lista}, e, n)
def MS(p, ops, ok, e, n='aplicar'): return Q('multi_select', p, mez(ops), {'correctas': ok}, e, n)
def TAP(p, seg, i, e): return Q('tap_text', p, {'segmentos': seg, 'modo': 'lineas'}, {'tocar': [i]}, e, 'error')
# keywords con la clave documentada (grupos de sinónimos + mínimo), no texto suelto
def KW(p, grupos, e, minimo=2, n='analizar'): return Q('keywords', p, {'ayuda': 'Escribí una o dos frases.'}, {'grupos': grupos, 'minimo': minimo}, e, n)
# memorama: la pareja k de la izquierda es la k de la derecha (sin mezclar)
def MEM(p, pares, e, n='aplicar'): return Q('matching', '[[memorama]] ' + p, {'izquierda': [a for a, _ in pares], 'derecha': [b for _, b in pares]}, {'pares': dict(pares)}, e, n)
sys.path.insert(0, 'tools'); from juegos_actividad import crucigrama, sopa, escape
def CARPETA(cons, niv, sol, tipo):
    def f(N):
        N['carpeta'] = cons; N['carpeta_nivel'] = niv; N['carpeta_tipo'] = tipo; N.pop('respuestas_carpeta', None)
        N.setdefault('soluciones', {})['carpeta'] = sol
    return f

def ora(*items): return m('oracion', items=[{'partes': [list(x) for x in pt], 'cierre': c} for pt, c in items])
def anal(c, *items): return m('analizar_x', consigna=c, items=[dict(bloques=[list(b) for b in bl], **({'extra': ex} if ex else {})) for bl, ex in items])
def etiq(c, *textos): return m('etiquetar_x', consigna=c, items=[{'texto': t} for t in textos])
def compl(c, *textos): return m('completar_x', consigna=c, items=[{'texto': t} for t in textos])
def mx(c, *textos): return m('marcar_x', consigna=c, items=[{'texto': t} for t in textos])
def colores(*items): return m('clases', items=[{'nombre': n, 'texto': t} for n, t in items])
def marcar(rot, *items): return m('marcar', rotulo=rot, items=[{'nombre': n, 'texto': t, 'cierre': c} for n, t, c in items])
def revis(*items): return m('revision', items=[{'nombre': n, 'borrador': b, 'criterios': [list(x) for x in cr], 'final': f} for n, b, cr, f in items])
def transf(rot, *items): return m('transformar', rotulo=rot, items=[{'nombre': n, 'antes': a, 'inicio': i, 'pasos': [{'v': v, 'txt': t} for v, t in ps], 'cierre': c} for n, a, i, ps, c in items])

def TOK(p, fichas, sol, e, n='aplicar'): return Q('tokens', p, {'fichas': mez(fichas)}, {'soluciones': [sol]}, e, n)
def KWIA(p, ref, e, n='analizar', ayuda='Escribí dos o tres oraciones.'): return Q('keywords', p, {'ayuda': ayuda}, ref, e, n)  # escritura en actividades: la corrige la IA


def pun(c, signos, *it): return m('puntuar_x', consigna=c, signos=signos, items=[{'texto': t, 'ayuda': a} for t, a in it])
def armar_(c, *it): return m('armar_x', consigna=c, items=[{'cons': a, 'piezas': p} for a, p in it])
def bcomp(c, *t): return m('completar_banco_x', consigna=c, items=[{'texto': x} for x in t])
def forma(tipo, partes): return m('formato', items=[{'tipo': tipo, 'partes': [[a, b, '', c] for a, b, c in partes]}])
def refor(c, *it): return m('transformar_x', consigna=c, items=[{'cons': a, 'texto': t, 'pide': p, 'modelo': mo, 'ayuda': h} for a, t, p, mo, h in it])
def escr(c, *it): return m('escribir_x', consigna=c, items=[{'cons': a, 'criterios': cr, 'modelo': mo} for a, cr, mo in it])

def ajustes(act, ex, car, tit):
    def f(M):
        M['act'] = act; M['examen'] = ex; M['practica'] = 'Actividades generales'; M['examen_titulo'] = tit
        for n, fn in car.items(): fn(M['niveles'].setdefault(n, {}))
    return f
def ex_(nombre, hip, ind, dep, ctl, a, b, u, conc): return {'nombre': nombre, 'hip': hip, 'ind': ind, 'dep': dep, 'ctl': ctl, 'a': a, 'b': b, 'u': u, 'conc': conc}
def gr(nombre, x, y, series, marcas, cierre): return {'nombre': nombre, 'x': x, 'y': y, 'series': series, 'marcas': marcas, 'cierre': cierre}
def cic(nombre, *et): return {'nombre': nombre, 'et': [list(e) for e in et]}
def car(cons, sols): return CARPETA(cons, ['recordar', 'aplicar', 'analizar', 'analizar'], sols, ['pregunta', 'pregunta', 'caso', 'caso'])

def causas(titulo, cs, cons): return m('causas', items=[[titulo, [list(c) for c in cs], cons]])
def periodos(a, b, filas): return m('periodos', items=[[a, b, [list(f) for f in filas]]])
def periodos_x(a, b, filas): return m('periodos_x', items=[[a, b, [list(f) for f in filas]]])
def linea(*hitos): return m('linea_historica', items=[{'t': t, 'a': a, 'e': e} for t, a, e in hitos])
def balanza(preg, args): return m('balanza_argumentos', items=[[preg, [list(a) for a in args]]])
def balanza_x(preg, args): return m('balanza_argumentos_x', items=[[preg, [list(a) for a in args]]])
# ===== MISIÓN 5 · POBLACIÓN: DISTRIBUCIÓN Y ESTRUCTURA
L1 = {}
L1['1'] = {'temas': [
 T('Leer la densidad en un mapa',
   m('tematico'),
   m('tematico_x'),
   ('Mapa temático', 'Mapa que representa la distribución de un solo tema sobre un territorio usando colores, tramas o símbolos.'),
   'Una tabla llena de números cuesta comparar, pero un mapa temático permite ver de un vistazo dónde se concentra la gente. Cada color representa un rango de valores. Antes de sacar conclusiones conviene leer la leyenda, porque el mismo país puede parecer muy distinto según cómo se hayan elegido los cortes entre un color y otro.',
   ['El mapa muestra un solo tema.', 'La leyenda explica los colores.', 'Los cortes cambian la imagen.']),
 T('El poblamiento de los continentes',
   m('poblamiento'),
   m('poblamiento_x'),
   ('Poblamiento', 'Proceso por el cual los grupos humanos se fueron asentando en un territorio a lo largo del tiempo.'),
   'La distribución actual tiene una historia muy larga. Los primeros grupos humanos salieron de África y, durante decenas de miles de años, llegaron a los demás continentes. Mucho después, la agricultura permitió que las personas se quedaran en un mismo sitio, y más tarde las ciudades y la industria reunieron a multitudes en lugares concretos.',
   ['El origen está en África.', 'La agricultura favoreció el sedentarismo.', 'Las ciudades concentran gente.']),
 T('Por qué no nos repartimos parejo',
   causas('Población desigual', [('El relieve y el clima facilitan o dificultan la vida', 'natural'), ('Los puertos y las rutas atraen comercio', 'económica'), ('Las capitales concentran oficinas y servicios', 'política'), ('Las familias se instalan cerca de parientes', 'social')], ['Zonas muy pobladas', 'Grandes vacíos', 'Servicios desiguales']),
   clas('Ubicá cada factor según su tipo.', ['Natural', 'Humano'], [['Una llanura con suelos fértiles', 0], ['La construcción de un ferrocarril', 1], ['Un desierto con muy poca lluvia', 0], ['La apertura de un parque industrial', 1]]),
   ('Distribución de la población', 'Manera en que los habitantes de un territorio se reparten en él, con zonas llenas y zonas casi vacías.'),
   'Ningún factor actúa solo ni explica todo por su cuenta. Hay ciudades enormes en lugares calurosos o fríos porque el comercio, la historia o la política pesaron más que las dificultades. En Argentina, por ejemplo, una parte muy grande de los habitantes vive en el área metropolitana de Buenos Aires, mientras amplias zonas de la Patagonia tienen muy poca población.',
   ['Influyen factores naturales y humanos.', 'La historia también pesa.', 'El reparto trae desafíos.'])],
 'recuerda': [
  R('Densidad de población', 'Cantidad promedio de habitantes por cada kilómetro cuadrado de un territorio.', 'Habitantes dividido superficie.'),
  R('Mapa temático', 'Mapa que muestra la distribución de un solo tema sobre un territorio.', 'Un mapa de densidad.'),
  R('Poblamiento', 'Proceso por el cual los grupos humanos se fueron asentando en un territorio.', 'La llegada a América.'),
  R('Área metropolitana', 'Conjunto formado por una gran ciudad y las localidades unidas a su alrededor.', 'El Gran Buenos Aires.')]}
L1['2'] = {'temas': [
 T('Calcular con datos de población',
   m('indicadores'),
   m('indicadores_x'),
   ('Tasa de natalidad', 'Cantidad de nacimientos que ocurren en un año por cada mil habitantes de un lugar.'),
   'Decir que en un país nacieron cien mil bebés no alcanza para compararlo con otro, porque pueden tener tamaños muy diferentes. Por eso se usan tasas, que relacionan la cantidad de hechos con la cantidad de habitantes. Con la natalidad y la mortalidad se obtiene el crecimiento natural, que todavía no incluye a quienes llegan o se van.',
   ['Las tasas permiten comparar.', 'Se calculan cada mil habitantes.', 'El crecimiento natural no cuenta migraciones.']),
 T('Indicadores que hablan de salud',
   tabla('Cuatro indicadores', ['Indicador', 'Mide', 'Unidad'], [['Esperanza de vida', 'años que se espera vivir', 'años'], ['Mortalidad infantil', 'muertes antes del año', 'por mil'], ['Fecundidad', 'hijos por mujer', 'hijos'], ['Saldo migratorio', 'llegadas menos salidas', 'personas']], 'Cada número responde una pregunta distinta sobre la población.'),
   unir('Uní cada situación con el indicador que la describe.', [('Mueren menos bebés gracias a las vacunas', 'mortalidad infantil'), ('Las personas llegan a edades más altas', 'esperanza de vida'), ('Cada mujer tiene en promedio menos hijos', 'fecundidad')]),
   ('Esperanza de vida', 'Cantidad promedio de años que se espera que viva una persona nacida en un lugar y un momento.'),
   'Varios indicadores funcionan como señales de las condiciones de vida. Cuando hay agua potable, controles del embarazo y vacunas, suele bajar la mortalidad infantil y subir la esperanza de vida. Para mantener el tamaño de una población sin migraciones se necesitan alrededor de dos hijos por mujer, y muchos países ya están por debajo de ese valor.',
   ['Los números reflejan la salud.', 'Cerca de dos hijos reponen la población.', 'Conviene mirar varios juntos.']),
 T('Comparar dos países inventados',
   periodos('País Valmar', 'País Sierra Clara', [('👶', 'Natalidad', 'alta', 'baja', 'c'), ('🧓', 'Personas mayores', 'pocas', 'muchas', 'c'), ('📝', 'Cómo se obtienen los datos', 'censos y registros', 'censos y registros', 'p'), ('🔢', 'Unidad de la tasa', 'por mil habitantes', 'por mil habitantes', 'p')]),
   eleg('Elegí la respuesta correcta.', [('Valmar tiene natalidad alta. ¿Qué va a necesitar pronto?', ['Más escuelas', 'Menos maestros', 'Cerrar jardines'], 'Habrá muchos niños.'), ('Sierra Clara tiene muchas personas mayores. ¿Qué conviene reforzar?', ['Los cuidados de salud', 'Solo las canchas infantiles', 'Nada en especial'], 'La edad cambia las necesidades.'), ('¿Para qué sirve usar la misma unidad en los dos países?', ['Para poder compararlos', 'Para que sean iguales', 'Para ocultar datos'], 'Las tasas igualan el tamaño.')]),
   ('Censo', 'Conteo oficial de todos los habitantes de un país, en el que también se recogen datos sobre sus viviendas.'),
   'Los indicadores no son un fin en sí mismos, sino una herramienta para decidir. Un municipio con muchos chicos pequeños tiene que pensar en jardines, mientras otro con muchos mayores necesitará centros de salud accesibles. Como la población cambia, hay que actualizar los datos con censos y registros, y no planificar el futuro con cifras muy viejas.',
   ['Sirven para planificar.', 'Cada población tiene necesidades.', 'Los datos deben ser recientes.'])],
 'recuerda': [
  R('Tasa de mortalidad', 'Cantidad de muertes que ocurren en un año por cada mil habitantes.', 'Ocho por mil.'),
  R('Crecimiento natural', 'Diferencia entre los nacimientos y las muertes de una población en un período.', 'Nacen más que mueren.'),
  R('Fecundidad', 'Promedio de hijos que tiene cada mujer a lo largo de su vida fértil.', 'Dos hijos por mujer.'),
  R('Censo', 'Conteo oficial de todos los habitantes de un país y de sus viviendas.', 'El censo nacional.')]}
L1['3'] = {'temas': [
 T('Hitos que alargaron la vida',
   linea(('Se prueba la primera vacuna contra la viruela', 1796, '💉'), ('Se descubre la penicilina', 1928, '🧫'), ('Se crea la Organización Mundial de la Salud', 1948, '🏥'), ('Se declara eliminada la viruela', 1980, '🏆')),
   eleg('Elegí la respuesta que corresponde.', [('¿Qué efecto tuvieron las vacunas en la población?', ['Bajó la mortalidad', 'Subió la mortalidad', 'No cambió nada'], 'Evitan muchas muertes.'), ('La penicilina se descubrió en 1928. ¿Qué permitió tratar?', ['Infecciones por bacterias', 'La falta de escuelas', 'El precio del pan'], 'Es un antibiótico.'), ('La viruela se declaró eliminada en 1980. ¿Qué muestra eso?', ['Que la salud pública puede salvar vidas', 'Que ya nadie se enferma', 'Que las vacunas sobran'], 'Fue un esfuerzo mundial.')]),
   ('Salud pública', 'Conjunto de acciones organizadas para prevenir enfermedades y cuidar la salud de toda una comunidad.'),
   'La primera gran caída de las muertes no se explica solo por los médicos. También ayudaron el agua segura, las cloacas, una mejor alimentación y el lavado de manos. Cuando esos avances se extendieron, muchos más niños llegaron a adultos, y la población empezó a crecer con rapidez antes de que las familias cambiaran cuántos hijos querían tener.',
   ['La higiene salvó muchas vidas.', 'Las vacunas previenen enfermedades.', 'Primero cayeron las muertes.']),
 T('Una familia en dos momentos',
   periodos('Una familia rural hacia 1900', 'Una familia urbana hoy', [('👨‍👩‍👧‍👦', 'Cantidad de hijos', 'muchos', 'pocos', 'c'), ('🏫', 'Años de escuela', 'pocos', 'muchos más', 'c'), ('❤️', 'Cuidado de los hijos', 'una tarea central', 'una tarea central', 'p'), ('🍲', 'Necesidad de alimentarse', 'sigue igual', 'sigue igual', 'p')]),
   periodos_x('La salud antes de las vacunas', 'La salud con vacunas', [('🤒', 'Muertes infantiles', 'muy frecuentes', 'mucho menos frecuentes', 'c'), ('📅', 'Vida promedio', 'corta', 'más larga', 'c'), ('🩺', 'Necesidad de cuidados', 'existe', 'existe', 'p'), ('👪', 'Deseo de proteger a los hijos', 'el mismo', 'el mismo', 'p')]),
   ('Natalidad', 'Fenómeno de los nacimientos dentro de una población, que puede medirse para compararlo en distintos momentos.'),
   'Tener muchos hijos tenía sentido cuando ayudaban en el campo y varios no sobrevivían. Al mudarse a las ciudades, criarlos pasó a costar más y los chicos empezaron a estudiar más tiempo. Las mujeres accedieron cada vez más a la educación y al trabajo, y los métodos anticonceptivos permitieron decidir mejor cuándo tener hijos.',
   ['La vida urbana cambió las decisiones.', 'La educación influye mucho.', 'Hay más posibilidad de elegir.']),
 T('Reconocer la etapa',
   reco('Un país recorre las etapas', 'El país', ('Primera', '1️⃣', 'nacen muchos y mueren muchos', 'estable'), ('Segunda', '2️⃣', 'las muertes caen y los nacimientos siguen altos', 'en explosión'), ('Tercera', '3️⃣', 'los nacimientos empiezan a bajar', 'más lento'), ('Cuarta', '4️⃣', 'nacen y mueren pocos', 'estable')),
   clas('Ubicá cada descripción en la etapa correspondiente.', ['Crecimiento rápido', 'Crecimiento casi nulo'], [['Muchos nacimientos y pocas muertes', 0], ['Pocos nacimientos y pocas muertes', 1], ['Las vacunas llegan y las familias siguen siendo grandes', 0], ['Muchos nacimientos y muchas muertes', 1]]),
   ('Modelo', 'Representación simplificada de la realidad que ayuda a comprender un proceso, aunque no describa todos los casos.'),
   'El modelo de la transición sirve para ordenar lo que se observa, pero cada país siguió su propio ritmo. En buena parte de Europa el cambio llevó más de un siglo, y en otros lugares fue mucho más veloz. Algunos autores agregan una quinta etapa, en la que los nacimientos quedan por debajo de las muertes y la población empieza a reducirse.',
   ['Es una herramienta para analizar.', 'Los ritmos son distintos.', 'Algunas poblaciones decrecen.'])],
 'recuerda': [
  R('Transición demográfica', 'Paso de muchos nacimientos y muertes a pocos nacimientos y pocas muertes.', 'El caso europeo.'),
  R('Salud pública', 'Acciones organizadas para prevenir enfermedades y cuidar a toda una comunidad.', 'Campañas de vacunación.'),
  R('Antibiótico', 'Medicamento que combate las infecciones causadas por bacterias, como la penicilina.', 'La penicilina.'),
  R('Modelo', 'Representación simplificada que ayuda a entender un proceso real más complejo.', 'Las cuatro etapas.')]}
L1['4'] = {'temas': [
 T('La forma de una población',
   m('piramide_poblacion'),
   m('piramide_poblacion_x'),
   ('Pirámide de población', 'Gráfico de barras que muestra cuántas personas hay de cada edad y sexo en una población.'),
   'La pirámide permite ver de un golpe si una población es joven o envejecida. Una base ancha indica muchos chicos, y una parte superior angosta señala que pocas personas llegan a edades altas. Cuando la base se achica y los escalones de arriba crecen, la población envejece. Las guerras o las migraciones pueden dejar huecos en algunas edades.',
   ['La base muestra a los jóvenes.', 'La cima muestra a los mayores.', 'La forma cuenta una historia.']),
 T('La ventana de oportunidad',
   balanza('¿Alcanza el bono demográfico para que un país mejore?', [('Hay muchas personas en edad de trabajar', 'favor', 2), ('Se puede ahorrar e invertir más', 'favor', 1), ('Sin empleo los jóvenes no aportan', 'contra', 2), ('Sin buena educación cuesta aprovecharlo', 'contra', 2)]),
   balanza_x('¿Es el envejecimiento solamente un problema?', [('Las personas viven más años', 'favor', 2), ('Los mayores aportan experiencia y cuidados', 'favor', 1), ('Aumenta el gasto en jubilaciones', 'contra', 2), ('Hacen falta más personas para cuidar', 'contra', 2)]),
   ('Bono demográfico', 'Etapa en la que la proporción de personas en edad de trabajar es alta respecto de las que dependen de ellas.'),
   'El bono dura unas décadas y después se cierra, porque esa generación numerosa también envejece. Para aprovecharlo hacen falta escuelas de calidad, puestos de trabajo y sistemas de salud. Si no se preparan, la etapa puede pasar sin dejar mejoras y el país llegará a tener muchos mayores sin haber ahorrado ni fortalecido sus servicios.',
   ['Es una etapa que termina.', 'Requiere empleo y educación.', 'Conviene planificar la vejez.']),
 T('Voces de distintas edades',
   marcar('Qué pide cada generación', ('Habla una jubilada', '{{Necesito veredas parejas|cuidado}} y {{quiero seguir enseñando a tejer|aporte}}.', 'Las personas mayores necesitan cosas y también aportan.'), ('Habla un joven', '{{Busco mi primer trabajo|oportunidad}}, y {{cuido a mi abuelo los fines de semana|cuidado familiar}}.', 'El cuidado une a las generaciones.')),
   mx('Tocá las frases que muestran un aporte de las personas mayores.', '[[Cuida a sus nietos mientras los padres trabajan|1]] [[Usa anteojos para leer|0]] [[Enseña un oficio en el club del barrio|1]] [[Vive en una casa de dos pisos|0]] [[Colabora como voluntaria en una biblioteca|1]]'),
   ('Dependencia', 'Relación entre las personas que por su edad no suelen trabajar y las que están en edad de hacerlo.'),
   'Los indicadores de dependencia ayudan a planificar, pero no describen a cada persona. Muchos mayores trabajan, cuidan a otros o participan en su comunidad, y muchos jóvenes todavía estudian. Pensar la ciudad para todas las edades, con transporte accesible, plazas seguras y espacios de encuentro, beneficia tanto a un abuelo como a quien pasea un cochecito.',
   ['La edad no define todo.', 'Los mayores también aportan.', 'La accesibilidad sirve a todos.'])],
 'recuerda': [
  R('Envejecimiento', 'Aumento de la proporción de personas mayores dentro del total de una población.', 'Japón hoy.'),
  R('Bono demográfico', 'Etapa con muchas personas en edad de trabajar respecto de las dependientes.', 'Una ventana de décadas.'),
  R('Pirámide de población', 'Gráfico que muestra cuántas personas hay de cada edad y sexo.', 'Base ancha o angosta.'),
  R('Accesibilidad', 'Condición que permite que todas las personas usen un espacio o servicio.', 'Rampas y veredas parejas.')]}

ACT1 = {
'1': [
 CLA('[[esquema]] Clasificá cada lugar según su densidad probable.', ['Densidad alta', 'Densidad baja'], [('el centro de una gran ciudad', 0), ('un desierto', 1), ('un delta con cultivos intensivos', 0), ('una meseta fría y seca', 1)], 'El ambiente y la historia influyen.'),
 MC('[[comparar]] ¿Qué frase explica mejor la densidad?', ['A: | «Total de gente | de un país.»', 'B: | «Promedio de gente | por cada km².»', 'C: | «Lugar exacto de | cada habitante.»'], 'B: | «Promedio de gente | por cada km².»', 'Relaciona habitantes y superficie.', 'analizar'),
 FB('Un mapa que muestra la distribución de un solo tema se llama mapa ___.', ['temático', 'tematico'], 'La densidad es un ejemplo.'),
 KWIA('Alguien dice que un país con muchos habitantes siempre tiene alta densidad. Respondele.', 'Depende también del tamaño: un país enorme puede tener muchos habitantes y pocos por kilómetro cuadrado.', 'Se valora que relacione la cantidad de gente con la superficie.')],
'2': [
 ORD('[[etapas]] Ordená los pasos para calcular la tasa de natalidad.', ['Contar los nacimientos del año', 'Averiguar la cantidad de habitantes', 'Dividir nacimientos por habitantes', 'Multiplicar el resultado por mil'], 'Así se puede comparar.'),
 UNI('[[causas]] Uní cada mejora con el indicador que más cambia.', [('Vacunas para bebés', 'Baja la mortalidad infantil'), ('Más años de vida saludable', 'Sube la esperanza de vida'), ('Familias con menos hijos', 'Baja la fecundidad')], 'Cada indicador mira algo distinto.'),
 MC('En un pueblo hubo 200 nacimientos y 120 muertes en un año. ¿Cuál es el crecimiento natural?', ['80 personas', '320 personas', '120 personas'], '80 personas', 'Se restan las muertes a los nacimientos.'),
 TF('El crecimiento natural incluye a las personas que llegan desde otros países.', 'Falso', 'Eso se mide con el saldo migratorio.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre la transición.', ['Primero suelen caer las muertes.', 'Todos los países la recorren al mismo tiempo.', 'Luego bajan los nacimientos.'], 1, 'Cada país tuvo su ritmo.'),
 CLA('[[esquema]] Ubicá cada cambio.', ['Baja la mortalidad', 'Baja la natalidad'], [('se extienden las vacunas', 0), ('las mujeres estudian más años', 1), ('llega el agua potable', 0), ('criar hijos en la ciudad cuesta más', 1)], 'Son causas diferentes.'),
 MC('Una población tiene muchos nacimientos y ya pocas muertes. ¿Qué pasa con ella?', ['Crece muy rápido', 'Se reduce enseguida', 'No cambia de tamaño'], 'Crece muy rápido', 'Nacen muchos más de los que mueren.'),
 FB('El paso de muchos nacimientos y muertes a pocos se llama transición ___.', ['demográfica', 'demografica'], 'Tiene varias etapas.')],
'4': [
 MC('[[comparar]] ¿Qué afirmación sobre el envejecimiento es más precisa?', ['A: | «Es solo una | carga para todos.»', 'B: | «Trae retos y | también aportes.»', 'C: | «Significa que | no nace nadie.»'], 'B: | «Trae retos y | también aportes.»', 'Hay que mirar ambos lados.', 'analizar'),
 UNI('[[causas]] Uní cada situación con su consecuencia.', [('Muchos en edad de trabajar y empleo', 'Se puede ahorrar e invertir'), ('Aumentan las personas mayores', 'Crece la demanda de cuidados'), ('Se achica la base de la pirámide', 'Habrá menos chicos en las escuelas')], 'La estructura cambia las necesidades.'),
 ORD('[[etapas]] Ordená cómo se forma y se cierra un bono demográfico.', ['Bajan los nacimientos', 'Los hijos numerosos llegan a adultos', 'Hay muchos en edad de trabajar', 'Esa generación envejece'], 'La ventana no es para siempre.'),
 KWIA('Proponé dos cambios para que tu barrio sea más cómodo para las personas mayores.', 'Se podrían arreglar las veredas, poner bancos en las plazas, sumar rampas o mejorar el transporte para que sea accesible.', 'Se valora que proponga acciones concretas de accesibilidad o cuidado.')],
'5': [
 escape(MC('Relámpago. ¿Qué gráfico muestra edades y sexo de una población?', ['La pirámide de población', 'El climograma', 'El organigrama'], 'La pirámide de población', 'Tiene barras a dos lados.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Natalidad', 'nacer'), ('Mortalidad', 'morir'), ('Censo', 'contar'), ('Densidad', 'por km²')], 'Vocabulario de población.'),
 sopa(['CENSO', 'TASA', 'EDAD', 'VIDA', 'CIUDAD', 'BONO'], 'Encontrá seis palabras de la misión.', 'Población.'),
 TF('Relámpago. La densidad indica el lugar exacto donde vive cada persona.', 'Falso', 'Es un promedio.', 'error')]}

EX1 = [
 [1, MC('Un país tiene 40 millones de habitantes y 2 millones de km². ¿Cuál es su densidad?', ['20 hab/km²', '80 hab/km²', '42 hab/km²'], '20 hab/km²', 'Se divide 40 por 2.')],
 [1, CLA('Separá los factores.', ['Naturales', 'Humanos'], [('relieve', 0), ('rutas comerciales', 1), ('clima', 0), ('una capital política', 1)], 'Ambos influyen.')],
 [1, FB('El proceso por el cual los grupos humanos se asientan en un territorio es el ___.', ['poblamiento', 'el poblamiento'], 'Empezó en África.')],
 [2, ORD('Ordená de menor a mayor densidad estos ejemplos.', ['Mongolia', 'Argentina', 'Bangladesh'], 'Las diferencias son enormes.')],
 [2, SA('Hay que saber cuántas personas viven en un país y cómo son sus viviendas. ¿Qué conteo oficial se hace?', ['censo', 'el censo', 'un censo'], 'Recoge datos de toda la población.')],
 [2, TF('Las tasas permiten comparar poblaciones de distinto tamaño.', 'Verdadero', 'Relacionan hechos con habitantes.')],
 [3, ORD('Ordená las etapas de la transición demográfica.', ['Altas natalidad y mortalidad', 'Cae la mortalidad', 'Cae la natalidad', 'Ambas quedan bajas'], 'Es el modelo clásico.')],
 [3, MC('¿Qué ayudó a que bajaran las muertes infantiles?', ['Agua segura y vacunas', 'Más guerras', 'Menos escuelas'], 'Agua segura y vacunas', 'La salud pública salva vidas.')],
 [3, UNI('Uní cada etapa con su rasgo.', [('primera', 'mueren muchos'), ('segunda', 'crece muy rápido'), ('cuarta', 'nacen pocos')], 'El ritmo cambia en cada una.')],
 [4, MC('Una pirámide con base angosta y cima ancha indica que la población está...', ['envejecida', 'muy joven', 'sin mayores'], 'envejecida', 'Hay pocos chicos y muchos mayores.')],
 [4, FB('La etapa con muchas personas en edad de trabajar se llama bono ___.', ['demográfico', 'demografico'], 'Dura unas décadas.')],
 [4, CLA('Ubicá cada afirmación sobre el envejecimiento.', ['Desafío', 'Aporte'], [('más gasto en cuidados', 0), ('experiencia para enseñar', 1), ('presión sobre las jubilaciones', 0), ('ayuda para cuidar nietos', 1)], 'Conviene ver ambos.')]]

CAR1 = {
'1': car(['Un país muy extenso tiene millones de habitantes pero enormes zonas vacías. Explicá por qué su densidad puede ser baja.', 'Dibujá un croquis de tu provincia y marcá dónde creés que vive más gente y por qué.', 'Compará una llanura fértil con un desierto como lugares para instalarse: anotá una diferencia.', 'Una ciudad creció junto a un puerto aunque el clima es duro. Explicá qué factores pudieron pesar más que el ambiente.'],
   ['La densidad divide habitantes por superficie: si el territorio es enorme, el promedio queda bajo.', 'El croquis debe marcar una zona poblada y dar una razón como agua, trabajo o rutas.', 'La llanura permite cultivar y vivir con agua; el desierto dificulta ambas cosas y suele estar despoblado.', 'El comercio, el trabajo y la historia pueden atraer población aunque el clima sea difícil.']),
'2': car(['Un municipio tuvo 500 nacimientos y 300 muertes en un año. Calculá el crecimiento natural y explicá qué indica.', 'Una abuela tenía seis hermanos y su nieta tiene uno solo. Explicá qué cambió en las familias y qué indicador lo mide.', 'Compará natalidad y esperanza de vida: explicá qué mide cada una.', 'Dos pueblos tienen 100 muertes por año, pero uno tiene 5000 habitantes y el otro 50000. Explicá cuál tiene mayor tasa de mortalidad.'],
   ['500 menos 300 son 200: la población crece en forma natural, sin contar migraciones.', 'Hay menos hijos por familia: bajó la fecundidad, que mide el promedio de hijos por mujer.', 'La natalidad mide nacimientos por mil habitantes; la esperanza de vida, años que se espera vivir.', 'El de 5000: tiene 20 por mil, mientras el de 50000 tiene 2 por mil.']),
'3': car(['En un país llegan las vacunas y el agua potable, pero las familias siguen teniendo muchos hijos. Explicá qué pasará con la población.', 'Dibujá las cuatro etapas de la transición con flechas y anotá un rasgo en cada una.', 'Compará los motivos para tener hijos en el campo de antes y en la ciudad de hoy.', 'En un país hay menos nacimientos que muertes y poca inmigración. Explicá qué ocurrirá con su población y qué problema puede traer.'],
   ['Mueren menos personas y siguen naciendo muchas, así que la población crece rápido.', 'El esquema debe mostrar alta y alta, caída de muertes, caída de nacimientos y ambas bajas.', 'Antes los hijos ayudaban y muchos morían; hoy criarlos cuesta más y estudian más tiempo.', 'La población disminuirá y envejecerá; faltarán personas para trabajar y para cuidar a los mayores.']),
'4': car(['Un país tiene muchos jóvenes que terminan la escuela y pocos empleos. Explicá si está aprovechando el bono demográfico.', 'Entrevistá a una persona mayor y anotá algo que aporta y algo que necesita.', 'Compará una pirámide de base ancha con una de base angosta.', 'En una ciudad crece mucho la cantidad de mayores de 65 años y las veredas están rotas. Proponé dos medidas y explicá por qué ayudan.'],
   ['No lo aprovecha: hay gente para trabajar pero sin empleo no produce ni ahorra.', 'La respuesta debe separar un aporte concreto y una necesidad concreta de esa persona.', 'La base ancha indica muchos niños; la angosta, pocos nacimientos y una población que envejece.', 'Arreglar veredas evita caídas y sumar centros de salud o transporte accesible facilita la vida diaria.'])}

# ===== MISIÓN 6 · MIGRACIONES Y POLÍTICAS MIGRATORIAS
L2 = {}
L2['1'] = {'temas': [
 T('Qué empuja y qué atrae',
   m('migraciones'),
   m('migraciones_x'),
   ('Factor de expulsión', 'Situación del lugar de origen que empuja a las personas a marcharse, como la falta de trabajo.'),
   'Casi nunca hay una única razón para irse. Suelen combinarse problemas en el lugar de origen con oportunidades que se imaginan en el destino. También pesan las distancias, el dinero necesario para viajar, el idioma y los conocidos que ya viven allí. Por eso dos personas que enfrentan la misma crisis pueden tomar decisiones completamente diferentes.',
   ['Hay motivos para salir.', 'Hay motivos para elegir destino.', 'Las redes influyen mucho.']),
 T('Nombrar cada movimiento',
   m('tipos_migracion'),
   m('tipos_migracion_x'),
   ('Emigración', 'Salida de personas desde su país o región de origen para establecer su residencia en otro lugar.'),
   'Las palabras cambian según desde dónde se mire el mismo viaje. Para el país que alguien deja, esa persona es emigrante; para el país que la recibe, es inmigrante. Además, muchas mudanzas ocurren sin cruzar ninguna frontera, del campo a la ciudad o de una provincia a otra, y son tan importantes como las internacionales para entender el territorio.',
   ['Emigrar es salir.', 'Inmigrar es llegar.', 'Existen migraciones internas.']),
 T('Cambios que deja la mudanza',
   causas('Éxodo rural', [('Las máquinas reemplazan tareas del campo', 'tecnológica'), ('Las fábricas y servicios ofrecen empleo', 'económica'), ('Faltan escuelas y hospitales en pueblos chicos', 'social'), ('Las obras públicas se concentran en ciudades', 'política')], ['Pueblos que se achican', 'Ciudades que crecen', 'Barrios sin servicios']),
   clas('Ubicá cada efecto según dónde se siente más.', ['Lugar de origen', 'Lugar de destino'], [['Cierran escuelas por falta de alumnos', 0], ['Aumenta la demanda de viviendas', 1], ['Quedan sobre todo personas mayores', 0], ['Hace falta ampliar el transporte público', 1]]),
   ('Éxodo rural', 'Traslado numeroso de habitantes del campo hacia las ciudades a lo largo de un período.'),
   'Las migraciones internas modificaron muchos países. En Argentina, desde la década de 1930, miles de personas llegaron a Buenos Aires desde el interior atraídas por el trabajo industrial. El origen perdió habitantes en edad de trabajar y el destino tuvo que sumar viviendas y servicios, muchas veces con más lentitud que la llegada de la gente.',
   ['Se vacían algunos pueblos.', 'Las ciudades reciben más gente.', 'Los servicios deben adaptarse.'])],
 'recuerda': [
  R('Migración', 'Cambio del lugar de residencia por un tiempo largo o para siempre.', 'Mudarse a otra provincia.'),
  R('Factor de atracción', 'Situación del lugar de destino que invita a instalarse allí, como el empleo.', 'Una universidad cercana.'),
  R('Emigración', 'Salida de personas de su lugar de origen para vivir en otro.', 'Quien deja su país.'),
  R('Éxodo rural', 'Traslado numeroso de habitantes del campo hacia las ciudades en un período.', 'Los años treinta argentinos.')]}
L2['2'] = {'temas': [
 T('Distintas situaciones, distintos nombres',
   tabla('No es lo mismo', ['Persona', 'Cruza frontera', 'Motivo'], [['Refugiada', 'sí', 'persecución o violencia'], ['Desplazada', 'no', 'violencia o desastres'], ['Migrante', 'sí o no', 'muy variados']], 'El nombre importa porque de él dependen derechos y ayudas diferentes.'),
   clas('Ubicá cada caso en la categoría más adecuada.', ['Desplazado interno', 'Refugiado'], [['Una familia huye de combates a otra provincia', 0], ['Un periodista perseguido escapa a otro país', 1], ['Vecinos evacuados por inundaciones que siguen en su país', 0], ['Una joven cruza la frontera huyendo de una guerra', 1]]),
   ('Desplazado interno', 'Persona obligada a abandonar su hogar que no cruzó ninguna frontera y sigue dentro de su país.'),
   'En el mundo hay más personas desplazadas dentro de sus propios países que refugiadas. Como no salieron, siguen bajo la responsabilidad de su gobierno, que a veces no puede o no quiere protegerlas. Además, los desastres naturales y los cambios del clima obligan cada año a muchas familias a dejar sus casas, aunque el derecho todavía discute cómo nombrarlas.',
   ['Los desplazados no cruzan fronteras.', 'Los refugiados sí las cruzan.', 'Los desastres también desplazan.']),
 T('El camino del asilo',
   reco('Pedir protección en otro país', 'La persona', ('Huida', '🏃', 'deja su país porque corre peligro', 'en riesgo'), ('Llegada', '🛂', 'cruza la frontera y pide asilo', 'solicitante'), ('Estudio', '📋', 'las autoridades analizan su caso', 'en espera'), ('Respuesta', '🛟', 'si se acepta, recibe protección legal', 'refugiada')),
   orden('Ordená los momentos de un pedido de refugio.', ['Huir del peligro', 'Pedir asilo al llegar', 'Esperar que estudien el caso', 'Recibir una respuesta']),
   ('Asilo', 'Protección que un Estado ofrece a una persona extranjera que corre peligro en su país de origen.'),
   'Pedir asilo es un derecho reconocido en tratados internacionales. Mientras se estudia el caso, la persona es solicitante, y puede pasar mucho tiempo hasta que tenga una respuesta. La Convención sobre el Estatuto de los Refugiados de 1951 estableció quiénes pueden ser reconocidos y qué obligaciones tienen los países que la firmaron con ellos.',
   ['Se huye de un peligro.', 'El pedido se analiza.', 'Hay tratados que protegen.']),
 T('Las palabras que usamos',
   marcar('Dos maneras de contar una noticia', ('Primer titular', '{{Avalancha de extranjeros|palabra alarmante}} {{amenaza la ciudad|juicio sin datos}}.', 'Estas palabras generan miedo sin informar.'), ('Segundo titular', '{{Llegan 200 personas|dato}} que {{pidieron asilo al huir de una guerra|contexto}}.', 'Un dato con contexto permite entender.')),
   mx('Tocá las frases que informan sin prejuicios.', '[[Hoy se registraron 50 pedidos de asilo|1]] [[Vienen a quitarnos todo|0]] [[La mayoría escapa de un conflicto armado|1]] [[Son todos iguales|0]] [[Las escuelas sumaron 30 alumnos nuevos|1]]'),
   ('Prejuicio', 'Opinión formada de antemano sobre una persona o sobre un grupo sin conocerlo de manera suficiente.'),
   'La forma de nombrar influye en cómo se trata a quienes llegan. Hablar de invasiones o avalanchas convierte a personas con historias distintas en una amenaza. Informar con datos, explicar por qué se movieron y escuchar sus voces no impide debatir las políticas, pero ayuda a que la discusión parta de lo que sucede y no de temores.',
   ['Las palabras influyen.', 'Los datos ayudan a informar.', 'Se puede debatir sin prejuicios.'])],
 'recuerda': [
  R('Refugiado', 'Persona que salió de su país por temor fundado a persecución o violencia.', 'Quien huye de una guerra.'),
  R('Solicitante de asilo', 'Persona que pidió protección y todavía espera que resuelvan su caso.', 'En espera de respuesta.'),
  R('Desplazado interno', 'Persona obligada a dejar su hogar que sigue dentro de su país.', 'Mudarse a otra provincia.'),
  R('No devolución', 'Principio que prohíbe enviar a alguien a un lugar donde corre peligro.', 'Protege al refugiado.')]}
L2['3'] = {'temas': [
 T('Dónde se aplican las reglas',
   m('limite_frontera'),
   m('limite_frontera_x'),
   ('Paso fronterizo', 'Punto habilitado por los Estados para cruzar de un país a otro, donde se controlan documentos y cargas.'),
   'Las políticas migratorias se ven en lugares concretos, como un paso fronterizo, un puerto o un aeropuerto. Allí se piden documentos y se decide quién puede entrar y por cuánto tiempo. Sin embargo, la frontera es mucho más que un control: es una zona donde muchas personas cruzan a diario para trabajar, estudiar, comprar o visitar a sus familias.',
   ['Los pasos tienen controles.', 'La frontera es una zona.', 'Muchos cruzan todos los días.']),
 T('Argumentos sobre la llegada',
   balanza('¿Conviene facilitar la llegada de trabajadores extranjeros?', [('Cubren puestos que faltan ocupar', 'favor', 2), ('Pagan impuestos y consumen', 'favor', 1), ('Puede haber presión sobre viviendas y servicios', 'contra', 2), ('Algunos salarios pueden competir a la baja', 'contra', 1)]),
   balanza_x('¿Conviene exigir requisitos muy estrictos para entrar?', [('El Estado sabe mejor quién ingresa', 'favor', 1), ('Permite planificar servicios', 'favor', 1), ('Aumentan los cruces irregulares y peligrosos', 'contra', 2), ('Quedan fuera personas que podrían aportar', 'contra', 2)]),
   ('Regularización', 'Trámite por el cual un Estado otorga permiso legal a quienes ya viven en el país sin él.'),
   'Las políticas migratorias pueden ser más abiertas o más restrictivas, y cambian con los gobiernos y las circunstancias. Los especialistas discuten sus efectos según el país, el momento y el sector que se observe. Una misma medida puede ayudar a un rubro que necesita empleados y generar dificultades en una zona con poca vivienda disponible.',
   ['Hay políticas distintas.', 'Los efectos dependen del contexto.', 'Los datos orientan el debate.']),
 T('Reglas que cambiaron',
   linea(('Se firma la convención sobre refugiados', 1951, '🛟'), ('Canadá adopta un sistema de puntos', 1967, '🍁'), ('Se firma el acuerdo de Schengen en Europa', 1985, '🇪🇺'), ('Se aprueba un pacto mundial sobre migración', 2018, '🤝')),
   eleg('Elegí la opción correcta.', [('¿Qué busca un sistema de puntos?', ['Elegir según estudios, idioma y experiencia', 'Prohibir toda entrada', 'Sortear los pasaportes'], 'Suma características del solicitante.'), ('¿Qué facilitó el acuerdo de Schengen?', ['Circular entre países sin controles internos', 'Cerrar las fronteras europeas', 'Crear una sola lengua'], 'Se firmó en 1985 y se aplicó después.'), ('¿De qué se ocupa la convención de 1951?', ['De la protección de los refugiados', 'Del comercio de granos', 'De los límites marítimos'], 'Define quién es refugiado.')]),
   ('Visa', 'Autorización que un Estado concede a una persona extranjera para entrar o permanecer durante cierto tiempo.'),
   'Las reglas migratorias actuales son resultado de decisiones tomadas en distintos momentos. Hay normas internacionales, acuerdos entre países vecinos y leyes propias de cada Estado. Por eso una misma persona puede necesitar visa para visitar un lugar y ninguna para otro, según su nacionalidad y los convenios que su país haya firmado.',
   ['Existen normas internacionales.', 'Los países hacen acuerdos.', 'Los requisitos varían.'])],
 'recuerda': [
  R('Política migratoria', 'Reglas con las que un Estado ordena quién entra, permanece o trabaja.', 'Leyes de ingreso.'),
  R('Visa', 'Autorización para que una persona extranjera entre o permanezca un tiempo.', 'Visa de estudiante.'),
  R('Regularización', 'Trámite que da permiso legal a quienes ya viven en el país sin él.', 'Plazo para inscribirse.'),
  R('Integración', 'Proceso por el que quienes llegan y quienes reciben aprenden a convivir.', 'Clases de idioma.')]}
L2['4'] = {'temas': [
 T('El viaje del dinero',
   reco('Un envío de dinero a la familia', 'El dinero', ('Sueldo', '💼', 'la persona cobra por su trabajo en el destino', 'un ingreso'), ('Ahorro', '🐷', 'aparta una parte después de pagar sus gastos', 'un ahorro'), ('Envío', '📲', 'lo manda por una agencia que cobra comisión', 'un giro'), ('Uso', '🏠', 'la familia compra comida o paga estudios', 'bienestar')),
   orden('Ordená el recorrido de una remesa.', ['La persona cobra su sueldo', 'Aparta una parte', 'La envía y paga comisión', 'La familia la usa']),
   ('Comisión', 'Cantidad de dinero que cobra un banco o una agencia por hacer una operación para un cliente.'),
   'Las remesas suelen ser montos pequeños que se repiten todos los meses. Sumadas, representan cientos de miles de millones de dólares en el mundo y superan a la ayuda oficial para el desarrollo. Como cada envío tiene un costo, reducir las comisiones permite que una parte mayor llegue a las familias que esperan ese dinero.',
   ['Son envíos frecuentes.', 'Enviar tiene un costo.', 'Juntas suman muchísimo.']),
 T('Qué hacen las remesas',
   causas('Remesas', [('Miles de migrantes envían dinero a sus casas', 'económica'), ('Las aplicaciones permiten girar desde el celular', 'tecnológica'), ('Las familias mantienen lazos de confianza', 'social'), ('Algunos países facilitan las cuentas para recibirlo', 'política')], ['Más consumo en el origen', 'Estudios y salud pagados', 'Riesgo de dependencia']),
   clas('Ubicá cada efecto como beneficio o riesgo.', ['Beneficio', 'Riesgo'], [['Una familia puede pagar los remedios', 0], ['Un pueblo vive solo de lo que mandan de afuera', 1], ['Una joven termina sus estudios', 0], ['Si hay crisis en el destino, se cortan los ingresos', 1]]),
   ('Diáspora', 'Conjunto de personas de un mismo origen que viven dispersas en otros países y mantienen vínculos.'),
   'El efecto de las remesas depende de cómo se usen y de cuánto pesen en la economía. Ayudan a sostener el consumo, la salud y la educación, pero si el país no genera empleo, muchas personas seguirán teniendo que irse. Algunas comunidades en el exterior además reúnen fondos para arreglar escuelas, plazas o caminos de su lugar de origen.',
   ['Ayudan a las familias.', 'No reemplazan el empleo.', 'La diáspora también colabora.']),
 T('Vivir entre dos lugares',
   periodos('Migrar hacia 1900', 'Migrar hoy', [('✉️', 'Contacto con la familia', 'cartas que tardaban semanas', 'videollamadas al instante', 'c'), ('💱', 'Envío de dinero', 'lento y difícil', 'rápido desde el celular', 'c'), ('❤️', 'Deseo de seguir unidos', 'presente', 'presente', 'p'), ('🧳', 'Adaptarse a un lugar nuevo', 'es un desafío', 'es un desafío', 'p')]),
   periodos_x('Festejar lejos hace cien años', 'Festejar lejos ahora', [('📷', 'Compartir las fotos', 'demoraba mucho', 'es inmediato', 'c'), ('📞', 'Hablar con los abuelos', 'casi imposible', 'sencillo en muchos lugares', 'c'), ('🎉', 'Mantener las fiestas propias', 'se hacía', 'se hace', 'p'), ('🍲', 'Cocinar recetas de origen', 'se hacía', 'se hace', 'p')]),
   ('Transnacional', 'Que atraviesa las fronteras y une a personas, actividades u organizaciones de dos o más países.'),
   'Muchas personas migrantes no cortan sus lazos: participan a la vez en la vida de dos lugares. Envían dinero, opinan sobre lo que pasa en su pueblo, sostienen negocios a distancia y crían hijos que hablan dos idiomas. La tecnología facilita esa doble presencia, aunque no reemplaza el abrazo ni resuelve las dificultades de estar lejos.',
   ['Los lazos continúan.', 'La tecnología acerca.', 'La distancia sigue pesando.'])],
 'recuerda': [
  R('Remesa', 'Dinero que una persona migrante envía a familiares de su lugar de origen.', 'El giro mensual.'),
  R('Diáspora', 'Personas de un mismo origen dispersas en otros países que mantienen vínculos.', 'Una colectividad.'),
  R('Comisión', 'Dinero que cobra una entidad por realizar una operación para un cliente.', 'El costo del envío.'),
  R('Transnacional', 'Que atraviesa las fronteras y une personas o actividades de varios países.', 'Una familia en dos países.')]}

ACT2 = {
'1': [
 CLA('[[esquema]] Clasificá cada factor.', ['Expulsión', 'Atracción'], [('falta de trabajo en el pueblo', 0), ('universidades en la ciudad', 1), ('una guerra en la región', 0), ('parientes que ofrecen alojamiento en el destino', 1)], 'Unos empujan y otros atraen.'),
 MC('[[comparar]] ¿Cuál describe una migración interna?', ['A: | «Viajar a Chile | de vacaciones.»', 'B: | «Mudarse de Salta | a Mendoza.»', 'C: | «Irse a vivir | a España.»'], 'B: | «Mudarse de Salta | a Mendoza.»', 'No cruza fronteras internacionales.', 'analizar'),
 FB('El traslado numeroso de habitantes del campo a la ciudad se llama éxodo ___.', ['rural'], 'Cambió muchos países.'),
 KWIA('Alguien dice que las personas migran solo por dinero. Respondele con dos motivos más.', 'También migran para estudiar, reunirse con su familia, escapar de la violencia o de desastres naturales.', 'Se valora que dé dos motivos distintos del económico.')],
'2': [
 ORD('[[etapas]] Ordená la historia de una familia que pide refugio.', ['Estalla la violencia en su ciudad', 'Cruzan la frontera', 'Solicitan asilo', 'Reciben protección'], 'El asilo se pide al llegar.'),
 UNI('[[causas]] Uní cada hecho con la categoría que corresponde.', [('Huye de la guerra a otro país', 'Refugiado'), ('Huye de la guerra sin salir del país', 'Desplazado interno'), ('Pidió protección y espera respuesta', 'Solicitante de asilo')], 'Cada situación tiene su nombre.'),
 MC('Un país quiere devolver a una persona a un lugar donde la persiguen. ¿Qué principio lo impide?', ['La no devolución', 'La deslocalización', 'El bono demográfico'], 'La no devolución', 'Protege la vida.'),
 TF('En el mundo hay más desplazados internos que refugiados.', 'Verdadero', 'Muchos no cruzan fronteras.')],
'3': [
 TAP('[[error]] Tocá la anotación equivocada sobre las políticas migratorias.', ['Cada Estado fija requisitos de ingreso.', 'Todos los países tienen las mismas reglas.', 'Algunos acuerdos permiten circular más libremente.'], 1, 'Las reglas varían mucho.'),
 CLA('[[esquema]] Ubicá cada medida.', ['Más abierta', 'Más restrictiva'], [('libre circulación entre vecinos', 0), ('cupos muy bajos de ingreso', 1), ('regularizar a quienes ya viven allí', 0), ('expulsar a quienes no tienen permiso', 1)], 'Son enfoques distintos.'),
 MC('Una joven necesita un permiso para estudiar un año en otro país. ¿Qué debe tramitar?', ['Una visa', 'Un arancel', 'Una remesa'], 'Una visa', 'Autoriza el ingreso y la permanencia.'),
 FB('El trámite que da permiso legal a quienes ya viven en un país sin él es la ___.', ['regularización', 'regularizacion'], 'Permite trabajar con derechos.')],
'4': [
 MC('[[comparar]] ¿Qué afirmación sobre las remesas es más equilibrada?', ['A: | «Resuelven solas | la pobreza.»', 'B: | «Ayudan, pero no | sustituyen empleo.»', 'C: | «No sirven | para nada.»'], 'B: | «Ayudan, pero no | sustituyen empleo.»', 'Tienen alcances y límites.', 'analizar'),
 UNI('[[causas]] Uní cada acción con su efecto.', [('Bajar las comisiones', 'Llega más dinero a la familia'), ('Juntar fondos entre paisanos', 'Se arregla una escuela del pueblo'), ('Depender solo de remesas', 'Una crisis afuera golpea fuerte')], 'El uso y el peso importan.'),
 ORD('[[etapas]] Ordená cómo se arma una cadena migratoria.', ['Una persona migra', 'Consigue trabajo', 'Ayuda y cuenta su experiencia', 'Un pariente decide viajar'], 'Las redes facilitan el camino.'),
 KWIA('Explicá cómo una persona puede participar en la vida de dos países a la vez.', 'Puede enviar dinero, hablar por videollamada, seguir las noticias, mantener fiestas o apoyar proyectos de su pueblo.', 'Se valora que dé ejemplos concretos de vínculos con ambos lugares.')],
'5': [
 escape(MC('Relámpago. ¿Cómo se llama el dinero que envía un migrante a su familia?', ['Remesa', 'Arancel', 'Subsidio'], 'Remesa', 'Viaja desde el destino.')),
 MEM('Relámpago. Uní cada palabra con su pista.', [('Emigrar', 'salir'), ('Inmigrar', 'llegar'), ('Asilo', 'protección'), ('Visa', 'permiso')], 'Vocabulario de las migraciones.'),
 sopa(['ASILO', 'VISA', 'REMESA', 'ORIGEN', 'DESTINO', 'HUIDA'], 'Encontrá seis palabras de la misión.', 'Migraciones.'),
 TF('Relámpago. Un turista que visita un país una semana es un inmigrante.', 'Falso', 'No cambia su residencia.', 'error')]}

EX2 = [
 [1, MC('Una familia deja un pueblo sin empleo por una ciudad con fábricas. ¿Qué es la falta de empleo?', ['Un factor de expulsión', 'Un factor de atracción', 'Una remesa'], 'Un factor de expulsión', 'Empuja a irse.')],
 [1, CLA('Ubicá cada caso.', ['Migración interna', 'Migración internacional'], [('de Chaco a Santa Fe', 0), ('de Bolivia a Brasil', 1), ('del campo a la capital provincial', 0), ('de Italia a Uruguay', 1)], 'La frontera marca la diferencia.')],
 [1, FB('Para el país que recibe a una persona, ella es una ___.', ['inmigrante'], 'Llega a vivir.')],
 [2, ORD('Ordená el trámite de protección.', ['Llegar a otro país', 'Pedir asilo', 'Esperar el análisis', 'Obtener la respuesta'], 'Puede llevar tiempo.')],
 [2, SA('Una persona huyó de su casa por la violencia pero sigue en su país. ¿Cómo se la llama?', ['desplazado interno', 'desplazada interna', 'un desplazado interno', 'una desplazada interna', 'desplazado', 'desplazada'], 'No cruzó ninguna frontera.')],
 [2, TF('Hablar de avalancha para referirse a quienes llegan ayuda a informar con precisión.', 'Falso', 'Genera miedo sin datos.')],
 [3, MC('¿Qué acuerdo permite circular entre varios países europeos sin controles internos?', ['Schengen', 'Kioto', 'París'], 'Schengen', 'Se firmó en 1985.')],
 [3, UNI('Uní cada término con su significado.', [('visa', 'permiso de ingreso'), ('asilo', 'protección'), ('regularización', 'papeles para quien ya está')], 'Son herramientas distintas.')],
 [3, CLA('Ubicá cada argumento sobre abrir el ingreso.', ['A favor', 'En contra'], [('cubre puestos sin ocupar', 0), ('presiona los alquileres', 1), ('suma contribuyentes', 0), ('exige más servicios', 1)], 'El debate tiene varias miradas.')],
 [4, MC('En un país las remesas pesan muchísimo y hay crisis donde trabajan los migrantes. ¿Qué riesgo corre?', ['Que caigan los ingresos de muchas familias', 'Que suban solas las exportaciones', 'Que nada cambie'], 'Que caigan los ingresos de muchas familias', 'La dependencia es un riesgo.')],
 [4, FB('El conjunto de personas de un mismo origen dispersas por otros países es una ___.', ['diáspora', 'diaspora'], 'Mantienen vínculos.')],
 [4, UNI('Uní cada ejemplo con el vínculo que muestra.', [('giro mensual', 'económico'), ('videollamada', 'familiar'), ('fiesta típica', 'cultural')], 'Los lazos son variados.')]]

CAR2 = {
'1': car(['En un pueblo cierra la única fábrica y muchas familias se van a la capital. Explicá qué factores las empujan y cuáles las atraen.', 'Preguntá en tu casa por una mudanza familiar y anotá el origen, el destino y el motivo.', 'Compará una migración interna con una internacional: escribí una semejanza y una diferencia.', 'Una ciudad recibe miles de habitantes en pocos años y no construye viviendas ni escuelas. Explicá qué problemas aparecerán y por qué.'],
   ['Empuja la falta de empleo del pueblo y atraen las oportunidades de trabajo y servicios de la capital.', 'La respuesta debe nombrar los dos lugares y un motivo claro de la mudanza.', 'Ambas cambian la residencia; la internacional cruza una frontera y suele requerir documentos.', 'Habrá barrios sin servicios y escuelas llenas, porque la infraestructura no creció con la población.']),
'2': car(['Una familia huye de una guerra y cruza a un país vecino. Explicá qué nombre tiene su situación y qué puede pedir.', 'Buscá un titular sobre migrantes y marcá si usa datos o palabras que asustan.', 'Compará refugiado con desplazado interno usando un ejemplo para cada uno.', 'Un gobierno quiere devolver a una persona al país donde la perseguían. Explicá por qué no debería hacerlo y qué principio se aplica.'],
   ['Son solicitantes de asilo y, si se les reconoce, refugiados; pueden pedir protección internacional.', 'La respuesta debe citar el titular y justificar con palabras concretas si informa o alarma.', 'El refugiado cruzó la frontera; el desplazado sigue en su país, como quien huye a otra provincia.', 'El principio de no devolución prohíbe enviar a alguien a un lugar donde corre peligro grave.']),
'3': car(['Un sector necesita trabajadores y no hay suficientes en la zona. Explicá qué medida migratoria ayudaría y qué habría que prever.', 'Armá una tabla con dos argumentos a favor y dos en contra de facilitar el ingreso.', 'Compará un país que permite circular libremente a sus vecinos con uno que exige visa a todos.', 'En un país viven muchas personas sin papeles que trabajan sin derechos. Explicá qué opciones tiene el Estado y qué consecuencias puede tener cada una.'],
   ['Facilitar visas de trabajo ayudaría; habría que prever viviendas, servicios e integración.', 'Por ejemplo: a favor, empleo e impuestos; en contra, presión sobre viviendas y servicios.', 'En el primero el paso es sencillo y ágil; en el segundo se controla más y cuesta viajar.', 'Regularizar da derechos e impuestos; expulsar tiene costos humanos y económicos; dejar igual mantiene abusos.']),
'4': car(['Una madre envía dinero cada mes a sus hijos, que viven con los abuelos. Explicá en qué puede ayudar y qué dificultad queda.', 'Pensá una forma en que tu familia mantiene contacto con parientes lejanos y describila.', 'Compará cómo se comunicaba un migrante hace cien años con cómo lo hace hoy.', 'Un país recibe tantas remesas que casi no crea empleos propios. Explicá qué puede pasar si los migrantes pierden su trabajo y proponé una medida.'],
   ['Ayuda con comida, salud y estudios, pero la distancia sigue separando a la familia.', 'La respuesta debe nombrar un medio concreto, como videollamadas, mensajes o visitas.', 'Antes usaba cartas que demoraban semanas; hoy puede hablar y enviar dinero al instante.', 'Muchas familias perderían ingresos; conviene invertir en producción y empleo para depender menos.'])}

guardar('contenido/geografia-1/mision-5/mision-5.json', L1, ajustes=ajustes(ACT1, EX1, CAR1, 'Nivel jefe: población'))
guardar('contenido/geografia-1/mision-6/mision-6.json', L2, ajustes=ajustes(ACT2, EX2, CAR2, 'Nivel jefe: migraciones'))
