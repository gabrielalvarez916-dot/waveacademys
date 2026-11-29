# Ciencias Naturales Integradas I · Misiones 7 y 8: lección (ejemplo y práctica por pantalla), actividades, generales, examen y carpeta.
# Las clases animadas NO se tocan.
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from armar import *
from lengua1_1_2 import MC, TF, ORD, UNI, CLA, TAP, MS, SA, KW, FB, ODD
RAIZ = os.path.join(os.path.dirname(__file__), '..', '..', '..')
def NUM(p, v, e, n='aplicar'): return {"t": "numeric", "p": p, "o": {}, "r": {"acepta": [v]}, "e": e, "n": n}
def LIN(p, seg, tocar, e, n='analizar'): return {"t": "tap_text", "p": p, "o": {"segmentos": seg, "modo": "lineas"}, "r": {"tocar": tocar}, "e": e, "n": n}

# ===================== MISIÓN 7 · Relaciones entre los seres vivos =====================
L7 = {
 '1': {'temas': [
  T('Competir por lo que escasea',
    m('marcar', rotulo='Situaciones', items=[
      {'nombre': 'Un verano sin lluvias', 'texto': '{{Dos ciervos machos pelean por una zona con agua.|Competencia <b>intraespecífica</b>: son de la misma especie.}} {{Los árboles jóvenes y los arbustos crecen apretados buscando luz.|Competencia <b>interespecífica</b>: son especies distintas.}} {{Un halcón atrapa una paloma.|<b>No es competencia</b>: uno se come al otro.}}', 'cierre': 'Hay competencia cuando varios necesitan un mismo recurso que no alcanza.'}]),
    m('clasificar_x', consigna='¿La competencia es entre individuos de la misma especie o de especies distintas?', cajas=['Misma especie', 'Especies distintas'], cuantos=6, items=[
      ['Dos gatos se disputan un refugio', 0], ['Dos girasoles vecinos se hacen sombra', 0], ['Dos pingüinos pelean por un lugar para anidar', 0], ['Una hiena y un león quieren la misma comida', 1], ['Un yuyo y una planta de trigo toman la misma agua', 1], ['Palomas y gorriones buscan las mismas migas', 1]]),
    ('Competencia', 'Es la relación que aparece cuando dos o más seres vivos necesitan un mismo recurso que no alcanza para todos.'),
    'Lo que se disputa puede ser comida, agua, luz, espacio, refugio o una pareja. Los participantes salen perjudicados de alguna manera, porque gastan energía o consiguen menos de lo que necesitan. Cuando el recurso sobra, la disputa se vuelve mucho más débil.',
    ['Recurso limitado.', 'Todos pagan algún costo.']),
  T('Cazar y no ser cazado',
    m('capas', items=[
      {'nombre': 'Una escena de caza', 'texto': 'Un {{zorro|depredador|Es quien <b>caza y come</b>.}} se acerca a una {{liebre|presa|Es quien <b>es comida</b>.}} que {{se confunde con el pasto seco|camuflaje|Pasar desapercibida es una <b>defensa</b>.}}, pero él la localiza con {{su olfato muy sensible|herramienta de caza|Detectar mejor es una <b>ventaja del cazador</b>.}}.', 'cierre': 'Presas y depredadores tienen rasgos que influyen en el resultado.'}]),
    m('unir_x', consigna='Uní cada rasgo con la ventaja que da.', items=[
      {'pares': [['Color parecido al fondo', 'pasar sin ser visto'], ['Vivir en grupo grande', 'detectar antes el peligro'], ['Garras curvas', 'sujetar lo que se caza'], ['Veneno en la piel', 'hacer que no convenga comerlo']]}]),
    ('Depredación', 'Es la relación en la que un animal caza a otro, lo mata y se alimenta de él para vivir.'),
    'El que caza recibe el nombre de depredador y el que es cazado se llama presa. A lo largo de muchas generaciones sobreviven más las presas que mejor se defienden y los cazadores que mejor atrapan, así que ambos grupos van cambiando juntos.',
    ['Uno gana y el otro muere.', 'Los rasgos se heredan.']),
  T('Poblaciones que suben y bajan',
    m('grafico', items=[
      {'nombre': 'Liebres y zorros', 'x': 'año', 'y': 'cantidad de animales', 'series': [{'n': 'liebres', 'pts': [[1, 40], [2, 70], [3, 90], [4, 60], [5, 35]]}, {'n': 'zorros', 'pts': [[1, 10], [2, 14], [3, 25], [4, 32], [5, 18]]}], 'marcas': [], 'cierre': 'Cuando abundan las liebres, después crecen los zorros; más tarde las liebres disminuyen y también ellos.'}]),
    m('grafico_x', items=[
      {'nombre': 'Insectos y pájaros', 'x': 'año', 'y': 'cantidad de animales', 'series': [{'n': 'insectos', 'pts': [[1, 50], [2, 80], [3, 100], [4, 65], [5, 45]]}, {'n': 'pájaros', 'pts': [[1, 12], [2, 18], [3, 30], [4, 36], [5, 22]]}], 'marcas': [], 'cierre': 'Las dos poblaciones se influyen.'}]),
    ('Regulación de las poblaciones', 'Es el control que ejercen las relaciones entre especies sobre la cantidad de individuos que puede haber en un lugar.'),
    'Si hay muchas presas, los cazadores tienen alimento y pueden criar más. Al haber más cazadores, las presas disminuyen, y luego a los depredadores les falta comida. La competencia también pone un límite, porque el alimento y el espacio no son infinitos.',
    ['Suben y bajan relacionadas.', 'El cambio no es instantáneo.'])],
  'recuerda': [
    R('Intraespecífica', 'Es la competencia que se produce entre individuos que pertenecen a la misma especie.', 'dos ciervos machos'),
    R('Interespecífica', 'Es la competencia que se produce entre individuos de especies que son distintas.', 'hiena y león'),
    R('Presa', 'Es el animal que resulta cazado y comido por otro en una relación de depredación.', 'una liebre del campo'),
    R('Camuflaje', 'Es el parecido con el ambiente que ayuda a un animal a pasar inadvertido.', 'un insecto hoja')]},
 '2': {'temas': [
  T('Vivir en relación estrecha',
    m('transformar', rotulo='Una sociedad', items=[
      {'nombre': 'La abeja y la flor', 'antes': 'Una abeja se posa en una flor abierta.', 'pasos': [
        {'v': 'La abeja toma {{néctar}}.', 'txt': 'Consigue alimento.'},
        {'v': 'Se le pega {{polen}} en el cuerpo.', 'txt': 'Lo lleva sin proponérselo.'},
        {'v': 'En otra flor deja polen y ocurre la {{polinización}}.', 'txt': 'La planta puede formar semillas.'}], 'cierre': 'Las dos especies salen ganando.'}]),
    m('elegir_x', consigna='Elegí qué gana cada especie.', items=[
      {'cons': 'Un ave come los frutos de un arbusto y después deja las semillas lejos con sus heces.', 'ops': ['El ave se alimenta y el arbusto dispersa sus semillas', 'Solo gana el ave y el arbusto muere', 'Ninguna de las dos recibe nada'], 'ayuda': 'Pensá qué pasa con las semillas.'},
      {'cons': 'En un liquen viven juntos un hongo y un alga.', 'ops': ['El alga fabrica alimento y el hongo le da protección', 'El hongo fabrica alimento con luz y el alga lo mata', 'Los dos son animales que cazan'], 'ayuda': 'Solo uno hace fotosíntesis.'}]),
    ('Simbiosis', 'Es una asociación cercana y prolongada entre individuos de especies distintas que viven en contacto o muy relacionados.'),
    'En biología el término no significa siempre ayuda: describe lo estrecho del vínculo. Según cómo le vaya a cada participante, la asociación puede beneficiar a los dos, favorecer a uno sin cambiar nada para el otro, o dañar a uno de ellos.',
    ['Especies distintas.', 'El resultado puede variar.']),
  T('Comensalismo',
    m('oracion', items=[
      {'nombre': 'La rémora', 'partes': [['La rémora se adhiere a un tiburón.', 'Vínculo', 'Se traslada <b>pegada a él</b>.'], ['Aprovecha restos de la comida y viaja sin esfuerzo.', 'Beneficio', 'Una de las dos especies <b>gana</b>.'], ['El tiburón sigue prácticamente igual.', 'Sin efecto', 'La otra <b>no gana ni pierde</b> de forma importante.']], 'cierre': 'Un beneficio y un efecto nulo indican comensalismo.'}]),
    m('marcar_x', consigna='Tocá los ejemplos de comensalismo.', items=[
      {'cons': 'Revisá cada pareja.', 'texto': '[[garza bueyera junto a una vaca|1]] [[abeja y flor|0]] [[orquídea apoyada en un árbol|1]] [[garrapata en un perro|0]] [[puma y guanaco|0]]'},
      {'cons': 'Revisá estas otras parejas.', 'texto': '[[rémora y tiburón|1]] [[tenia y persona|0]] [[ave que anida en un árbol sin dañarlo|1]] [[hongo y alga del liquen|0]] [[piojo y niño|0]]'}]),
    ('Comensalismo', 'Es la relación en la que una especie obtiene un beneficio mientras la otra no resulta favorecida ni perjudicada.'),
    'La especie que gana puede conseguir comida, transporte o un sitio donde apoyarse. A veces es difícil comprobar que a la otra no le pase nada, y por eso algunos casos se siguen estudiando. Una garza que sigue al ganado come los insectos que este espanta al caminar.',
    ['Una gana.', 'La otra queda igual.']),
  T('Quién gana y quién pierde',
    m('esquema', items=[
      {'nombre': 'Tres resultados', 'cols': ['Relación', 'Especie A', 'Especie B'], 'filas': [['Mutualismo', 'gana', 'gana'], ['Comensalismo', 'gana', 'sin efecto'], ['Parasitismo', 'gana', 'pierde']], 'inicio': 'Para clasificar, miramos <b>qué le pasa a cada una</b>.', 'cierre': 'Los signos de cada lado definen la relación.'}]),
    m('completar_x', consigna='Completá con la relación que corresponde.', items=[
      {'texto': 'Si ambas especies ganan, hay [[mutualismo/comensalismo/parasitismo]]. Si una gana y la otra pierde mientras la alberga, hay [[parasitismo/mutualismo/comensalismo]].'},
      {'texto': 'Un pez payaso y una anémona se protegen entre sí: es [[mutualismo/parasitismo/competencia]]. Un liquen que usa la corteza de un árbol solo como apoyo, sin dañarlo, tiene con el árbol una relación de [[comensalismo/parasitismo]].'}]),
    ('Balance de una relación', 'Consiste en anotar para cada una de las especies si el vínculo la beneficia, la perjudica o no la afecta.'),
    'Este análisis evita guiarse por la apariencia. Dos seres que están siempre juntos no necesariamente se ayudan, y una visita muy breve puede ser provechosa para ambos. Primero conviene identificar a los participantes y después preguntar qué obtiene o qué pierde cada uno.',
    ['Mirar a los dos.', 'No guiarse por la apariencia.'])],
  'recuerda': [
    R('Mutualismo', 'Es la relación entre especies distintas en la que los dos participantes resultan beneficiados.', 'abeja y flor'),
    R('Polinización', 'Es el traslado de polen que permite a muchas plantas formar frutos y semillas.', 'de flor a flor'),
    R('Liquen', 'Es la asociación estable formada por un hongo y un organismo que hace fotosíntesis.', 'hongo y alga'),
    R('Epífita', 'Es la planta que crece apoyada sobre otra sin quitarle agua ni alimento.', 'una orquídea del bosque')]},
 '3': {'temas': [
  T('Parásito y hospedador',
    m('capas', items=[
      {'nombre': 'Un caso en casa', 'texto': 'Una {{pulga|parásito|Es quien <b>se alimenta a costa del otro</b>.}} vive sobre un {{gato|hospedador|Es quien la <b>aloja</b>.}}, {{le chupa sangre|beneficio para uno|La pulga consigue <b>alimento</b>.}} y {{le provoca picazón y lastimaduras|daño para el otro|El gato sale <b>perjudicado</b>.}}.', 'cierre': 'Parásito y hospedador reciben efectos opuestos.'}]),
    m('completar_x', consigna='Completá sobre el parasitismo.', items=[
      {'texto': 'El ser vivo que aloja al parásito se llama [[hospedador/depredador/productor]] y resulta [[perjudicado/beneficiado]].'},
      {'texto': 'Al parásito suele convenirle que el hospedador [[siga vivo/muera enseguida]], y en general es [[más pequeño/mucho más grande]] que él.'}]),
    ('Parasitismo', 'Es la relación en la que un ser vivo se alimenta de otro y lo daña, generalmente sin matarlo enseguida.'),
    'Muchos parásitos viven largo tiempo con el mismo hospedador, que les da alimento y a veces refugio. El daño puede ser leve o provocar enfermedades. También existen parásitos entre las plantas y los hongos, como el muérdago, que toma agua y sales del árbol sobre el que crece.',
    ['Uno gana, el otro pierde.', 'Suele durar mucho.']),
  T('Por fuera o por dentro',
    m('esquema', items=[
      {'nombre': 'Dónde viven', 'raiz': 'Parásitos de animales', 'ramas': [
        ['Ectoparásitos', ['pulga', 'garrapata', 'piojo'], 'Viven <b>sobre la superficie</b> del cuerpo.'],
        ['Endoparásitos', ['tenia', 'lombriz intestinal'], 'Viven <b>en el interior</b> del cuerpo.']], 'cierre': 'La ubicación sirve para clasificarlos.'}]),
    m('clasificar_x', consigna='¿Es un ectoparásito o un endoparásito?', cajas=['Ectoparásito', 'Endoparásito'], cuantos=6, items=[
      ['Piojo en el pelo', 0], ['Garrapata en la oreja de un perro', 0], ['Pulga en el lomo de un gato', 0], ['Tenia en el intestino', 1], ['Lombriz intestinal', 1], ['Parásito microscópico dentro de la sangre', 1]]),
    ('Ectoparásito y endoparásito', 'El primero vive sobre el exterior del cuerpo de su hospedador y el segundo se instala en su interior.'),
    'Los que están afuera a menudo se pueden ver y tienen patas o estructuras para sujetarse al pelo o a la piel. Los que viven adentro no siempre se notan, y suelen detectarse por síntomas o por análisis indicados por profesionales de la salud.',
    ['Afuera: ecto.', 'Adentro: endo.']),
  T('Prevenir y no confundir',
    m('marcar', rotulo='Hábitos', items=[
      {'nombre': 'La rutina de Bruno', 'texto': '{{Se lava las manos antes de comer.|<b>Ayuda</b>: evita llevarse huevos de parásitos a la boca.}} {{Toma agua segura y come carne bien cocida.|<b>Ayuda</b>: corta vías de contagio.}} {{Lleva a su perra al control veterinario.|<b>Ayuda</b>: allí indican cómo desparasitarla.}} {{Le da un remedio que le sobró a un vecino.|<b>Error</b>: la medicación la debe indicar un profesional.}}', 'cierre': 'La higiene y la consulta profesional previenen muchas parasitosis.'}]),
    m('elegir_x', consigna='Elegí si el caso es de parasitismo o de depredación y por qué.', items=[
      {'cons': 'Un mosquito pica a una persona, toma un poco de sangre y se va.', 'ops': ['Se parece al parasitismo: saca alimento y no la mata para comerla', 'Es depredación: se la come entera', 'Es mutualismo: los dos ganan'], 'ayuda': 'Fijate si mata para comer.'},
      {'cons': 'Una lechuza atrapa un ratón y lo come.', 'ops': ['Es depredación: lo mata para alimentarse', 'Es parasitismo: vive meses sobre él', 'Es comensalismo: el ratón no se afecta'], 'ayuda': 'El ratón muere.'}]),
    ('Prevención de parásitos', 'Es el conjunto de cuidados que reducen la posibilidad de que un parásito llegue a una persona o a un animal.'),
    'Un depredador mata rápido a su presa, mientras que un parásito suele aprovechar a su hospedador durante bastante tiempo. En las casas ayudan el lavado de manos, el agua segura, la buena cocción, la limpieza y los controles. Ante la duda hay que consultar y nunca automedicarse.',
    ['Higiene y agua segura.', 'Consultar antes de medicar.'])],
  'recuerda': [
    R('Hospedador', 'Es el ser vivo que aloja al parásito y que resulta perjudicado por él.', 'un gato con pulgas'),
    R('Ectoparásito', 'Es el parásito que vive sobre la parte externa del cuerpo de otro ser.', 'una garrapata del campo'),
    R('Endoparásito', 'Es el parásito que vive instalado en el interior del cuerpo de su hospedador.', 'una tenia intestinal'),
    R('Desparasitación', 'Es el tratamiento que elimina parásitos y que debe indicar un profesional de la salud.', 'control del veterinario')]},
 '4': {'temas': [
  T('Una especie, muchas relaciones',
    m('esquema', items=[
      {'nombre': 'La vida de una liebre', 'raiz': 'Una liebre', 'ramas': [
        ['Compite', ['con otros herbívoros por los pastos'], 'Todos quieren el <b>mismo alimento</b>.'],
        ['Es presa', ['de zorros y aves rapaces'], 'Alimenta a sus <b>depredadores</b>.'],
        ['Es hospedador', ['de pulgas y lombrices'], 'Aloja <b>parásitos</b>.'],
        ['Come', ['pastos y brotes'], 'Influye en la <b>vegetación</b>.']], 'cierre': 'Todas sus relaciones ocurren al mismo tiempo.'}]),
    m('unir_x', consigna='Uní cada hecho de la vida de un guanaco con la relación que muestra.', items=[
      {'pares': [['Un puma lo caza', 'depredación'], ['Pelea con otro guanaco por su territorio', 'competencia'], ['Tiene garrapatas', 'parasitismo'], ['Un ave come insectos que él espanta', 'comensalismo']]}]),
    ('Red de interacciones', 'Es el conjunto entrelazado de relaciones que conectan entre sí a las distintas especies que comparten un ambiente.'),
    'Como cada especie participa en varios vínculos, lo que le ocurre a una puede alcanzar a otras que parecen no tener nada que ver. Para estudiar un ambiente no basta con hacer una lista de habitantes: también hay que averiguar cómo se relacionan.',
    ['Varios vínculos a la vez.', 'Los efectos se propagan.']),
  T('La red trófica',
    m('red_trofica', red='pastizal'),
    m('red_trofica_x', red='monte', que='quitar'),
    ('Red trófica', 'Es el diagrama de las cadenas alimentarias conectadas que muestra quién come a quién dentro de un ecosistema.'),
    'En el dibujo, cada flecha sale del organismo que sirve de alimento y apunta hacia el que lo come, porque indica hacia dónde pasa la energía. Si una especie desaparece, se interrumpen varios caminos a la vez y los demás habitantes pueden aumentar o disminuir.',
    ['La flecha va al que come.', 'Hay varios caminos.']),
  T('Efectos en cadena',
    m('transformar', rotulo='Consecuencias', items=[
      {'nombre': 'Un ambiente sin cazadores', 'antes': 'En una isla desaparecen los depredadores de los herbívoros.', 'pasos': [
        {'v': 'Los herbívoros {{aumentan}} mucho.', 'txt': 'Ya casi nadie los caza.'},
        {'v': 'La vegetación se {{reduce}}.', 'txt': 'La comen más rápido de lo que crece.'},
        {'v': 'Otros animales que usaban esas plantas {{se perjudican}}.', 'txt': 'Pierden comida y refugio.'}, {'v': 'Al final, los propios herbívoros pueden {{disminuir}}.', 'txt': 'Les falta alimento.'}], 'cierre': 'Un solo cambio puede recorrer todo el ecosistema.'}]),
    m('ordenar_x', consigna='Ordená lo que puede pasar si una enfermedad elimina a las ranas de una laguna.', items=[
      {'lista': ['Las ranas disminuyen mucho', 'Los insectos que ellas comían aumentan', 'Las plantas que comen esos insectos reciben más daño', 'Otros animales que usan esas plantas se ven afectados']}]),
    ('Equilibrio de un ecosistema', 'Es la situación en que las poblaciones varían dentro de ciertos límites sin que el conjunto cambie de manera brusca.'),
    'No significa que todo permanezca quieto, porque las cantidades suben y bajan. La llegada de una especie invasora o la pérdida de una especie clave, de la que dependen muchas otras, puede romper esos límites. Por eso se busca proteger las relaciones y no solo a algunos animales.',
    ['Hay cambios, pero con límites.', 'Cuidar los vínculos.'])],
  'recuerda': [
    R('Cadena alimentaria', 'Es la secuencia en la que cada organismo sirve de alimento al que le sigue.', 'pasto, liebre, zorro'),
    R('Eslabón', 'Es cada uno de los organismos que ocupan un lugar dentro de una cadena.', 'la liebre del medio'),
    R('Especie clave', 'Es aquella de la que dependen muchas otras y cuya falta cambia todo el ambiente.', 'un gran depredador'),
    R('Especie invasora', 'Es la que llega de otro lugar, se multiplica y altera las relaciones del ambiente.', 'compite con las nativas')]},
}

