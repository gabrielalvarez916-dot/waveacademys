# -*- coding: utf-8 -*-
# Ciencias Naturales Integradas II (Avanzado, Año 2) · Misiones 3 y 4: lección interactiva (reemplaza al PDF), 4 actividades por nivel, 4 generales, examen y carpeta nueva.
# Escrito en sesión. La carpeta se reescribe (consignas para hacer en papel, sin referirse al PDF).
import sys, random
sys.path.insert(0, 'tools/interactiva'); from armar import *

AZ = random.Random(4234)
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

# ===== MISIÓN 3 · RESPIRACIÓN, CIRCULACIÓN Y EXCRECIÓN
L3 = {}
L3['1'] = {'temas': [
 T('El recorrido del aire',
   m('recorrido', recorrido='aire'),
   m('recorrido_x', recorrido='aire', consigna='Ordená el camino del aire.'),
   ('Vías respiratorias', 'Son los conductos que llevan el aire desde la nariz hasta los alvéolos, donde ocurre el intercambio de gases.'),
   'En el camino el aire se filtra, se entibia y se humedece, para llegar en buenas condiciones a los pulmones. Los bronquios se dividen muchas veces, como las ramas de un árbol, hasta terminar en bolsitas diminutas.',
   ['La nariz filtra y entibia.', 'La tráquea conduce.', 'Los alvéolos intercambian.']),
 T('Cómo entra y sale el aire',
   colores(('Inspirar', 'Al inspirar, el {{diafragma baja|movimientos}} y la {{caja torácica se agranda|cambios de volumen}}, por eso {{entra aire|resultados}}.'), ('Espirar', 'Al espirar, el {{diafragma sube|movimientos}} y el {{espacio se achica|cambios de volumen}}, entonces {{sale aire|resultados}}.'), ('Ejercicio', 'Al correr, los {{músculos entre las costillas|movimientos}} trabajan con fuerza y {{entra más aire|resultados}}.')),
   bcomp('Completá sobre la ventilación.', 'Cuando inspiramos, el [[diafragma]] se contrae y [[baja]].', 'Con más espacio dentro del [[tórax]], el aire [[entra]] en los pulmones.'),
   ('Ventilación pulmonar', 'Es la entrada y la salida de aire de los pulmones, producida por los cambios de tamaño de la caja torácica.'),
   'Los pulmones no tienen músculos para inflarse por su cuenta. El diafragma y los músculos de las costillas agrandan el espacio, y el aire entra. Al relajarse, el espacio disminuye y el aire sale sin esfuerzo en reposo.',
   ['Inspirar: el diafragma baja.', 'Espirar: el diafragma sube.', 'Cambia el volumen del tórax.']),
 T('Qué hay en el aire que sale',
   m('experimento', items=[ex_('¿El aire que soplamos tiene más dióxido de carbono que el del aula?', 'El aire espirado enturbiará antes el agua de cal.', 'el origen del aire', 'los segundos que tarda en enturbiarse el agua de cal', 'la misma cantidad de agua de cal y el mismo vaso', ['😮‍💨', 'aire soplado', 10], ['🎈', 'aire del aula', 90], 's', 'El aire espirado trae más dióxido de carbono, por eso enturbia antes.')]),
   m('experimento_x', consigna='Reconocé las variables de cada prueba.', items=[ex_('¿Subir escaleras cambia cuántas veces respiramos por minuto?', '', 'haber subido o no la escalera', 'las respiraciones por minuto', 'la misma persona y el mismo tiempo de conteo', ['', '', 0], ['', '', 0], '', ''), ex_('¿El tamaño de la bolsa de aire cambia cuánto dura el soplido?', '', 'el tamaño de la bolsa', 'los segundos que dura el soplido', 'la misma persona y la misma boquilla', ['', '', 0], ['', '', 0], '', '')]),
   ('Aire inspirado y espirado', 'El aire que sale de los pulmones tiene menos oxígeno y más dióxido de carbono que el aire que entra.'),
   'El aire no se transforma por completo al pasar por los pulmones: el que sale todavía contiene bastante oxígeno. Por eso sirve la respiración de rescate. El agua de cal permite notar la diferencia de dióxido de carbono.',
   ['Entra más oxígeno.', 'Sale más dióxido de carbono.', 'El agua de cal lo delata.'])],
 'recuerda': [
  R('Alvéolo', 'Es la bolsita del pulmón donde los gases pasan entre el aire y la sangre.', 'rodeado de capilares'),
  R('Diafragma', 'Es el músculo que al bajar agranda el tórax y permite que entre aire.', 'debajo de los pulmones'),
  R('Difusión', 'Es el movimiento de una sustancia desde donde hay más hacia donde hay menos.', 'el oxígeno cruza'),
  R('Aire espirado', 'Contiene menos oxígeno y más dióxido de carbono que el aire que entra.', 'enturbia el agua de cal')]}
L3['2'] = {'temas': [
 T('El corazón por dentro',
   m('partes', figura='corazon'),
   m('partes_x', figura='corazon', consigna='Señalá cada parte del corazón.'),
   ('Corazón', 'Es un órgano muscular con cuatro cavidades que impulsa la sangre por los vasos en dos circuitos a la vez.'),
   'Las aurículas reciben la sangre y los ventrículos la empujan hacia afuera. El ventrículo izquierdo tiene una pared más gruesa, porque envía sangre a todo el cuerpo. Unas válvulas impiden que vuelva hacia atrás.',
   ['Aurículas: reciben.', 'Ventrículos: impulsan.', 'Válvulas: un solo sentido.']),
 T('Una vuelta completa',
   m('recorrido', recorrido='sangre'),
   orden('Ordená cada tramo de la circulación.', ['Ventrículo derecho', 'Arteria pulmonar', 'Pulmones', 'Venas pulmonares', 'Aurícula izquierda'], ['Ventrículo izquierdo', 'Aorta', 'Órganos del cuerpo', 'Venas cavas', 'Aurícula derecha']),
   ('Circuitos menor y mayor', 'El circuito menor lleva la sangre a los pulmones y el mayor la distribuye por el resto del cuerpo.'),
   'En el circuito menor la sangre suelta dióxido de carbono y carga oxígeno. En el mayor entrega oxígeno y nutrientes a las células y recoge sus desechos. Después regresa al corazón y el recorrido empieza otra vez.',
   ['Menor: carga oxígeno.', 'Mayor: lo entrega.', 'Siempre pasa por el corazón.']),
 T('La sangre por dentro',
   tabla('Un tubo de sangre en reposo', ['Capa', 'Qué contiene', 'Aspecto'], [['Arriba', 'plasma: agua, nutrientes y desechos', 'amarillento'], ['Medio', 'glóbulos blancos y plaquetas', 'una línea clara'], ['Abajo', 'glóbulos rojos', 'rojo oscuro']], 'La sangre es un líquido con células que se pueden separar por su peso.'),
   unir('Uní cada componente con lo que hace.', [('Glóbulos rojos', 'llevan oxígeno'), ('Glóbulos blancos', 'defienden'), ('Plaquetas', 'forman coágulos'), ('Plasma', 'transporta nutrientes')], [('Hemoglobina', 'proteína que une oxígeno'), ('Arterias', 'salen del corazón'), ('Venas', 'regresan al corazón'), ('Capilares', 'permiten el intercambio')]),
   ('Componentes de la sangre', 'La sangre está formada por plasma, que es líquido, y por glóbulos rojos, glóbulos blancos y plaquetas.'),
   'Cada componente tiene una tarea distinta y por eso un análisis los cuenta por separado. Si faltan glóbulos rojos o hemoglobina, llega menos oxígeno a los tejidos y la persona puede sentirse cansada. El diagnóstico lo hace un médico.',
   ['Plasma: líquido.', 'Rojos: oxígeno.', 'Plaquetas: coágulos.'])],
 'recuerda': [
  R('Aurículas', 'Son las dos cavidades de arriba del corazón, que reciben la sangre.', 'derecha e izquierda'),
  R('Ventrículos', 'Son las dos cavidades de abajo, que impulsan la sangre hacia los vasos.', 'el izquierdo es más grueso'),
  R('Arterias y venas', 'Las arterias salen del corazón y las venas devuelven la sangre a él.', 'aorta y venas cavas'),
  R('Plasma', 'Es la parte líquida de la sangre, que transporta nutrientes y desechos.', 'un líquido amarillento')]}
L3['3'] = {'temas': [
 T('De la sangre a la orina',
   m('recorrido', recorrido='orina'),
   m('recorrido_x', recorrido='orina', consigna='Ordená el camino de la orina.'),
   ('Sistema urinario', 'Está formado por los riñones, los uréteres, la vejiga y la uretra, que producen y eliminan la orina.'),
   'La sangre entra a cada riñón por la arteria renal. Allí se filtra y sale más limpia por la vena renal. La orina baja por los uréteres, se acumula en la vejiga y se elimina por la uretra.',
   ['Riñones: filtran.', 'Vejiga: almacena.', 'Uretra: elimina.']),
 T('Lo que se recupera',
   transf('Nefrona', ('Primer paso', 'Sangre que llega al riñón', '¿Qué se filtra?', [('Pasan al tubo {{agua, sales, glucosa y urea}}', 'Las células y las proteínas grandes se quedan en la sangre.'), ('Vuelven a la sangre {{la glucosa y casi toda el agua}}', 'Se llama reabsorción.'), ('Queda en el tubo {{urea con un poco de agua y sales}}', 'Eso es la orina.')], 'Filtrar y recuperar permite limpiar sin perder lo útil.')),
   clas('¿Qué le pasa normalmente a cada cosa en el riñón?', ['Vuelve a la sangre', 'Sale con la orina', 'No llega a filtrarse'], [['Glucosa', 0], ['La mayor parte del agua', 0], ['Urea en exceso', 1], ['Sales sobrantes', 1], ['Glóbulos rojos', 2], ['Proteínas grandes', 2]]),
   ('Filtración y reabsorción', 'La filtración separa líquido de la sangre y la reabsorción devuelve a ella lo que el cuerpo necesita.'),
   'Si el riñón eliminara todo lo que filtra, perderíamos en minutos muchísima agua y alimento. Por eso la mayor parte regresa. Que aparezca glucosa o sangre en la orina es una señal que un profesional tiene que estudiar.',
   ['Primero se filtra.', 'Después se recupera.', 'Lo que sobra es orina.']),
 T('Agua que entra y agua que sale',
   m('grafico', items=[gr('Agua tomada y orina en un día templado', 'agua tomada (vasos)', 'orina (litros)', [{'n': 'orina', 'pts': [[2, 0.6], [4, 0.9], [6, 1.3], [8, 1.7], [10, 2.1]]}], [[8, 1.7, 'más agua, más orina']], 'Cuando entra más agua, el riñón elimina más.')]),
   m('grafico_x', consigna='Leé los datos en el gráfico.', items=[gr('Orina según la temperatura del día', 'temperatura (°C)', 'orina (ml)', [{'n': 'orina', 'pts': [[15, 1800], [20, 1600], [25, 1400], [30, 1100], [35, 900]]}], [], 'Con calor se pierde agua por el sudor y se orina menos.'), gr('Sudor durante una caminata', 'minutos', 'sudor (ml)', [{'n': 'sudor', 'pts': [[0, 0], [15, 120], [30, 260], [45, 390], [60, 500]]}], [], 'Cuanto más dura la actividad, más agua se pierde.')]),
   ('Balance de agua', 'Es el equilibrio entre el agua que entra al cuerpo y la que sale por la orina, el sudor y la respiración.'),
   'El riñón ajusta la cantidad de orina según lo que haga falta. Con calor o ejercicio se pierde más agua por la piel, y conviene reponerla. El color muy oscuro de la orina suele avisar que se está tomando poco.',
   ['Entra por bebidas y comidas.', 'Sale por varias vías.', 'El riñón ajusta.'])],
 'recuerda': [
  R('Nefrona', 'Es la unidad microscópica del riñón que filtra la sangre y forma orina.', 'alrededor de un millón'),
  R('Urea', 'Es un desecho de las proteínas que la sangre lleva hasta los riñones.', 'sale con la orina'),
  R('Reabsorción', 'Es el regreso a la sangre de sustancias útiles que se habían filtrado.', 'glucosa y agua'),
  R('Vejiga', 'Es el órgano que guarda la orina hasta que se elimina del cuerpo.', 'se estira al llenarse')]}
L3['4'] = {'temas': [
 T('Cuando el cuerpo hace ejercicio',
   colores(('Músculo', 'El músculo {{gasta más energía|pedidos}} y por eso {{el corazón late más rápido|ajustes}}.'), ('Pulmones', 'Sube el {{dióxido de carbono|avisos}} y {{la respiración se acelera|ajustes}}.'), ('Piel', 'Se junta {{calor|problemas}} y {{aparece el sudor|ajustes}}.')),
   clas('¿Qué sistema da cada respuesta?', ['Circulatorio', 'Respiratorio', 'Excretor o piel'], [['El corazón late más veces', 0], ['La sangre va más a los músculos', 0], ['Se respira más hondo', 1], ['Entra más aire por minuto', 1], ['Se transpira', 2], ['El riñón guarda agua', 2]]),
   ('Respuesta coordinada', 'Ante un cambio, varios sistemas modifican su trabajo al mismo tiempo para cubrir una misma necesidad.'),
   'Durante una carrera los músculos piden oxígeno y producen calor y dióxido de carbono. No existe un sistema que pueda resolver todo eso por su cuenta. La sangre conecta a todos, llevando lo que hace falta y retirando lo que sobra.',
   ['El músculo pide.', 'Varios sistemas responden.', 'La sangre conecta.']),
 T('Mantener el equilibrio',
   m('ciclo', items=[cic('Calor', ('Cambio', '🌡️', 'la temperatura interna sube por el ejercicio o el ambiente'), ('Detección', '🧠', 'el cerebro registra que hay más calor del adecuado'), ('Respuesta', '💦', 'la piel transpira y sus vasos se dilatan'), ('Vuelta', '✅', 'la temperatura baja y la respuesta se apaga'))]),
   eleg('Elegí la respuesta que ayuda a volver al equilibrio.', [('Hace mucho frío y la temperatura interna empieza a bajar.', ['El cuerpo tirita y achica los vasos de la piel.', 'El cuerpo transpira mucho.', 'Los vasos de la piel se abren.'], 'Hay que producir y conservar calor.'), ('Pasaste horas sin tomar nada en un día caluroso.', ['Aparece la sed y el riñón guarda agua.', 'El riñón elimina más agua.', 'La sed desaparece.'], 'Falta agua.'), ('Los músculos producen mucho dióxido de carbono.', ['La respiración se hace más rápida.', 'La respiración se detiene.', 'El corazón late menos.'], 'Hay que sacarlo.')]),
   ('Homeostasis', 'Es la capacidad de mantener las condiciones internas dentro de un rango, ajustando el funcionamiento cuando algo cambia.'),
   'Mantenerse estable no significa que el cuerpo se quede quieto. El cuerpo mide, compara y corrige todo el tiempo. Cuando la corrección logra su efecto, la respuesta disminuye. Así se cuidan la temperatura, el agua y la glucosa de la sangre.',
   ['Se detecta el cambio.', 'Se responde.', 'Se apaga la respuesta.']),
 T('Explicar con datos',
   revis(('Informe de Mía', 'Después de saltar me latía rapidísimo el corazón porque los pulmones bombean más sangre. Lo sé porque lo sentí.', [('¿El órgano que bombea es el correcto?', False, 'La sangre la bombea el corazón, no los pulmones.'), ('¿Hay datos medidos?', False, '«Rapidísimo» no es una medición.'), ('¿Explica para qué sirve el cambio?', False, 'Falta decir que llega más oxígeno a los músculos.')], 'Mi pulso pasó de 72 a 130 latidos por minuto al saltar: el corazón bombea más seguido y lleva más oxígeno a los músculos.')),
   escr('Explicá lo que muestran los datos.', ('Leo en reposo: 15 respiraciones por minuto. Después de subir escaleras: 28. ¿Por qué cambió?', [{'txt': 'Usás los dos datos', 're': '15.*28|28.*15'}, {'txt': 'Relacionás con el oxígeno o el dióxido de carbono', 're': 'ox[ií]geno|di[óo]xido|co2'}], 'Pasó de 15 a 28 porque los músculos necesitaban más oxígeno y había que sacar más dióxido de carbono.')),
   ('Explicación con evidencia', 'Es la que une un dato medido con un mecanismo del cuerpo que permite entender por qué ocurrió.'),
   'Una sensación ayuda a empezar, pero no alcanza. Conviene medir antes y después, en las mismas condiciones, y después relacionar el cambio con lo que se sabe de cada sistema. Así otra persona puede revisar el razonamiento.',
   ['Dato antes y después.', 'Mecanismo.', 'Conclusión prudente.'])],
 'recuerda': [
  R('Pulso', 'Es el latido de las arterias que se siente cuando el corazón impulsa sangre.', 'en la muñeca'),
  R('Termorregulación', 'Es el control de la temperatura del cuerpo mediante respuestas como sudar o tiritar.', 'sudor con calor'),
  R('Integración', 'Significa que los sistemas trabajan conectados para resolver una misma necesidad.', 'correr los activa'),
  R('Evidencia', 'Es el dato observado o medido que respalda una explicación sobre el cuerpo.', 'pulso de 72 a 130')]}