A7 = {
 '1': [
  UNI('Uní cada escena con la relación que muestra.', [('Dos teros se disputan el mismo nido', 'competencia dentro de una especie'), ('Un cardo y un pasto buscan la misma agua', 'competencia entre especies'), ('Un gavilán atrapa una lagartija', 'depredación')], 'Fijate si hay disputa o caza.'),
  MC('Nico dice que un yaguareté y un yacaré que quieren pescar los mismos peces están en una relación de depredación entre ellos. ¿Cómo se corrige?', ['Es competencia: los dos buscan el mismo recurso', 'Es mutualismo: los dos comen peces', 'No hay relación porque son especies distintas'], 'Es competencia: los dos buscan el mismo recurso', 'Ninguno caza al otro en esta escena.', 'error'),
  ORD('Ordená el ciclo que puede ocurrir entre una presa y su depredador.', ['Aumentan las presas', 'Aumentan los depredadores porque tienen comida', 'Disminuyen las presas', 'Disminuyen los depredadores por falta de comida'], 'La respuesta llega con atraso.', 'analizar'),
  KW('Una rana es verde como las hojas donde descansa. Explicá qué ventaja le da frente a un depredador.', 'Nombrá el rasgo o decí qué consigue.', [['camufl', 'confunde', 'parec', 'esconde'], ['ve', 'vea', 'encuentr', 'detect', 'caz', 'descubr']], 2, 'El camuflaje hace que sea difícil verla.', 'analizar')],
 '2': [
  CLA('Analizá qué le pasa a cada participante y ubicá el caso.', ['Mutualismo', 'Comensalismo'], [('La hormiga recibe refugio de una acacia y la defiende', 'Mutualismo'), ('Un cangrejo ermitaño usa un caparazón vacío dejado por un caracol', 'Comensalismo'), ('Un colibrí toma néctar y poliniza la flor', 'Mutualismo'), ('Un helecho se apoya en un tronco sin dañar al árbol', 'Comensalismo')], 'Preguntá si ganan los dos.'),
  MC('Un ave limpia de garrapatas a un animal grande: el ave come y el otro queda más sano. ¿Qué relación hay entre el ave y el animal grande?', ['Mutualismo', 'Comensalismo', 'Parasitismo'], 'Mutualismo', 'Ganan los dos.', 'aplicar'),
  FB('Una especie viaja sobre otra que no gana ni pierde nada: esa relación se llama ___.', [['comensalismo']], 'Solo una se beneficia.', 'aplicar'),
  MS('Elegí las DOS afirmaciones correctas sobre un liquen.', ['El hongo brinda protección', 'El alga hace fotosíntesis', 'El alga caza al hongo', 'El hongo no recibe nada de la asociación'], ['El hongo brinda protección', 'El alga hace fotosíntesis'], 'Los dos aportan.', 'analizar')],
 '3': [
  CLA('Pensá si cada caso es parasitismo o depredación.', ['Parasitismo', 'Depredación'], [('Un piojo vive semanas en una cabeza', 'Parasitismo'), ('Un puma mata y come un guanaco', 'Depredación'), ('Una tenia vive en un intestino', 'Parasitismo'), ('Un sapo se traga un grillo', 'Depredación')], 'Mirá si mata enseguida.'),
  LIN('Un afiche sobre parásitos tiene dos errores. Tocalos.', ['La garrapata es un ectoparásito.', 'La tenia vive sobre el pelo de los perros.', 'El hospedador resulta perjudicado.', 'Si el perro tiene parásitos, sirve cualquier remedio que haya en casa.'], [1, 3], 'La tenia vive adentro y la medicación la indica un profesional.'),
  UNI('Uní cada parásito con su clasificación o su dato.', [('Pulga', 'vive sobre la piel o el pelo'), ('Lombriz intestinal', 'vive dentro del cuerpo'), ('Muérdago', 'toma agua y sales de un árbol')], 'Pensá dónde está y qué saca.', 'aplicar'),
  KW('¿Por qué a un parásito en general no le conviene matar rápido a su hospedador? Explicá.', 'Relacioná al hospedador con lo que el parásito necesita.', [['alimento', 'comida', 'comer', 'vivir', 'refugio', 'nutri']], 1, 'Porque de él obtiene alimento y refugio.', 'analizar')],
 '4': [
  ORD('Ordená esta cadena alimentaria desde el productor.', ['Pasto', 'Langosta', 'Sapo', 'Culebra'], 'La energía va hacia el que come.'),
  MC('En una cadena «algas, caracoles, peces, garzas» desaparecen los peces. ¿Qué es más probable en un primer momento?', ['Aumentan los caracoles y a las garzas les falta alimento', 'Aumentan las garzas y desaparecen los caracoles', 'No cambia ninguna población'], 'Aumentan los caracoles y a las garzas les falta alimento', 'Mirá quién comía y quién era comido.', 'analizar'),
  CLA('¿Cada cambio ayuda a mantener el equilibrio o puede romperlo?', ['Ayuda a mantenerlo', 'Puede romperlo'], [('Conservar a los depredadores nativos', 'Ayuda a mantenerlo'), ('Soltar una especie traída de lejos', 'Puede romperlo'), ('Proteger las plantas del lugar', 'Ayuda a mantenerlo'), ('Eliminar una especie clave', 'Puede romperlo')], 'Pensá en las relaciones.', 'analizar'),
  FB('El diagrama que une varias cadenas alimentarias de un ambiente se llama red ___.', [['trófica', 'trofica', 'alimentaria']], 'Es la red de quién come a quién.', 'aplicar')],
 '5': [
  ODD('Tres ejemplos son parásitos y uno no. ¿Cuál es el intruso?', ['La abeja que poliniza', 'La garrapata', 'La tenia', 'El piojo'], 'La abeja que poliniza', 'Ella y la flor ganan.', 'analizar'),
  UNI('Repaso: uní los efectos con la relación (se nombran en el orden de los participantes).', [('gana y gana', 'mutualismo'), ('gana y queda igual', 'comensalismo'), ('gana y pierde, conviviendo', 'parasitismo'), ('pierden los dos al disputar un recurso', 'competencia')], 'Compará efectos.'),
  CLA('¿En cada caso se perjudica alguno de los participantes?', ['Sí', 'No'], [('Una pulga y un perro', 'Sí'), ('Una abeja y una flor', 'No'), ('Un zorro y un ratón que caza', 'Sí'), ('Una orquídea y el árbol que la sostiene', 'No')], 'Mirá a los dos.', 'analizar'),
  TF('Dos especies que viven juntas siempre se benefician las dos.', 'Falso', 'Puede haber parasitismo o comensalismo.', 'analizar')],
}