ACT3 = {
'1': [
 ORD('[[recorrido:aire]] Ordená el camino que hace el aire.', ['Fosas nasales', 'Faringe', 'Laringe', 'Tráquea', 'Bronquios y bronquiolos', 'Alvéolos'], 'De la nariz a los alvéolos.'),
 CLA('[[esquema]] Ubicá cada hecho según el momento de la ventilación.', ['Inspiración', 'Espiración'], [('El diafragma baja', 0), ('El tórax se agranda', 0), ('Entra aire', 0), ('El diafragma sube', 1), ('El tórax se achica', 1), ('Sale aire', 1)], 'Son movimientos opuestos.'),
 TAP('[[error]] Tocá la afirmación equivocada.', ['El oxígeno pasa del alvéolo a la sangre.', 'El aire que soplamos ya no tiene nada de oxígeno.', 'La nariz entibia el aire.'], 1, 'Todavía tiene bastante oxígeno.'),
 KWIA('En un aviso dice que respirar por la boca es igual que por la nariz. Explicá qué hace la nariz que la boca no hace tan bien.', 'La nariz filtra partículas, entibia y humedece el aire antes de que llegue a los pulmones.', 'Se valora que nombre filtrar y entibiar o humedecer.')],
'2': [
 UNI('[[rotular:corazon]] Rotulá las partes del corazón numeradas.', [('1', 'Aurícula derecha'), ('2', 'Ventrículo derecho'), ('3', 'Aurícula izquierda'), ('4', 'Ventrículo izquierdo')], 'Aurículas arriba, ventrículos abajo.'),
 ORD('[[recorrido:sangre]] Ordená la vuelta completa de la sangre desde el ventrículo derecho.', ['Ventrículo derecho', 'Arteria pulmonar', 'Pulmones', 'Venas pulmonares', 'Ventrículo izquierdo', 'Aorta', 'Órganos y tejidos', 'Venas cavas'], 'Primero pulmones, después el cuerpo.'),
 MC('Un análisis de Juli muestra pocas plaquetas. ¿Qué se puede complicar?', ['Que la sangre tarde más en coagular.', 'Que no pueda digerir almidón.', 'Que el aire no llegue a la nariz.'], 'Que la sangre tarde más en coagular.', 'Las plaquetas ayudan a formar el coágulo.', 'analizar'),
 FB('La sangre que vuelve de los pulmones entra al corazón por la aurícula ___ y sale hacia el cuerpo por la arteria ___.', ['izquierda', 'aorta'], 'Circuito mayor.')],
'3': [
 ORD('[[recorrido:orina]] Ordená la formación y salida de la orina.', ['Arteria renal', 'Riñón (nefronas)', 'Uréteres', 'Vejiga', 'Uretra'], 'De la sangre al exterior.'),
 CLA('[[esquema]] Ubicá cada sustancia según su destino normal.', ['Vuelve a la sangre', 'Se elimina'], [('glucosa', 0), ('gran parte del agua', 0), ('urea sobrante', 1), ('exceso de sales', 1)], 'El riñón recupera lo útil.'),
 Q('numeric', '[[graficar:2,0.6;4,0.9;6,1.3;8,1.7|vasos de agua|litros de orina]] Según los datos, ¿cuántos litros más se orinan con 8 vasos que con 4?', {}, {'acepta': ['0.8', '0,8']}, '1,7 − 0,9 = 0,8.'),
 MC('[[comparar]] ¿En qué día esperás orina más oscura y escasa?', ['A: | «Fresco y tomando agua | seguido.»', 'B: | «Mucho calor y casi sin | tomar nada.»', 'C: | «Templado y con sopa | y frutas.»'], 'B: | «Mucho calor y casi sin | tomar nada.»', 'El riñón ahorra agua.', 'analizar')],
'4': [
 UNI('[[causas]] Uní cada cambio con la respuesta del cuerpo.', [('Los músculos gastan más', 'el corazón late más rápido'), ('Sube el dióxido de carbono', 'se respira más'), ('Sube la temperatura', 'aparece el sudor'), ('Falta agua', 'aparece la sed')], 'Cada cambio tiene su ajuste.', 'analizar'),
 CLA('[[experimento]] Se quiere saber si trotar cambia el pulso. Ubicá cada elemento.', ['Cambia', 'Se mide', 'Queda igual'], [('Trotar o estar quieto', 0), ('Latidos por minuto', 1), ('La misma persona', 2), ('El mismo tiempo de conteo', 2)], 'Una sola variable se cambia.'),
 MS('¿Cuáles son ejemplos de homeostasis?', ['Transpirar cuando hace calor.', 'Sentir sed cuando falta agua.', 'Que crezca el pelo.', 'Que se gaste la suela de una zapatilla.'], ['Transpirar cuando hace calor.', 'Sentir sed cuando falta agua.'], 'Corrigen una condición interna.', 'analizar'),
 KWIA('Explicá cómo trabajan juntos los sistemas respiratorio y circulatorio cuando subís corriendo una escalera.', 'El respiratorio mete más oxígeno y saca dióxido de carbono; el circulatorio late más rápido y lleva ese oxígeno a los músculos.', 'Se valora que nombre los dos sistemas y qué transporta cada uno.')],
'5': [
 escape(MC('Relámpago. ¿Dónde cruza el oxígeno hacia la sangre?', ['Alvéolos', 'Tráquea', 'Laringe'], 'Alvéolos', 'Rodeados de capilares.')),
 MEM('Relámpago. Uní cada órgano con su tarea en el cuerpo humano.', [('corazón', 'bombea'), ('riñón', 'filtra'), ('pulmón', 'intercambia gases'), ('vejiga', 'almacena')], 'Los órganos de la misión.'),
 sopa(['ALVEOLO', 'ARTERIA', 'VENA', 'NEFRONA', 'PLASMA', 'UREA'], 'Encontrá seis palabras de la misión.', 'Tres sistemas.'),
 TF('Relámpago. Todas las arterias llevan sangre rica en oxígeno.', 'Falso', 'La arteria pulmonar lleva sangre pobre en oxígeno.', 'error')]}

EX3 = [
 [1, MC('Sofi infla un globo y nota que su tórax se achica al soplar. ¿Qué hace el diafragma al espirar?', ['Se relaja y sube.', 'Se contrae y baja.', 'Se queda totalmente quieto.'], 'Se relaja y sube.', 'Disminuye el espacio.', 'analizar')],
 [1, ORD('Ordená el camino de una bocanada de aire al inspirar.', ['Nariz', 'Tráquea', 'Bronquios', 'Alvéolos'], 'Hacia adentro.')],
 [1, TF('El aire que sale de los pulmones tiene más dióxido de carbono que el que entra.', 'Verdadero', 'Lo recibe de la sangre.')],
 [2, MC('A una persona le hacen una transfusión de glóbulos rojos porque los tejidos reciben poco oxígeno. ¿Por qué ayuda?', ['Porque los glóbulos rojos transportan oxígeno.', 'Porque digieren los nutrientes.', 'Porque filtran la urea.'], 'Porque los glóbulos rojos transportan oxígeno.', 'Llevan hemoglobina.', 'analizar')],
 [2, CLA('Ubicá cada tramo en su circuito.', ['Circuito menor', 'Circuito mayor'], [('arteria pulmonar', 0), ('venas pulmonares', 0), ('aorta', 1), ('venas cavas', 1)], 'Menor: pulmones.')],
 [2, FB('En un corte del corazón, la cavidad de pared más gruesa, que impulsa sangre a todo el cuerpo, es el ventrículo ___.', ['izquierdo'], 'Hace más fuerza.')],
 [3, ORD('Ordená lo que le pasa al líquido en una nefrona y después.', ['Se filtra de la sangre', 'Se recupera lo útil', 'La orina baja por el uréter', 'Se junta en la vejiga'], 'Filtrar, recuperar, eliminar.')],
 [3, MC('En un análisis de orina aparece glucosa. ¿Qué es lo correcto pensar?', ['Que conviene que lo estudie un profesional.', 'Que es lo esperable en cualquiera.', 'Que el pulmón funciona mejor.'], 'Que conviene que lo estudie un profesional.', 'Normalmente se recupera.', 'analizar')],
 [3, TF('Todo el líquido que filtran los riñones termina en la vejiga.', 'Falso', 'La mayor parte se reabsorbe.')],
 [4, MC('Dani corre y su cara se pone colorada y transpira. ¿Qué está regulando el cuerpo?', ['La temperatura', 'La estatura', 'El color de los ojos'], 'La temperatura', 'Libera calor.', 'analizar')],
 [4, UNI('Uní cada sistema con su aporte durante una carrera.', [('respiratorio', 'trae oxígeno'), ('circulatorio', 'lo reparte'), ('excretor', 'cuida el agua')], 'Trabajan juntos.')],
 [4, FB('El cuerpo sube la frecuencia del pulso y la respiración y luego los baja: así cuida su equilibrio interno, llamado ___.', ['homeostasis'], 'Ajuste continuo.')]]

CAR3 = {
'1': car(['¿Qué diferencia hay entre respirar aire y la respiración celular?', 'Dibujá el camino del aire desde la nariz hasta un alvéolo y rotulá cada parte.', 'Pedro cuenta 15 respiraciones por minuto sentado y 34 después de jugar al fútbol. Explicá qué relación hay entre ese cambio y lo que necesitan sus músculos.', 'Un modelo usa una botella cortada, un globo adentro y una membrana abajo que se puede tirar. Compará cada pieza con el cuerpo y explicá qué muestra y qué no.'],
   ['Respirar mueve aire en los pulmones; la respiración celular obtiene energía dentro de las células.', 'Nariz, faringe, laringe, tráquea, bronquios, bronquiolos y alvéolos, en ese orden.', 'Los músculos gastan más energía, necesitan más oxígeno y producen más dióxido de carbono; respirar más seguido cubre las dos cosas.', 'La botella es el tórax, el globo un pulmón y la membrana el diafragma; muestra el cambio de volumen, pero no los alvéolos ni el intercambio.']),
'2': car(['¿Por qué se dice que la circulación humana es doble?', 'Hacé un esquema del corazón con sus cuatro cavidades y marcá con flechas el sentido de la sangre.', 'El ventrículo izquierdo tiene una pared mucho más gruesa que el derecho. Explicá por qué, comparando hasta dónde envía la sangre cada uno.', 'Un análisis muestra hemoglobina baja en una chica que se cansa al subir escaleras. Explicá qué relación puede haber entre ambos datos y qué debería hacer.'],
   ['Porque la sangre pasa dos veces por el corazón en cada vuelta: circuito menor y circuito mayor.', 'Dos aurículas arriba y dos ventrículos abajo; la sangre entra por las aurículas y sale por los ventrículos.', 'El derecho solo envía a los pulmones, que están cerca; el izquierdo empuja hacia todo el cuerpo y necesita más fuerza.', 'Con menos hemoglobina llega menos oxígeno a los músculos y aparece cansancio; conviene consultar a un médico para estudiar la causa.']),
'3': car(['¿Qué tarea cumple cada parte del sistema urinario?', 'Anotá durante un día qué líquidos tomaste y en qué momentos tuviste sed.', 'Los riñones filtran muchos litros de líquido por día, pero solo se elimina alrededor de uno y medio de orina. Explicá qué pasa con el resto y por qué importa.', 'En un día de 34 grados, Marcos jugó toda la tarde, tomó poco y orinó escaso y oscuro. Explicá qué muestra eso sobre el trabajo del riñón y qué le aconsejás.'],
   ['Riñones filtran, uréteres conducen, vejiga almacena y uretra elimina.', 'Ejemplo: mate a la mañana, agua en el recreo, sed después de educación física.', 'El resto vuelve a la sangre por reabsorción; sin eso el cuerpo perdería enseguida agua, sales y glucosa que necesita.', 'El riñón está ahorrando agua porque se perdió mucha por el sudor; conviene tomar agua seguido y descansar a la sombra.']),
'4': car(['¿Qué significa que el cuerpo mantiene la homeostasis?', 'Armá una red con los sistemas digestivo, respiratorio, circulatorio y excretor, con flechas que digan qué se pasan.', 'Al correr, una persona respira más, su pulso sube y transpira. Explicá qué necesidad resuelve cada cambio y cómo se relacionan entre sí.', 'Dos estudiantes miden el pulso: una apenas termina de correr y el otro diez minutos después. Comparan y sacan conclusiones. Explicá por qué la comparación falla y cómo hacerla bien.'],
   ['Que conserva sus condiciones internas dentro de un rango, ajustando su funcionamiento ante los cambios.', 'Digestivo entrega nutrientes a la sangre, respiratorio oxígeno, excretor retira desechos; circulatorio los comunica.', 'Respirar más trae oxígeno, el pulso lo reparte y el sudor libera el calor; las tres respuestas sirven al trabajo de los músculos.', 'Midieron en momentos distintos, así que no se sabe qué produce la diferencia; los dos deben medir a la misma cantidad de tiempo después de correr.'])}