E7 = [
 [1, MC('Dos zorros pelean por la misma madriguera. ¿Qué relación es?', ['Competencia dentro de la especie', 'Competencia entre especies', 'Depredación'], 'Competencia dentro de la especie', 'Misma especie y mismo recurso.')],
 [1, FB('Cuando un animal caza, mata y come a otro, el que es comido recibe el nombre de ___.', [['presa']], 'El que caza es el depredador.')],
 [1, TF('Si las presas se vuelven muy escasas, con el tiempo los depredadores pueden disminuir.', 'Verdadero', 'Les falta alimento.', 'analizar')],
 [2, UNI('Uní cada pareja con su relación.', [('Abeja y flor', 'mutualismo'), ('Rémora y tiburón', 'comensalismo'), ('Pulga y gato', 'parasitismo')], 'Mirá quién gana.')],
 [2, MC('Un ave anida en un árbol y el árbol no se beneficia ni se daña. ¿Qué relación es?', ['Comensalismo', 'Mutualismo', 'Depredación'], 'Comensalismo', 'Una gana y la otra queda igual.')],
 [2, MS('Elegí los DOS ejemplos de mutualismo.', ['Hormigas que defienden a la acacia que las refugia', 'Hongo y alga de un liquen', 'Garrapata y vaca', 'Puma y guanaco'], ['Hormigas que defienden a la acacia que las refugia', 'Hongo y alga de un liquen'], 'Ganan ambos.')],
 [3, MC('Un gusano vive en el intestino de un animal y le quita nutrientes. ¿Qué es?', ['Un endoparásito', 'Un ectoparásito', 'Un depredador'], 'Un endoparásito', 'Vive adentro y lo perjudica.')],
 [3, CLA('Clasificá cada parásito según dónde vive.', ['Fuera del cuerpo', 'Dentro del cuerpo'], [('Garrapata', 'Fuera del cuerpo'), ('Tenia', 'Dentro del cuerpo'), ('Piojo', 'Fuera del cuerpo'), ('Lombriz intestinal', 'Dentro del cuerpo')], 'Ecto es afuera y endo es adentro.', 'analizar')],
 [3, KW('Nombrá una medida que ayude a prevenir parásitos intestinales y decí qué evita.', 'Escribí un hábito y relacionalo con el contagio.', [['lav', 'agua', 'cocin', 'coc', 'higiene', 'limpi'], ['evit', 'contag', 'parasit', 'parásit', 'huevo', 'entr']], 2, 'Por ejemplo, lavarse las manos evita ingerir huevos.', 'analizar')],
 [4, ORD('Ordená esta cadena desde donde entra la energía.', ['Algarrobo', 'Oruga', 'Hornero', 'Gato montés'], 'Empieza el productor.')],
 [4, MC('En un ambiente desaparecen las aves que comían orugas. ¿Qué es más probable al principio?', ['Aumentan las orugas y las plantas reciben más daño', 'Disminuyen las orugas y crecen más las plantas', 'Las plantas dejan de necesitar luz'], 'Aumentan las orugas y las plantas reciben más daño', 'Faltan sus depredadores.')],
 [4, TF('En una red trófica, la desaparición de una especie puede afectar a otras que no se alimentaban de ella.', 'Verdadero', 'Los efectos se propagan.', 'analizar')],
 [4, FB('Una especie traída de otro lugar que se multiplica y desplaza a las nativas es una especie ___.', [['invasora']], 'Altera el equilibrio.')],
]