# ===== MISIÓN 4 · SISTEMA NERVIOSO Y ENDOCRINO
L4 = {}
L4['1'] = {'temas': [
 T('Las partes de la neurona',
   m('partes', figura='neurona'),
   m('partes_x', figura='neurona', consigna='Señalá cada parte de la neurona.'),
   ('Neurona', 'Es la célula del sistema nervioso que recibe señales, las integra y las conduce hasta otras células.'),
   'Las dendritas captan los mensajes y el cuerpo celular los reúne. El axón lleva el impulso hasta sus terminales. En muchas neuronas, la vaina de mielina cubre el axón y hace que la señal viaje mucho más rápido.',
   ['Dendritas: reciben.', 'Axón: conduce.', 'Mielina: acelera.']),
 T('La sinapsis paso a paso',
   m('recorrido', items=[{'nombre': 'De una neurona a la siguiente', 'ficha': '✉️', 'est': [['Axón', '➡️', 'el impulso eléctrico avanza hasta el extremo', 'señal eléctrica'], ['Terminal', '🫧', 'las vesículas se preparan para liberar su contenido', 'vesículas'], ['Espacio sináptico', '↔️', 'los neurotransmisores cruzan la separación', 'señal química'], ['Receptor', '🔑', 'el mensajero se une a la célula siguiente', 'unido'], ['Nueva respuesta', '⚡', 'la otra célula se activa o se frena', 'respuesta']]}]),
   orden('Ordená lo que ocurre en una sinapsis.', ['Llega el impulso', 'Se liberan neurotransmisores', 'Cruzan el espacio', 'Se unen a receptores', 'Responde la otra célula'], ['Ves una pelota', 'Los ojos envían señales', 'El encéfalo interpreta', 'Sale una orden motora', 'La mano la ataja']),
   ('Sinapsis', 'Es la zona de comunicación entre una neurona y otra célula, donde el mensaje pasa de una a otra.'),
   'En la sinapsis química las células no se tocan. La primera libera neurotransmisores, que cruzan un espacio diminuto y se unen a receptores. El efecto puede activar o frenar a la célula que los recibe.',
   ['No se tocan.', 'Cruzan mensajeros.', 'Activan o frenan.']),
 T('Qué afecta la transmisión',
   marcar('Texto', ('Sueño', '{{Dormir poco|Causa.}} hace que {{la atención y la respuesta se vuelvan más lentas|Efecto.}}. Por eso {{conviene no manejar ni usar herramientas con mucho sueño|Cuidado concreto.}}.', 'Causa, efecto y cuidado en tres marcas.'),
          ('Alcohol', '{{El alcohol altera la comunicación entre neuronas|Causa.}} y {{disminuye los reflejos y el juicio|Efecto.}}. {{Por eso no es compatible con conducir|Cuidado concreto.}}.', 'Lo que cambia la sinapsis cambia la conducta.')),
   bcomp('Completá sobre la comunicación entre neuronas.', 'El mensaje viaja por el [[axón]] y llega a la [[sinapsis]].', 'Allí se liberan [[neurotransmisores]] que se unen a los [[receptores]].'),
   ('Neurotransmisor', 'Es una sustancia que una neurona libera para enviar un mensaje químico a la célula que sigue.'),
   'Muchas sustancias pueden modificar lo que pasa en la sinapsis, y por eso cambian la atención, el ánimo o los reflejos. El sueño insuficiente también afecta la velocidad de respuesta. Cuidar el sistema nervioso es parte de la vida diaria.',
   ['El sueño importa.', 'Hay sustancias que alteran.', 'Los reflejos se resienten.'])],
 'recuerda': [
  R('Dendritas', 'Son las ramificaciones de la neurona que reciben señales de otras células.', 'como antenas'),
  R('Axón', 'Es la prolongación que conduce el impulso desde el cuerpo celular hacia adelante.', 'puede ser muy largo'),
  R('Sinapsis', 'Es el lugar donde una neurona se comunica con otra célula del cuerpo.', 'hay un espacio'),
  R('Mielina', 'Es la cubierta del axón que permite que el impulso viaje más rápido.', 'como un aislante')]}
L4['2'] = {'temas': [
 T('El arco reflejo',
   m('recorrido', recorrido='reflejo'),
   m('recorrido_x', recorrido='reflejo', consigna='Ordená el camino de un reflejo.'),
   ('Acto reflejo', 'Es una respuesta rápida y automática que se organiza en la médula antes de que se tome conciencia.'),
   'Cuando algo quema o pincha, el aviso llega a la médula y desde allí sale la orden al músculo. El cerebro se entera un instante después y entonces se siente el dolor. Así se gana tiempo y se evita más daño.',
   ['Es rápido.', 'No se decide.', 'Protege.']),
 T('Central y periférico',
   tabla('Dos grandes divisiones', ['División', 'Qué incluye', 'Tarea'], [['Central', 'encéfalo y médula espinal', 'procesa e integra'], ['Periférico somático', 'nervios hacia piel y músculos', 'sentir y mover a voluntad'], ['Periférico autónomo', 'nervios hacia órganos internos', 'regular sin pensarlo']], 'El centro decide y los nervios comunican.'),
   clas('¿Central o periférico?', ['Central', 'Periférico'], [['Cerebro', 0], ['Cerebelo', 0], ['Médula espinal', 0], ['Nervio de la mano', 1], ['Nervio óptico que sale del ojo', 1], ['Nervios que llegan al estómago', 1]]),
   ('División del sistema nervioso', 'El sistema central procesa la información y el periférico la lleva y la trae por medio de los nervios.'),
   'Las dos divisiones trabajan juntas en casi todo lo que hacemos. Los nervios sensitivos traen datos del exterior y del interior del cuerpo. Los motores llevan las respuestas hasta los músculos y las glándulas que van a actuar.',
   ['Sensitivos: traen.', 'Motores: llevan.', 'Centro: procesa.']),
 T('El piloto automático',
   colores(('Susto', 'Ante un susto, el {{sistema simpático|nombres del sistema}} {{acelera el pulso|efectos}} y {{agranda las pupilas|efectos}}.'), ('Descanso', 'Al descansar, el {{parasimpático|nombres del sistema}} {{baja el pulso|efectos}} y {{activa la digestión|efectos}}.'), ('Siesta', 'Después de comer, {{sin decidirlo|autónomo}} {{se digiere|procesos}}.')),
   unir('Uní cada situación con lo que hace el sistema autónomo.', [('Un perro ladra de golpe', 'sube el pulso'), ('Relajarse tras la cena', 'favorece la digestión'), ('Pasar a un cuarto oscuro', 'agranda las pupilas'), ('Salir al sol fuerte', 'achica las pupilas')], [('Simpático', 'prepara para actuar'), ('Parasimpático', 'favorece el descanso'), ('Somático', 'mueve músculos a voluntad'), ('Sensitivo', 'trae información')]),
   ('Sistema autónomo', 'Es la parte del sistema nervioso que regula los órganos internos sin que la persona tenga que pensarlo.'),
   'Tiene dos ramas que suelen actuar de manera opuesta. La simpática prepara al cuerpo para una exigencia y la parasimpática favorece el reposo. El equilibrio entre ambas cambia a lo largo del día según lo que pasa.',
   ['Simpático activa.', 'Parasimpático calma.', 'Funcionan solos.'])],
 'recuerda': [
  R('Encéfalo', 'Es la parte del sistema central que está protegida dentro del cráneo.', 'cerebro, cerebelo, tronco'),
  R('Médula espinal', 'Es el cordón de tejido nervioso que comunica el encéfalo con el cuerpo.', 'dentro de la columna'),
  R('Nervio', 'Es un conjunto de fibras que lleva señales entre el centro y el cuerpo.', 'nervio óptico'),
  R('Reflejo', 'Es una respuesta automática y veloz que ayuda a evitar un daño.', 'retirar la mano')]}