# ===================== MISIÓN 8 · Energía, materia y modelos de ecosistemas =====================
L8 = {
 '1': {'temas': [
  T('Los niveles tróficos',
    m('red_trofica', red='laguna'),
    m('red_trofica_x', red='pastizal', que='rol'),
    ('Nivel trófico', 'Es el lugar que ocupa un grupo de organismos según la manera en que consigue su alimento y su energía.'),
    'Los productores fabrican materia orgánica usando la luz. Los consumidores primarios comen productores, los secundarios comen a los primarios y los terciarios se alimentan de otros carnívoros. Los descomponedores actúan sobre los restos de todos los niveles y devuelven nutrientes al ambiente.',
    ['Empieza en los productores.', 'Los descomponedores actúan sobre todos.']),
  T('La regla del diez por ciento',
    m('transformar', rotulo='Energía', items=[
      {'nombre': 'De las plantas al águila', 'antes': 'Los productores de un campo reúnen 20.000 kcal.', 'pasos': [
        {'v': 'Consumidores primarios: {{2.000 kcal}}', 'txt': 'Reciben cerca de la décima parte.'},
        {'v': 'Consumidores secundarios: {{200 kcal}}', 'txt': 'Otra vez la décima parte.'},
        {'v': 'Consumidores terciarios: {{20 kcal}}', 'txt': 'Queda muy poco disponible.'}], 'cierre': 'En cada paso se divide aproximadamente por diez.'}]),
    m('completar_x', consigna='Usá la regla del 10 % para completar.', items=[{'texto': 'Si los productores tienen 30.000 kcal, a los consumidores primarios llegan [[3.000/300/27.000]] y a los secundarios [[300/3.000/30]].'}, {'texto': 'Si a los consumidores primarios llegan 700 kcal, a los secundarios pasan [[70/7/630]] y a los terciarios [[7/70/0,7]].'}]),
    ('Eficiencia ecológica', 'Es la proporción de la energía disponible en un nivel que logra pasar al nivel que se alimenta de él.'),
    'El valor de diez por ciento es un promedio que ayuda a estimar y no una ley exacta. El resto de la energía se gasta en moverse, crecer, mantener el cuerpo y sale como calor, o queda en partes que nadie come. Por eso hay muchas plantas y pocos grandes carnívoros.',
    ['Es un promedio.', 'Arriba queda poca energía.']),
  T('La energía fluye y la materia vuelve',
    m('capas', items=[
      {'nombre': 'Dos recorridos distintos', 'texto': '{{La luz del Sol entra al ecosistema|entrada de energía|La energía <b>llega de afuera</b>.}}, {{pasa de un nivel al siguiente|flujo|Va en <b>un solo sentido</b>.}} y {{se va como calor|salida|Esa parte <b>no se vuelve a usar</b>.}}; en cambio, {{los nutrientes de los restos regresan al suelo|reciclaje|La materia <b>circula</b>.}}.', 'cierre': 'La energía fluye y la materia se recicla.'}]),
    m('clasificar_x', consigna='¿La frase habla de la energía o de la materia de un ecosistema?', cajas=['Energía', 'Materia'], cuantos=6, items=[
      ['Entra todos los días con la luz del Sol', 0], ['Se pierde como calor', 0], ['Recorre los niveles en un solo sentido', 0], ['Se recicla entre seres vivos y ambiente', 1], ['El carbono vuelve al aire al respirar', 1], ['Los minerales de un resto regresan al suelo', 1]]),
    ('Flujo y ciclo', 'El flujo es el paso de energía en una sola dirección y el ciclo es el recorrido repetido que hace la materia.'),
    'Un ecosistema necesita que la luz siga llegando, porque la energía que sale en forma de calor no puede ser reutilizada por las plantas para hacer fotosíntesis. La materia, en cambio, está formada por átomos que pasan una y otra vez por el aire, el agua, el suelo y los cuerpos.',
    ['Energía: un solo sentido.', 'Materia: circula.'])],
  'recuerda': [
    R('Productor', 'Es el organismo que fabrica su alimento y pone energía disponible para los demás.', 'algas de la laguna'),
    R('Consumidor primario', 'Es el animal que se alimenta directamente de los organismos productores de un ambiente.', 'un caracol herbívoro'),
    R('Descomponedor', 'Es el organismo que degrada restos y devuelve nutrientes para que se reutilicen.', 'hongos del suelo'),
    R('Pirámide de energía', 'Es el dibujo de escalones que se angosta porque cada nivel recibe menos energía.', 'base de productores')]},
 '2': {'temas': [
  T('El ciclo del agua',
    m('ciclo', ciclo='agua'),
    m('ciclo_x', ciclo='agua'),
    ('Ciclo biogeoquímico', 'Es el recorrido por el que una sustancia pasa entre los seres vivos y el ambiente una y otra vez.'),
    'En el caso del agua, el calor del Sol impulsa la evaporación. Al enfriarse, el vapor se condensa y forma nubes, que más tarde descargan lluvia o nieve. Los seres vivos también participan, porque toman agua y la devuelven al respirar, al transpirar y al eliminar desechos.',
    ['El Sol impulsa el ciclo.', 'Los seres vivos participan.']),
  T('El ciclo del carbono',
    m('esquema', items=[
      {'nombre': 'Quién mueve el carbono', 'cols': ['Proceso', 'El carbono pasa de…', 'A…'], 'filas': [['Fotosíntesis', 'dióxido de carbono', 'materia orgánica'], ['Respiración', 'materia orgánica', 'dióxido de carbono'], ['Descomposición', 'restos', 'aire y suelo'], ['Combustión', 'combustibles fósiles', 'dióxido de carbono']], 'inicio': 'Seguimos <b>de dónde sale y a dónde va</b> en cada proceso.', 'cierre': 'Solo la fotosíntesis de esta lista saca dióxido de carbono del aire.'}]),
    m('unir_x', consigna='Uní cada situación con el proceso del ciclo del carbono.', items=[
      {'pares': [['Un árbol fabrica azúcar con luz', 'fotosíntesis'], ['Un perro exhala dióxido de carbono', 'respiración'], ['Un hongo degrada una hoja caída', 'descomposición'], ['Un motor quema nafta', 'combustión']]}]),
    ('Ciclo del carbono', 'Es el camino que sigue el carbono entre el aire, los seres vivos, el agua, el suelo y las rocas.'),
    'Los combustibles fósiles, como el petróleo, el carbón y el gas, guardan carbono que quedó enterrado hace millones de años. Cuando se queman, ese material vuelve a la atmósfera en muy poco tiempo, y por eso aumenta la cantidad de gas que contribuye al calentamiento global.',
    ['La fotosíntesis lo incorpora.', 'Quemar fósiles lo libera.']),
  T('Nitrógeno y fósforo',
    m('ciclo', ciclo='nitrogeno'),
    m('ordenar_x', consigna='Ordená el recorrido del fósforo, empezando por las rocas.', items=[
      {'lista': ['El fósforo está en las rocas', 'El desgaste lo libera hacia el suelo', 'Las plantas lo absorben', 'Los animales lo obtienen al comer', 'Los restos lo devuelven al suelo y a los sedimentos']}]),
    ('Nitrógeno y fósforo', 'Son dos elementos que los seres vivos necesitan para crecer y que circulan por caminos bastante distintos entre sí.'),
    'El nitrógeno tiene una enorme reserva en el aire y depende mucho de las bacterias. El fósforo casi no pasa por la atmósfera como gas: su reserva principal está en las rocas y los sedimentos, y por eso su recorrido completo es muy lento.',
    ['Nitrógeno: reserva en el aire.', 'Fósforo: reserva en las rocas.'])],
  'recuerda': [
    R('Evaporación', 'Es el paso del agua líquida a vapor, impulsado principalmente por el calor del Sol.', 'un charco al sol'),
    R('Condensación', 'Es el paso del vapor a gotas líquidas cuando el aire que lo contiene se enfría.', 'formación de nubes'),
    R('Fijación del nitrógeno', 'Es la transformación del gas del aire en compuestos que las plantas pueden aprovechar.', 'bacterias del suelo'),
    R('Combustible fósil', 'Es el material formado con restos antiguos que libera carbono cuando se lo quema.', 'carbón y petróleo')]},
 '3': {'temas': [
  T('Cuánto producen las plantas',
    m('capas', items=[
      {'nombre': 'Medir un campo', 'texto': 'En {{un metro cuadrado de pastizal|superficie|Se fija <b>dónde</b> se mide.}}, durante {{un año|tiempo|Se fija <b>cuánto tiempo</b>.}}, los productores forman {{una cantidad de materia orgánica nueva|producción|Eso es lo que <b>se mide</b>.}}.', 'cierre': 'La productividad siempre se refiere a un lugar y a un tiempo.'}]),
    m('elegir_x', consigna='Elegí la respuesta correcta sobre productividad.', items=[
      {'cons': 'Dos parcelas del mismo tamaño: en un año, una forma el doble de materia vegetal nueva que la otra.', 'ops': ['La primera tiene mayor productividad', 'Las dos tienen igual productividad porque miden lo mismo', 'La que produce menos es la más productiva'], 'ayuda': 'Mismo lugar y tiempo: compará lo formado.'},
      {'cons': '¿Quiénes realizan la producción primaria en el mar abierto?', 'ops': ['Las algas microscópicas y otros organismos que hacen fotosíntesis', 'Los tiburones', 'Las bacterias que solo degradan restos'], 'ayuda': 'Buscá a los productores.'}]),
    ('Productividad primaria', 'Es la cantidad de materia orgánica que forman los productores en una superficie y durante un tiempo determinado.'),
    'De esa producción depende cuánta vida puede sostener un ecosistema, porque es la entrada de alimento para toda la red. No es lo mismo que la cantidad de plantas que hay en un momento: un lugar puede tener poca vegetación acumulada pero reponerla muy rápido.',
    ['Base de la red.', 'Se mide en el tiempo.']),
  T('Bruta y neta',
    m('transformar', rotulo='Cálculo', items=[
      {'nombre': 'Un bosque en un año', 'antes': 'Las plantas fabrican 1.000 unidades de materia y gastan 600 al respirar.', 'pasos': [
        {'v': 'Producción bruta: {{1.000}}', 'txt': 'Es todo lo fabricado por fotosíntesis.'},
        {'v': '1.000 − 600 = {{400}}', 'txt': 'Restamos lo que consumen las propias plantas.'},
        {'v': 'Producción neta: {{400}}', 'txt': 'Es lo que queda para crecer y para los consumidores.'}], 'cierre': 'Neta es igual a bruta menos respiración.'}]),
    m('completar_x', consigna='Calculá la productividad que falta en cada caso.', items=[
      {'texto': 'Bruta 900 y respiración 500: la neta es [[400/1400/500]]. Bruta 750 y respiración 300: la neta es [[450/1050/300]].'},
      {'texto': 'Neta 200 y respiración 350: la bruta es [[550/150/200]]. Bruta 600 y neta 250: la respiración es [[350/850/250]].'}]),
    ('Productividad neta', 'Es la materia que queda de la producción total después de restar lo que las plantas gastan al respirar.'),
    'La producción bruta incluye todo lo que se forma mediante la fotosíntesis. Una parte importante la usan las mismas plantas para vivir. Solamente lo que sobra se acumula como hojas, tallos, raíces y frutos, y puede servir de alimento a los herbívoros y a los descomponedores.',
    ['PPN = PPB − respiración.', 'La neta queda disponible.']),
  T('Qué frena o impulsa la producción',
    m('grafico', items=[
      {'nombre': 'Luz y fotosíntesis', 'x': 'luz recibida (nivel)', 'y': 'materia producida', 'series': [{'n': 'una planta', 'pts': [[0, 0], [1, 20], [2, 35], [3, 44], [4, 46]]}], 'marcas': [], 'cierre': 'Más luz ayuda hasta cierto punto; después otro factor pone el límite.'}]),
    m('grafico_x', items=[
      {'nombre': 'Agua y producción', 'x': 'riego (nivel)', 'y': 'materia producida', 'series': [{'n': 'un cultivo', 'pts': [[0, 5], [1, 25], [2, 45], [3, 55], [4, 56]]}], 'marcas': [], 'cierre': 'El agua ayuda hasta un límite.'}]),
    ('Factor limitante', 'Es la condición que escasea o resulta desfavorable y por eso impide que la producción siga aumentando.'),
    'La luz, el agua, la temperatura y los nutrientes influyen sobre la fotosíntesis. Las selvas tropicales, los humedales y los arrecifes de coral se cuentan entre los ambientes más productivos por superficie. Los desiertos, la tundra y gran parte del mar abierto producen mucho menos.',
    ['Luz, agua, temperatura y nutrientes.', 'Basta uno escaso para frenar.'])],
  'recuerda': [
    R('Producción bruta', 'Es el total de materia orgánica fabricada por los productores mediante la fotosíntesis.', 'todo lo fabricado'),
    R('Respiración vegetal', 'Es el proceso por el que las plantas gastan parte del alimento para obtener energía.', 'de día y de noche'),
    R('Nutrientes', 'Son sustancias como las que aportan nitrógeno y fósforo, necesarias para el crecimiento.', 'minerales del suelo'),
    R('Humedal', 'Es un ambiente cubierto o saturado de agua que suele tener una producción alta.', 'bañados y esteros')]},
 '4': {'temas': [
  T('Qué es un modelo',
    m('marcar', rotulo='Un dibujo del ambiente', items=[
      {'nombre': 'El modelo de Alma', 'texto': '{{Dibujó recuadros para algas, peces, garzas y bacterias.|<b>Bien</b>: representan los componentes vivos.}} {{Agregó luz, agua y temperatura.|<b>Bien</b>: son factores sin vida.}} {{No dibujó cada piedra ni cada insecto.|<b>Válido</b>: un modelo simplifica.}} {{Escribió que su dibujo es igual a la realidad.|<b>Error</b>: siempre deja cosas afuera.}}', 'cierre': 'Un modelo selecciona lo importante para responder una pregunta.'}]),
    m('elegir_x', consigna='Elegí la mejor respuesta sobre los modelos.', items=[
      {'cons': '¿Por qué un modelo de un bosque no incluye cada hoja?', 'ops': ['Porque simplifica para mostrar lo que importa', 'Porque las hojas no forman parte del bosque', 'Porque un modelo debe estar vacío'], 'ayuda': 'Pensá para qué sirve.'},
      {'cons': 'Los datos tomados en el campo no coinciden con lo que anticipaba un modelo.', 'ops': ['Hay que revisar y corregir el modelo', 'Hay que borrar los datos', 'La realidad está equivocada'], 'ayuda': 'Los datos ponen a prueba.'}]),
    ('Modelo', 'Es una representación simplificada de algo real que ayuda a comprender cómo funciona y a anticipar lo que podría pasar.'),
    'Puede ser un dibujo con flechas, una maqueta, una tabla o un programa de computadora. Antes de armarlo conviene decidir qué pregunta se quiere responder, porque de eso depende qué elementos se incluyen y cuáles se dejan fuera.',
    ['Simplifica la realidad.', 'Depende de la pregunta.']),
  T('Componentes, flujos y límites',
    m('esquema', items=[
      {'nombre': 'Modelo de un estanque', 'raiz': 'Ecosistema estanque', 'ramas': [
        ['Seres vivos', ['algas', 'renacuajos', 'aves', 'bacterias'], 'Productores, consumidores y <b>descomponedores</b>.'],
        ['Sin vida', ['luz', 'agua', 'temperatura', 'nutrientes'], 'Son las <b>condiciones</b> del ambiente.'],
        ['Flechas', ['energía en un sentido', 'materia en círculo'], 'Muestran <b>los flujos</b>.'],
        ['Límite', ['la orilla'], 'Indica qué queda <b>adentro</b> y qué afuera.']], 'cierre': 'Con componentes, flechas y límites queda armado el modelo.'}]),
    m('clasificar_x', consigna='¿Es un componente vivo o un factor sin vida del modelo?', cajas=['Componente vivo', 'Factor sin vida'], cuantos=6, items=[
      ['Algas', 0], ['Bacterias del fondo', 0], ['Garzas', 0], ['Caracoles', 0], ['Luz del Sol', 1], ['Temperatura del agua', 1], ['Sales minerales disueltas', 1], ['Oxígeno disuelto', 1]]),
    ('Límite de un sistema', 'Es la frontera elegida para separar lo que forma parte del modelo de aquello que queda en el exterior.'),
    'Los ecosistemas están abiertos: les entra luz, puede entrarles agua con nutrientes y de ellos salen calor, materiales y animales que se desplazan. Por eso el modelo debe marcar esas entradas y salidas con flechas que atraviesan el borde elegido.',
    ['Marcar entradas y salidas.', 'El borde se elige.']),
  T('Usar el modelo para predecir',
    m('transformar', rotulo='Predicción', items=[
      {'nombre': '¿Qué pasa si…?', 'antes': 'Preguntamos qué ocurriría en el estanque si el agua se enturbia mucho.', 'pasos': [
        {'v': 'Llega {{menos luz}} a las algas.', 'txt': 'Es el primer efecto.'},
        {'v': 'Las algas {{producen menos}}.', 'txt': 'Baja la fotosíntesis.'},
        {'v': 'Los herbívoros tienen {{menos alimento}}.', 'txt': 'El efecto sube por la red.'},
        {'v': 'Las aves que los comen también {{pueden disminuir}}.', 'txt': 'La predicción se compara con observaciones.'}], 'cierre': 'Se sigue cada flecha desde el cambio inicial.'}]),
    m('ordenar_x', consigna='Ordená los pasos para trabajar con un modelo.', items=[
      {'lista': ['Plantear una pregunta', 'Elegir componentes y límites', 'Dibujar los flujos con flechas', 'Predecir qué pasaría ante un cambio', 'Comparar con datos y corregir']}]),
    ('Predicción', 'Es lo que se espera que ocurra ante un cambio, deducido a partir de las relaciones que muestra el modelo.'),
    'Una predicción no es una adivinanza ni una certeza. Se justifica recorriendo las conexiones representadas y se pone a prueba con observaciones o experimentos. Cuando falla, enseña que faltaba algún componente o que alguna relación estaba mal planteada.',
    ['Se justifica con las flechas.', 'Se pone a prueba.'])],
  'recuerda': [
    R('Componente', 'Es cada elemento vivo o sin vida que se decide incluir dentro del modelo.', 'algas y luz'),
    R('Flujo', 'Es el paso de energía o de materia que en el modelo se dibuja con flechas.', 'del alga al pez'),
    R('Entrada y salida', 'Es lo que atraviesa el límite del sistema desde afuera o hacia afuera.', 'entra luz, sale calor'),
    R('Validar', 'Es comparar lo que anticipa el modelo con datos reales para saber si funciona.', 'medir en la laguna')]},
}

A8 = {
 '1': [
  UNI('Uní cada organismo de un campo con su nivel trófico.', [('Trébol', 'productor'), ('Conejo que come trébol', 'consumidor primario'), ('Zorro que come conejos', 'consumidor secundario'), ('Hongo sobre restos', 'descomponedor')], 'Mirá cómo consigue alimento.'),
  NUM('Los productores de un lugar tienen 50.000 kcal. Con la regla del 10 %, ¿cuántas llegan a los consumidores primarios?', 5000, 'La décima parte de 50.000.'),
  MC('Emi afirma que la energía que sale como calor vuelve a las plantas y se recicla. ¿Cómo se corrige?', ['Las plantas no la reutilizan: necesitan que siga llegando luz', 'Tiene razón, porque la energía hace un círculo cerrado', 'La energía nunca sale de un ecosistema'], 'Las plantas no la reutilizan: necesitan que siga llegando luz', 'La energía fluye en un sentido.', 'error'),
  ORD('Ordená estos niveles desde el que dispone de más energía hasta el que dispone de menos.', ['Productores', 'Consumidores primarios', 'Consumidores secundarios', 'Consumidores terciarios'], 'La pirámide se angosta.', 'analizar')],
 '2': [
  ORD('Ordená lo que le pasa al agua de un lago en su ciclo.', ['Se evapora con el calor', 'El vapor se condensa en nubes', 'Cae como lluvia', 'Vuelve a ríos y lagos'], 'Es un recorrido que se repite.'),
  CLA('¿Cada proceso saca dióxido de carbono del aire o lo libera?', ['Lo saca del aire', 'Lo libera'], [('Fotosíntesis de un bosque', 'Lo saca del aire'), ('Respiración de un caballo', 'Lo libera'), ('Quema de carbón', 'Lo libera'), ('Fotosíntesis de las algas', 'Lo saca del aire')], 'Solo la fotosíntesis de esta lista lo incorpora.', 'analizar'),
  FB('Unas bacterias del suelo transforman el nitrógeno del aire en formas que las plantas usan: ese proceso se llama ___.', [['fijación', 'fijacion', 'fijación del nitrógeno', 'fijacion del nitrogeno']], 'Es la fijación.', 'aplicar'),
  MS('Elegí las DOS afirmaciones correctas sobre el fósforo.', ['Su reserva principal está en rocas y sedimentos', 'Su ciclo es muy lento', 'Es el gas más abundante del aire', 'Las plantas lo obtienen directamente del Sol'], ['Su reserva principal está en rocas y sedimentos', 'Su ciclo es muy lento'], 'Casi no pasa por el aire.', 'analizar')],
 '3': [
  NUM('Un pastizal tiene una producción bruta de 800 unidades y sus plantas gastan 350 al respirar. ¿Cuál es la producción neta?', 450, '800 menos 350.'),
  UNI('Uní cada situación con el factor que está limitando la producción.', [('Fondo de un mar muy profundo y oscuro', 'luz'), ('Un desierto caluroso donde casi no llueve', 'agua'), ('Un suelo agotado que mejora al abonarlo', 'nutrientes'), ('Una tundra helada gran parte del año', 'temperatura')], 'Pensá qué falta o qué frena.', 'analizar'),
  CLA('Clasificá cada ambiente según su producción por superficie.', ['Muy productivo', 'Poco productivo'], [('Selva tropical', 'Muy productivo'), ('Desierto', 'Poco productivo'), ('Humedal', 'Muy productivo'), ('Tundra', 'Poco productivo')], 'Fijate en agua, temperatura y nutrientes.'),
  KW('Una planta recibe mucha luz y agua, pero su suelo casi no tiene nutrientes y crece poco. Explicá por qué.', 'Nombrá el factor que frena.', [['nutriente', 'nitrogeno', 'nitrógeno', 'fosforo', 'fósforo', 'mineral'], ['limit', 'fren', 'falta', 'escas', 'necesit']], 2, 'Los nutrientes son el factor limitante.', 'analizar')],
 '4': [
  CLA('En un modelo de un bosque, ¿cada elemento es una entrada o una salida?', ['Entrada', 'Salida'], [('Luz del Sol que llega', 'Entrada'), ('Calor que se disipa', 'Salida'), ('Lluvia que cae', 'Entrada'), ('Agua que se va por un arroyo', 'Salida')], 'Pensá hacia dónde cruza el límite.', 'analizar'),
  MC('En un modelo «algas → caracoles → aves», ¿qué se predice si un tóxico elimina gran parte de las algas?', ['Habrá menos alimento para los caracoles y luego para las aves', 'Aumentarán los caracoles y las aves', 'Solo cambiará la luz del Sol'], 'Habrá menos alimento para los caracoles y luego para las aves', 'Seguí las flechas.', 'aplicar'),
  LIN('Un alumno escribió ideas sobre su modelo. Tocá las dos equivocadas.', ['El modelo simplifica la realidad.', 'Un buen modelo tiene que incluir absolutamente todo.', 'Las flechas muestran flujos.', 'Si los datos no coinciden, el modelo no se toca.'], [1, 3], 'Se simplifica y se corrige.'),
  FB('La frontera que separa lo que está dentro del modelo de lo que queda afuera es el ___ del sistema.', [['límite', 'limite', 'borde']], 'Se elige al armar el modelo.', 'aplicar')],
 '5': [
  ODD('Tres frases son correctas sobre la materia y una habla de otra cosa. ¿Cuál es la intrusa?', ['Se pierde como calor y no vuelve', 'Se recicla', 'Pasa por el suelo y los seres vivos', 'Vuelve con ayuda de los descomponedores'], 'Se pierde como calor y no vuelve', 'Eso describe a la energía.', 'analizar'),
  UNI('Repaso: uní cada pista con su concepto.', [('Cerca de un décimo pasa al nivel siguiente', 'regla del 10 %'), ('Bruta menos respiración', 'producción neta'), ('Agua, vapor, nubes y lluvia', 'ciclo del agua'), ('Representación simplificada', 'modelo')], 'Son temas de toda la misión.'),
  NUM('Si a los consumidores primarios llegan 3.000 kcal, según la regla del 10 %, ¿cuántas llegan a los secundarios?', 300, 'La décima parte.'),
  KW('Si desaparecieran los descomponedores, ¿qué problema habría con la materia? Explicá.', 'Hablá de los restos y los nutrientes.', [['resto', 'nutriente', 'materia'], ['acumul', 'recicl', 'vuelv', 'devol', 'regres', 'falt']], 2, 'Se acumularían restos y no volverían los nutrientes.', 'analizar')],
}