L4['3'] = {'temas': [
 T('El control de la glucosa',
   m('ciclo', items=[cic('Glucosa', ('Comida', '🍎', 'después de comer sube la glucosa en la sangre'), ('Insulina', '🔑', 'el páncreas libera insulina'), ('Entrada', '🚪', 'las células toman glucosa y el hígado la guarda'), ('Descenso', '📉', 'el nivel baja y se libera menos insulina'))]),
   orden('Ordená cómo se controla cada situación.', ['Pasan horas sin comer', 'Baja la glucosa', 'El páncreas libera glucagón', 'El hígado saca su reserva', 'La glucosa se recupera'], ['Falta agua en el cuerpo', 'La sangre se concentra', 'El encéfalo lo detecta', 'Se libera una hormona', 'El riñón ahorra agua']),
   ('Retroalimentación', 'Es el control en el que el resultado de una respuesta vuelve a informar al sistema para frenarla o ajustarla.'),
   'La insulina baja la glucosa y, al bajar, el páncreas libera menos insulina. El glucagón hace lo contrario cuando pasan horas sin comer. Cuando este control no funciona bien puede haber diabetes, que se diagnostica y trata con profesionales.',
   ['Insulina baja.', 'Glucagón sube.', 'Se autorregulan.']),
 T('Leer una curva',
   m('grafico', items=[gr('Glucosa después de una merienda', 'minutos', 'glucosa (mg/dl)', [{'n': 'glucosa', 'pts': [[0, 90], [30, 135], [60, 120], [90, 100], [120, 92]]}], [[120, 92, 'vuelve cerca del inicio']], 'Sube tras comer y la insulina la devuelve a su rango.')]),
   m('grafico_x', consigna='Leé la curva y respondé.', items=[gr('Insulina después de la misma merienda', 'minutos', 'insulina (unidades)', [{'n': 'insulina', 'pts': [[0, 8], [30, 55], [60, 40], [90, 20], [120, 10]]}], [], 'La insulina acompaña a la glucosa.'), gr('Hormona del sueño a lo largo de la noche', 'horas desde las 20', 'melatonina (unidades)', [{'n': 'melatonina', 'pts': [[0, 5], [2, 30], [4, 55], [6, 70], [8, 45], [10, 15]]}], [], 'Aumenta de noche y baja hacia la mañana.')]),
   ('Niveles hormonales', 'La cantidad de una hormona en la sangre cambia según la hora, la comida y la situación del cuerpo.'),
   'Un solo valor dice poco si no se sabe cuándo se tomó. Por eso muchos análisis piden ayuno o un horario fijo. Ver la curva completa permite distinguir una subida normal de una que no vuelve a bajar.',
   ['Mirar el momento.', 'Comparar con el inicio.', 'Ver si regresa.']),
 T('Nervios y hormonas juntos',
   transf('Comparación', ('Mensaje', 'El cuerpo necesita coordinar.', '¿Por qué vías?', [('Por los nervios viaja una señal {{rápida y dirigida}}', 'Llega a un lugar preciso.'), ('Por la sangre viaja una hormona {{más lenta y duradera}}', 'Llega a todas las células con receptor.'), ('Juntas permiten {{reaccionar ya y sostener la respuesta}}', 'Los dos sistemas se complementan.')], 'Una vía es la del instante y otra la del rato largo.')),
   eleg('Elegí qué sistema actúa principalmente.', [('Cerrar los ojos cuando algo se acerca de golpe.', ['Nervioso', 'Endocrino', 'Digestivo'], 'Es instantáneo.'), ('Crecer varios centímetros durante un año.', ['Endocrino', 'Nervioso', 'Excretor'], 'Es lento y sostenido.'), ('Cambios de la pubertad a lo largo del tiempo.', ['Endocrino', 'Respiratorio', 'Circulatorio'], 'Intervienen hormonas.')]),
   ('Sistema neuroendocrino', 'Es la coordinación entre nervios y glándulas, que permite responder rápido y también mantener los cambios en el tiempo.'),
   'El hipotálamo, en el encéfalo, conecta los dos sistemas: recibe información nerviosa y controla a la hipófisis. Así una situación que se percibe puede terminar cambiando lo que fabrican glándulas que están lejos del encéfalo.',
   ['Hipotálamo conecta.', 'Hipófisis dirige.', 'Las glándulas responden.'])],
 'recuerda': [
  R('Glándula endocrina', 'Es un órgano que fabrica hormonas y las vuelca directamente en la sangre.', 'tiroides, páncreas'),
  R('Insulina', 'Es la hormona del páncreas que ayuda a bajar la glucosa de la sangre.', 'actúa tras comer'),
  R('Glucagón', 'Es la hormona que hace subir la glucosa cuando pasan horas sin comer.', 'actúa en el hígado'),
  R('Receptor', 'Es la estructura de una célula que reconoce una hormona y permite responder.', 'llave y cerradura')]}
L4['4'] = {'temas': [
 T('La alarma del cuerpo',
   m('experimento', items=[ex_('¿Respirar lento unos minutos cambia el pulso después de un juego agitado?', 'El pulso bajará antes si se respira lento.', 'la forma de descansar', 'los latidos por minuto a los tres minutos', 'la misma persona, el mismo juego y el mismo tiempo', ['🧘', 'respirando lento', 82], ['🗣️', 'charlando', 96], 'latidos', 'En esta prueba respirar lento ayudó a que el pulso bajara antes.')]),
   m('experimento_x', consigna='Reconocé las variables de cada estudio.', items=[ex_('¿La música tranquila cambia el pulso al descansar?', '', 'escuchar o no música tranquila', 'los latidos por minuto', 'la misma persona, postura y tiempo', ['', '', 0], ['', '', 0], '', ''), ex_('¿Dormir más horas cambia el tiempo de reacción?', '', 'las horas de sueño', 'los milisegundos en reaccionar', 'la misma prueba y la misma hora del día', ['', '', 0], ['', '', 0], '', '')]),
   ('Respuesta de estrés', 'Es el conjunto de cambios nerviosos y hormonales que prepara al cuerpo para enfrentar un desafío.'),
   'El sistema simpático y la adrenalina actúan en segundos, y el cortisol sostiene la respuesta un rato más. Es útil si después se apaga. Cuando el malestar se mantiene, hablar con alguien de confianza o con un profesional ayuda.',
   ['Sube el pulso.', 'Se activa la atención.', 'Debe apagarse.']),
 T('El reloj de cada día',
   m('grafico', items=[gr('Nivel de alerta a lo largo de un día', 'hora', 'alerta (puntos)', [{'n': 'alerta', 'pts': [[0, 3], [4, 1], [8, 5], [12, 8], [16, 7], [20, 6], [22, 4]]}], [], 'La alerta sube y baja siguiendo un ritmo diario, con su mínimo de madrugada.')]),
   mx('Tocá los hábitos que ayudan a cuidar el reloj interno.', '[[Acostarse a una hora parecida cada día|1]] [[Usar el celular con brillo alto en la cama|0]] [[Recibir luz natural a la mañana|1]] [[Cambiar de horario cada noche|0]]', '[[Bajar las luces antes de dormir|1]] [[Tomar bebidas con cafeína de noche|0]] [[Moverse durante el día|1]] [[Estudiar toda la noche seguido|0]]'),
   ('Ritmo circadiano', 'Es un ciclo interno de alrededor de veinticuatro horas que organiza el sueño, la alerta y la temperatura.'),
   'El reloj se ajusta sobre todo con la luz. A la mañana la claridad ayuda a despertar, y de noche la oscuridad favorece la melatonina. En la adolescencia suele correrse hacia más tarde, y por eso cuesta madrugar.',
   ['La luz lo ajusta.', 'La noche favorece el sueño.', 'Horarios parecidos ayudan.']),
 T('Revisar lo que se afirma',
   revis(('Posteo viral', 'Este truco elimina el estrés para siempre en un minuto. A mi primo le funcionó, así que sirve para todos.', [('¿Es posible eliminar para siempre la respuesta de estrés?', False, 'Es un mecanismo normal del cuerpo.'), ('¿Un caso alcanza como prueba?', False, 'Lo que le pasó a una persona no vale para todas.'), ('¿Cita una fuente que se pueda revisar?', False, 'No hay autor ni estudio.')], 'Respirar lento puede ayudar a calmarse en algunos momentos, pero no elimina el estrés; si el malestar sigue, conviene pedir ayuda.')),
   escr('Escribí un consejo basado en lo que aprendiste.', ('Un compañero duerme cinco horas antes de cada prueba. ¿Qué le dirías y por qué?', [{'txt': 'Proponés un cambio concreto', 're': 'dorm|acost|horario|luz|celular|descans'}, {'txt': 'Explicás por qué', 're': 'porque|ya que|así|ayuda'}], 'Conviene acostarse antes y repartir el estudio, porque dormir ayuda a fijar lo aprendido y a prestar atención.')),
   ('Pensamiento crítico en salud', 'Consiste en revisar quién afirma algo sobre el cuerpo, con qué pruebas lo hace y para quiénes vale.'),
   'Los consejos que prometen resultados totales y rápidos suelen exagerar. Antes de compartirlos conviene buscar la fuente y preguntar si hay estudios con muchas personas. Ante un problema que se repite, la consulta profesional es el camino.',
   ['Buscar la fuente.', 'Desconfiar de lo total.', 'Consultar.'])],
 'recuerda': [
  R('Adrenalina', 'Es la hormona que en segundos prepara al cuerpo para responder a un desafío.', 'sube el pulso'),
  R('Cortisol', 'Es la hormona que sostiene la energía disponible durante la respuesta de estrés.', 'glándulas suprarrenales'),
  R('Melatonina', 'Es la hormona que aumenta con la oscuridad y favorece el comienzo del sueño.', 'de noche'),
  R('Ritmo circadiano', 'Es el ciclo interno de cerca de un día que se ajusta con la luz.', 'sueño y vigilia')]}