E8 = [
 [1, MC('En una cadena «plantas, saltamontes, ranas, culebras», ¿qué son las ranas?', ['Consumidores secundarios', 'Consumidores primarios', 'Productores'], 'Consumidores secundarios', 'Comen a un herbívoro.')],
 [1, NUM('Los productores captan 20.000 kcal. Según la regla del 10 %, ¿cuántas llegan a los consumidores secundarios?', 200, 'Se divide dos veces por diez.')],
 [1, TF('En un ecosistema suele haber menos grandes carnívoros que plantas porque en los niveles altos queda poca energía.', 'Verdadero', 'La pirámide se angosta.', 'analizar')],
 [2, UNI('Uní cada cambio del agua con su nombre.', [('De líquida a vapor', 'evaporación'), ('De vapor a gotas', 'condensación'), ('Caída de lluvia o nieve', 'precipitación')], 'Son pasos del ciclo.')],
 [2, MC('¿Qué proceso pasa el dióxido de carbono del aire a la materia orgánica?', ['La fotosíntesis', 'La respiración', 'La combustión'], 'La fotosíntesis', 'La hacen los productores.')],
 [2, FB('Los seres vivos que transforman el nitrógeno del aire para que las plantas lo aprovechen son ciertas ___.', [['bacterias', 'bacteria']], 'Hacen la fijación.')],
 [3, NUM('Una selva produce en bruto 2.000 unidades y sus plantas respiran 1.300. ¿Cuál es la producción neta?', 700, '2.000 menos 1.300.')],
 [3, MC('¿Cuál de estos ambientes suele producir menos materia por superficie?', ['Un desierto', 'Un humedal', 'Una selva tropical'], 'Un desierto', 'El agua escasea.')],
 [3, KW('Un cultivo tiene luz y nutrientes, pero no recibe agua. ¿Qué pasa con su producción y por qué?', 'Decí qué ocurre y qué factor falta.', [['baja', 'disminu', 'menos', 'frena', 'poco', 'no crece'], ['agua']], 2, 'Disminuye porque falta agua.', 'analizar')],
 [4, MS('Elegí los DOS factores sin vida que podrían estar en un modelo de una laguna.', ['La luz', 'La temperatura', 'Las ranas', 'Las algas'], ['La luz', 'La temperatura'], 'No son seres vivos.')],
 [4, ORD('Ordená la predicción si deja de llegar luz a una pecera con algas y caracoles.', ['Falta luz', 'Las algas producen menos', 'Los caracoles tienen menos alimento', 'La población de caracoles puede bajar'], 'Se sigue la cadena de efectos.')],
 [4, MC('¿Qué conviene hacer si un modelo predice algo que las mediciones no muestran?', ['Revisar sus componentes y relaciones', 'Cambiar las mediciones para que coincidan', 'Darlo por correcto igual'], 'Revisar sus componentes y relaciones', 'Se corrige con datos.')],
 [4, TF('Un modelo de ecosistema es útil solamente si reproduce todos los detalles de la realidad.', 'Falso', 'Simplifica a propósito.', 'analizar')],
]