ACT4 = {
'1': [
 UNI('[[rotular:neurona]] Rotulá las partes de la neurona.', [('1', 'Dendritas'), ('2', 'Cuerpo celular'), ('3', 'Axón'), ('4', 'Vaina de mielina')], 'El mensaje entra por las dendritas.'),
 ORD('[[etapas]] Ordená lo que ocurre en la comunicación entre dos neuronas.', ['El impulso recorre el axón', 'Se liberan neurotransmisores', 'Cruzan el espacio sináptico', 'Se unen a receptores'], 'De eléctrico a químico.'),
 MC('[[comparar]] ¿Cuál conduce el impulso más rápido?', ['A: | «Axón grueso | con mielina.»', 'B: | «Axón fino | sin mielina.»', 'C: | «Axón cortado | en el medio.»'], 'A: | «Axón grueso | con mielina.»', 'La mielina acelera.', 'analizar'),
 TAP('[[error]] Tocá la afirmación equivocada sobre la sinapsis química.', ['Las células quedan separadas por un espacio.', 'La señal pasa porque las dos células están pegadas.', 'Intervienen receptores.'], 1, 'No se tocan.')],
'2': [
 ORD('[[recorrido:reflejo]] Ordená el arco reflejo.', ['Receptor', 'Neurona sensitiva', 'Médula espinal', 'Neurona motora', 'Músculo'], 'No espera al cerebro.'),
 CLA('[[esquema]] Ubicá cada estructura.', ['Sistema central', 'Sistema periférico'], [('cerebro', 0), ('médula espinal', 0), ('nervio de la pierna', 1), ('nervios del intestino', 1)], 'El centro está protegido por hueso.'),
 FB('La neurona que trae el aviso desde la piel es la ___ y la que lleva la orden al músculo es la ___.', ['sensitiva', 'motora'], 'Ida y vuelta.'),
 KWIA('Tocás una olla caliente: sacás la mano y recién después sentís dolor. Explicá por qué ocurre en ese orden.', 'La médula organiza el reflejo y ordena retirar la mano antes de que el aviso llegue al cerebro, donde se siente el dolor.', 'Se valora que nombre la médula y que el cerebro se entera después.')],
'3': [
 CLA('[[esquema]] Ubicá cada característica.', ['Sistema nervioso', 'Sistema endocrino'], [('señal muy rápida', 0), ('usa nervios', 0), ('usa la sangre', 1), ('efecto que dura más', 1)], 'Se complementan.'),
 ORD('[[etapas]] Ordená el control de la glucosa después de almorzar.', ['Sube la glucosa en sangre', 'El páncreas libera insulina', 'Las células toman glucosa', 'La glucosa baja', 'Disminuye la insulina'], 'Se autorregula.'),
 Q('numeric', '[[graficar:0,90;30,135;60,120;90,100|minutos|glucosa (mg/dl)]] Según los datos, ¿cuántos mg/dl subió la glucosa entre el minuto 0 y el 30?', {}, {'acepta': ['45']}, '135 − 90 = 45.'),
 MC('Una persona lleva muchas horas sin comer. ¿Qué hormona ayuda a que no baje demasiado su glucosa?', ['El glucagón', 'La insulina', 'La melatonina'], 'El glucagón', 'Hace que el hígado libere glucosa.', 'analizar')],
'4': [
 CLA('[[experimento]] Se estudia si dormir más cambia la velocidad de reacción. Ubicá cada elemento.', ['Cambia', 'Se mide', 'Queda igual'], [('Horas de sueño', 0), ('Tiempo de reacción', 1), ('La misma prueba', 2), ('La hora en que se prueba', 2)], 'Se cambia solo el sueño.'),
 UNI('[[causas]] Uní cada mensajero o ritmo con su efecto.', [('adrenalina', 'acelera el pulso en segundos'), ('melatonina', 'favorece el sueño'), ('luz de la mañana', 'ayuda a despertarse'), ('pantalla de noche', 'puede atrasar el sueño')], 'Cada uno actúa sobre el equilibrio.', 'analizar'),
 MS('¿Qué respuestas son parte de la alarma del cuerpo?', ['Respirar más rápido.', 'Tensar los músculos.', 'Quedarse dormido profundo.', 'Acelerar la digestión.'], ['Respirar más rápido.', 'Tensar los músculos.'], 'Prepara para actuar.', 'analizar'),
 KWIA('Un video promete que una pastilla natural borra el estrés para siempre. Explicá dos motivos para desconfiar.', 'El estrés es una respuesta normal que no se puede borrar, y una promesa total sin estudios ni profesional no es confiable.', 'Se valora que nombre que es normal y que faltan pruebas o fuente.', 'error')],
'5': [
 escape(MC('Relámpago. ¿Qué órganos forman el sistema nervioso central?', ['Encéfalo y médula', 'Nervios y músculos', 'Páncreas y tiroides'], 'Encéfalo y médula', 'El centro de mando.')),
 MEM('Relámpago. Uní cada mensaje del cuerpo con su origen.', [('insulina', 'páncreas'), ('adrenalina', 'suprarrenales'), ('impulso', 'neurona'), ('reflejo', 'médula')], 'Orígenes de la señal.'),
 sopa(['NEURONA', 'AXON', 'MEDULA', 'HORMONA', 'INSULINA', 'REFLEJO'], 'Encontrá seis palabras de la misión.', 'Coordinación.'),
 TF('Relámpago. En una sinapsis química las dos neuronas están pegadas.', 'Falso', 'Hay un espacio.', 'error')]}

EX4 = [
 [1, MC('Un daño deja sin mielina a varios axones. ¿Qué es esperable en los mensajes?', ['Que viajen más lento o fallen.', 'Que viajen mucho más rápido.', 'Que no cambie absolutamente nada.'], 'Que viajen más lento o fallen.', 'La mielina acelera la conducción.', 'analizar')],
 [1, ORD('Ordená el paso del mensaje dentro de una neurona.', ['Dendritas', 'Cuerpo celular', 'Axón', 'Terminales'], 'Un solo sentido.')],
 [1, FB('En la sinapsis, la neurona libera sustancias que cruzan el espacio y se llaman ___.', ['neurotransmisores'], 'Mensajeros químicos.')],
 [2, MC('Después de un golpe, a Tobi le cuesta mantener el equilibrio al caminar. ¿Qué zona del encéfalo está más relacionada?', ['Cerebelo', 'Tiroides', 'Vejiga'], 'Cerebelo', 'Coordina y equilibra.', 'analizar')],
 [2, CLA('Clasificá cada neurona por lo que hace.', ['Sensitiva', 'Motora'], [('avisa que el piso está frío', 0), ('ordena levantar el pie', 1), ('lleva el sabor de la comida', 0), ('hace cerrar la mano', 1)], 'Traer o llevar.')],
 [2, TF('En un reflejo de retirada, la respuesta se organiza en la médula antes de sentir el dolor.', 'Verdadero', 'Gana tiempo.')],
 [3, MC('El médico pide un análisis de glucosa en ayunas. ¿Por qué importa el ayuno?', ['Porque el nivel cambia después de comer.', 'Porque la sangre deja de circular.', 'Porque las hormonas desaparecen.'], 'Porque el nivel cambia después de comer.', 'Hay que comparar en la misma condición.', 'analizar')],
 [3, UNI('Uní cada glándula con lo que regula.', [('tiroides', 'ritmo del metabolismo'), ('páncreas', 'glucosa en sangre'), ('suprarrenales', 'respuesta de alerta')], 'Cada una tiene su tarea.')],
 [3, TF('Una hormona provoca respuesta solo en las células que tienen receptor para ella.', 'Verdadero', 'El receptor la reconoce.')],
 [4, MC('Antes de rendir, Ana siente el corazón acelerado y las manos tensas. ¿Qué está ocurriendo?', ['Una respuesta de estrés que la prepara.', 'Una falla que no tiene explicación.', 'La digestión trabajando al máximo.'], 'Una respuesta de estrés que la prepara.', 'Nervios y hormonas activan.', 'analizar')],
 [4, FB('El ciclo de sueño y vigilia de unas 24 horas se llama ritmo ___.', ['circadiano'], 'Se ajusta con la luz.')],
 [4, TF('Si el malestar por estrés se mantiene muchos días, conviene hablar con alguien de confianza o un profesional.', 'Verdadero', 'Pedir ayuda es parte del cuidado.')]]

CAR4 = {
'1': car(['¿Qué recorrido hace un mensaje dentro de una neurona y cómo pasa a la siguiente?', 'Dibujá dos neuronas, marcá la sinapsis y rotulá las partes de cada una.', 'Una fibra con mielina conduce a unos 80 metros por segundo y otra sin mielina a 1 metro por segundo. Compará cuánto tardan en recorrer 2 metros y explicá qué relación tiene con la mielina.', 'Con muy pocas horas de sueño, Valen tarda más en atajar una regla que cae. Explicá qué muestra la prueba y cómo la harías para comparar de forma justa.'],
   ['Entra por las dendritas, pasa por el cuerpo y el axón, y en la sinapsis sigue como señal química.', 'Dendritas, cuerpo, axón y terminales en cada una, con un espacio entre el terminal y la otra neurona.', 'La primera tarda 0,025 segundos y la segunda 2 segundos; la mielina hace que el impulso avance mucho más rápido.', 'Sugiere que el sueño afecta la reacción; hay que repetir varias veces, con la misma persona y hora, cambiando solo las horas dormidas.']),
'2': car(['¿Qué partes forman el sistema nervioso central y el periférico?', 'Armá el esquema de un arco reflejo con un ejemplo de tu vida y rotulá cada paso.', 'Al pisar algo filoso levantás el pie y después te duele. Explicá qué recorrido siguió cada aviso y por qué conviene que la respuesta llegue antes.', 'Ante un perro que ladra de golpe, a Lola se le acelera el pulso; al rato se calma. Compará qué rama del sistema autónomo actúa en cada momento y justificá.'],
   ['Central: encéfalo y médula. Periférico: nervios sensitivos y motores que llegan a todo el cuerpo.', 'Receptor, neurona sensitiva, médula, neurona motora y músculo, con un ejemplo coherente.', 'La médula ordena levantar el pie enseguida y otra señal sube al cerebro, donde se siente el dolor; así se limita el daño.', 'Primero actúa la simpática, que prepara para una exigencia; después la parasimpática, que devuelve el reposo y baja el pulso.']),
'3': car(['¿Qué es una hormona y cómo llega a las células sobre las que actúa?', 'Hacé una tabla con tres glándulas, las hormonas que liberan y lo que regulan.', 'La glucosa de Sol pasa de 90 a 135 media hora después de merendar y a las dos horas está en 92. Explicá qué muestran esos datos sobre el trabajo de la insulina.', 'Para escapar de un peligro y para crecer, el cuerpo usa vías distintas. Compará el papel del sistema nervioso y del endocrino en cada caso y justificá.'],
   ['Es un mensajero químico que viaja por la sangre y actúa en las células que tienen su receptor.', 'Ejemplo: tiroides y ritmo del metabolismo; páncreas, insulina y glucosa; suprarrenales, adrenalina y alerta.', 'Muestran una subida normal tras comer y una vuelta cerca del inicio, porque la insulina hizo que las células tomaran glucosa.', 'Para escapar actúan los nervios, rápidos y dirigidos; para crecer, hormonas como la del crecimiento, lentas y sostenidas en el tiempo.']),
'4': car(['¿Qué cambios produce en el cuerpo la respuesta de estrés?', 'Anotá durante tres días a qué hora te dormís, a qué hora te levantás y cómo te sentís.', 'Nico usa el celular en la cama hasta tarde y le cuesta levantarse para ir a la escuela. Explicá qué relación hay entre la luz, su reloj interno y lo que le pasa.', 'Dos personas rinden la misma prueba: una durmió bien y otra estudió toda la noche. Compará qué ventajas y qué riesgos tiene cada decisión y justificá cuál elegirías.'],
   ['Suben el pulso y la respiración, se tensan los músculos, aumenta la alerta y se frena la digestión.', 'Un registro de tres días con horarios y una nota sobre el cansancio o la atención.', 'La luz de la pantalla a la noche atrasa el reloj y demora el sueño; duerme menos y le cuesta despertar.', 'Dormir ayuda a recordar y atender; trasnochar suma minutos de repaso pero baja la atención y la memoria, por eso conviene dormir.'])}

guardar('contenido/naturales-2/mision-3/mision-3.json', L3, ajustes=ajustes(ACT3, EX3, CAR3, 'Nivel jefe: respiración, circulación y excreción'))
guardar('contenido/naturales-2/mision-4/mision-4.json', L4, ajustes=ajustes(ACT4, EX4, CAR4, 'Nivel jefe: sistema nervioso y endocrino'))