CARP = {
 7: {
  '1': [('Dos árboles jóvenes de la misma especie crecen pegados y se quitan luz. ¿Qué tipo de competencia es, según las especies?', ['intraespecifica', 'intraespecífica', 'competencia intraespecífica'], 'Intraespecífica.', 'analizar'),
        ('Un halcón caza una paloma en una plaza y se la come. ¿Cómo se llama la relación entre ellos?', ['depredacion', 'depredación'], 'Depredación.', 'aplicar'),
        ('Un insecto tiene forma de rama seca y los pájaros casi no lo ven. ¿Qué defensa está usando?', ['camuflaje', 'el camuflaje'], 'Camuflaje.', 'aplicar'),
        ('Un compañero dice que, si aumentan mucho las liebres, los zorros van a disminuir por tener más comida. ¿Qué es más esperable que hagan: aumentar o disminuir?', ['aumentar', 'aumentan', 'van a aumentar'], 'Aumentar.', 'error')],
  '2': [('Un colibrí toma néctar de una flor y de paso traslada su polen. ¿Qué relación hay entre ellos?', ['mutualismo', 'el mutualismo'], 'Mutualismo.', 'aplicar'),
        ('Una garza come los insectos que levanta una vaca, y a la vaca no le pasa nada. ¿Qué relación es?', ['comensalismo', 'el comensalismo'], 'Comensalismo.', 'aplicar'),
        ('En una roca crece un liquen formado por un hongo y un alga. ¿Cuál de los dos hace la fotosíntesis?', ['alga', 'el alga'], 'El alga.', 'analizar'),
        ('Un compañero escribió que en el comensalismo la segunda especie siempre sale lastimada. Completá bien: la segunda especie no gana ni ___.', ['pierde'], 'No gana ni pierde.', 'error')],
  '3': [('Un perro vuelve del campo con una garrapata prendida en la oreja. ¿Qué tipo de parásito es según dónde vive?', ['ectoparasito', 'ectoparásito', 'un ectoparásito', 'un ectoparasito'], 'Ectoparásito.', 'aplicar'),
        ('Una persona tiene una tenia viviendo en su intestino. ¿Cómo se llama a la persona dentro de esa relación?', ['hospedador', 'el hospedador', 'huesped', 'huésped'], 'Hospedador.', 'aplicar'),
        ('Una lombriz intestinal vive durante meses adentro de un animal. ¿Es un endoparásito o un ectoparásito?', ['endoparasito', 'endoparásito', 'un endoparásito', 'un endoparasito'], 'Endoparásito.', 'analizar'),
        ('Un compañero quiere desparasitar a su gato con un remedio que quedó de otro animal. ¿A qué profesional tiene que consultar primero?', ['veterinario', 'al veterinario', 'veterinaria', 'a la veterinaria', 'un veterinario'], 'Al veterinario.', 'error')],
  '4': [('Una cadena dice: pasto, ratón, lechuza. ¿Qué animal de esa cadena se queda sin alimento si desaparecen los ratones?', ['lechuza', 'la lechuza'], 'La lechuza.', 'aplicar'),
        ('Muchas cadenas alimentarias de un monte se conectan entre sí. ¿Cómo se llama el conjunto que forman?', ['red trofica', 'red trófica', 'red alimentaria', 'una red trófica'], 'Red trófica.', 'aplicar'),
        ('En una isla desaparecen todos los cazadores de cabras. ¿Qué es más probable que haga la cantidad de cabras al principio?', ['aumentar', 'aumenta', 'crece', 'sube'], 'Aumentar.', 'analizar'),
        ('Un compañero dibujó la flecha desde el zorro hacia la liebre que come. Si la flecha indica el paso de energía, ¿desde qué animal tiene que salir?', ['liebre', 'la liebre', 'desde la liebre'], 'Desde la liebre.', 'error')]},
 8: {
  '1': [('Una vaca come pasto en un campo. ¿Qué nivel de consumidor ocupa la vaca?', ['primario', 'consumidor primario'], 'Consumidor primario.', 'aplicar'),
        ('Los productores de un bosque reúnen 8.000 kcal. Con la regla del 10 %, ¿cuántas llegan a los herbívoros? Respondé el número.', ['800', '800 kcal'], '800 kcal.', 'aplicar'),
        ('Un tronco caído se va deshaciendo por la acción de hongos y bacterias. ¿Qué papel trófico cumplen?', ['descomponedores', 'descomponedor'], 'Descomponedores.', 'aplicar'),
        ('Un compañero afirma que la energía de un ecosistema circula sin salir nunca. ¿En qué forma se pierde buena parte de ella?', ['calor', 'como calor'], 'Como calor.', 'error')],
  '2': [('Después de la lluvia, un charco al sol desaparece porque el agua pasa a vapor. ¿Cómo se llama ese cambio?', ['evaporacion', 'evaporación', 'la evaporación'], 'Evaporación.', 'aplicar'),
        ('Un árbol toma dióxido de carbono del aire y fabrica azúcares con luz. ¿Qué proceso está realizando?', ['fotosintesis', 'fotosíntesis', 'la fotosíntesis'], 'Fotosíntesis.', 'aplicar'),
        ('El fósforo que usa una planta no vino principalmente del aire. ¿En qué material sólido de la Tierra tiene su gran reserva?', ['rocas', 'las rocas', 'roca'], 'En las rocas.', 'analizar'),
        ('Un compañero dice que las plantas usan directamente el nitrógeno del aire sin ayuda. ¿Qué seres microscópicos lo transforman antes?', ['bacterias', 'las bacterias'], 'Bacterias.', 'error')],
  '3': [('Las plantas de una parcela producen en bruto 500 unidades y respiran 200. ¿Cuál es la producción neta? Respondé el número.', ['300'], '300.', 'aplicar'),
        ('Un cultivo con buena luz y temperatura crece muy poco durante una sequía. ¿Qué factor lo está limitando?', ['agua', 'el agua', 'falta de agua'], 'El agua.', 'analizar'),
        ('Una parcela tiene producción neta de 150 y sus plantas respiran 250. ¿Cuál fue la producción bruta? Respondé el número.', ['400'], '400.', 'aplicar'),
        ('Un compañero calculó la producción neta sumando la bruta y la respiración. ¿Qué operación tenía que usar?', ['resta', 'restar', 'una resta', 'la resta'], 'Una resta.', 'error')],
  '4': [('Una alumna representa una laguna con recuadros y flechas, dejando fuera muchos detalles. ¿Qué construyó?', ['modelo', 'un modelo'], 'Un modelo.', 'aplicar'),
        ('En el modelo de un estanque se incluyen peces, algas y temperatura. ¿Cuál de esos tres es un factor sin vida?', ['temperatura', 'la temperatura'], 'La temperatura.', 'analizar'),
        ('En un modelo, la luz llega desde afuera y atraviesa el borde del sistema. ¿Es una entrada o una salida?', ['entrada', 'una entrada'], 'Una entrada.', 'analizar'),
        ('Un compañero no quiere cambiar su modelo aunque las mediciones lo contradicen. ¿Qué debe hacer con el modelo?', ['corregirlo', 'corregir', 'revisarlo', 'revisar', 'modificarlo'], 'Corregirlo.', 'error')]},
}

def mezclar_pregunta(q):
    """Opciones, clasificar, ordenar y el intruso se guardan mezclados (siempre igual)."""
    az = random.Random(q['p'])
    def mez(lista, vale):
        l = list(lista)
        for _ in range(200):
            az.shuffle(l)
            if vale(l): break
        return l
    t = q['t']
    if t == 'multi_select':
        c = set(q['r']['correctas']); q['o'] = mez(q['o'], lambda l: set(l[:len(c)]) != c)
    elif t == 'odd_one_out':
        q['o'] = mez(q['o'], lambda l: l[0] != q['r']['correcta'])
    elif t == 'classify':
        cat = q['r']['categorias']
        def vale(l):
            seq = [cat[x] for x in l]
            return sum(a != b for a, b in zip(seq, seq[1:])) >= min(len(set(seq)), len(seq) - 1)
        q['o']['elementos'] = mez(q['o']['elementos'], vale)
    elif t == 'ordering':
        o = q['r']['orden']; n = len(o)
        malas = [o[i:] + o[:i] for i in range(n)] + [o[::-1]]
        q['o'] = mez(o, lambda l: l not in malas)

def ajustar(L, A, E, C):
    def f(M):
        for q in [q for v in A.values() for q in v] + [q for _, q in E]: mezclar_pregunta(q)
        M['act'] = A
        M['examen'] = E
        M['actualizar_preguntas'] = True
        for k in L: M['niveles'][k]['leccion'] = L[k]
        for k, v in C.items():
            N = M['niveles'][k]
            if N.get('leccion_carpeta_vieja'):  # 29/11/2026: la carpeta vigente es la del JSON (editada por Gabriel); no se pisa
                N['carpeta'] = [x[0] for x in v]; N['respuestas_carpeta'] = [x[1] for x in v]
                N['soluciones']['carpeta'] = [x[2] for x in v]; N['carpeta_nivel'] = [x[3] for x in v]
    return f

TOD = {7: (L7, A7, E7), 8: (L8, A8, E8)}
for n in ([int(x) for x in sys.argv[1:]] or [7, 8]):
    L, A, E = TOD[n]
    print('=== MISIÓN', n)
    guardar(os.path.join(RAIZ, f'contenido/naturales-1/mision-{n}/mision-{n}.json'), ajustes=ajustar(L, A, E, CARP[n]))
