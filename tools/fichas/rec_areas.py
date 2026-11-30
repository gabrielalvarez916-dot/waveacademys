"""Ciencias Naturales, Ciencias Sociales, Formación Ciudadana y Tecnología. Nada de experimentos con fuego, filos, electricidad de la casa ni químicos."""
import re
from base import *
from registro import recurso
from datos import sin_marcas, EMO
from rec_generales import T, corto, lineas

def conceptos(L, n=4): return [w for w, _ in L.glos][:n] or L.V.get('vas_a_ver', [])[:n]
def va(L, *w): return any(x in L.texto for x in w)
def marco(titulo, alto=45, renglones=0):
    return f'<div class="marco"><b class="tit">{titulo}</b><div class="dib" style="height:{alto}mm"></div>{lineas(renglones) if renglones else ""}</div>'
def dos(*c): return '<div class="dos">' + ''.join(c) + '</div>'
def tabla(cab, filas, alto=True):
    return f'<table class="tabla{" alto" if alto else ""}"><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>' + ''.join('<tr>' + (f'<th>{f}</th>' if f is not None else '<td></td>') + '<td></td>' * (len(cab) - 1) + '</tr>' for f in filas) + '</table>'
def preg(L, q, n=2): return f'<p class="pregunta">{esc(L.M(q))}</p>{lineas(n)}'

# ───────── Naturales
NA = ['naturales']
@recurso('nat-observo-y-dibujo', NA, (1,), 'observar', 3)
def observo(L):
    c = conceptos(L, 2)
    if not c: return None
    return Act('nat-observo-y-dibujo', 'dibujar', L.M('Mirá y dibujá.'), f'busquen en casa, en una ventana o en un libro algo relacionado con «{c[0].lower()}». Que lo observe un rato antes de dibujar.', dos(marco(esc(L.M('Lo que vi')), 62, 1), marco(esc(L.M('Una cosa que noté')), 62, 1)))

@recurso('nat-rotular-dibujo', NA, (1, 2), 'rotular', 3)
def rotular(L):
    if not va(L, 'parte', 'cuerpo', 'planta', 'animal', 'célula', 'órgano', 'aparato', 'sistema', 'flor', 'estructura', 'capas', 'suelo'): return None
    c = conceptos(L, 4)
    if len(c) < 2: return None
    der = ''.join('<div class="rot"><i></i><span></span></div>' for _ in range(4))
    h = '<div class="banco">' + ''.join(f'<span>{esc(L.M(x))}</span>' for x in c) + f'</div><div class="rotulado"><div class="lienzo"></div><div>{der}</div></div>'
    return Act('nat-rotular-dibujo', 'dibujar', L.M('Dibujá y ponele nombres.'), 'que haga un dibujo grande y una con una flecha cada nombre que corresponda.', h)

@recurso('nat-ciclo', NA, (1, 2), 'ordenar', 3)
def ciclo(L):
    if not va(L, 'ciclo', 'crec', 'nace', 'etapa', 'transform', 'cambia', 'estados', 'semilla', 'metamorfosis', 'día', 'estaciones'): return None
    caja = '<div class="cic"><span></span></div>'
    h = f'<div class="ciclo">{caja}<em>➜</em>{caja}<em>⬆</em><em></em><em>⬇</em>{caja}<em>⬅</em>{caja}</div>'
    return Act('nat-ciclo', 'dibujar', L.M('Armá el ciclo.'), 'que dibuje (y escriba, si puede) cuatro momentos del cambio que estudiaron, siguiendo las flechas.', h)

@recurso('nat-cuadro-comparativo', NA + ['sociales'], (2,), 'comparar', 2)
def comparar(L):
    c = conceptos(L, 3)
    if len(c) < 2: return None
    h = tabla(['Me fijo en…', esc(c[0]), esc(c[1])], [None] * 3) + preg(L, '¿En qué se parecen y cuál es la diferencia más importante?', 3)
    return Act('nat-cuadro-comparativo', 'escribir', 'Compará.', 'primero que decida en qué cosas va a fijarse.', h)

@recurso('nat-registro-de-observacion', NA, (1, 2), 'experimentar', 2)
def registro_obs(L):
    seguro = va(L, 'agua', 'planta', 'semilla', 'material', 'sombra', 'luz', 'sonido', 'aire', 'suelo', 'mezcla', 'tiempo', 'clima', 'magnet', 'flota', 'animal', 'cuerpo')
    if not seguro: return None
    if L.ciclo == 1: h = dos(marco('CREO QUE VA A PASAR…', 45), marco('PASÓ ESTO…', 45))
    else: h = preg(L, 'Mi pregunta:', 1) + preg(L, 'Lo que creo que va a pasar y por qué:', 2) + preg(L, 'Qué voy a observar y cómo:', 2) + dos(marco('Lo que observé', 40), marco('Segunda observación', 40)) + preg(L, 'Mi conclusión:', 2)
    return Act('nat-registro-de-observacion', 'dibujar', L.M('Pensá, mirá y anotá.'), 'elijan juntos algo sencillo y seguro para observar sobre el tema. Nada de fuego, enchufes, filos ni productos de limpieza.', h)

@recurso('nat-cuido', NA, (1, 2), 'decidir', 1)
def cuido(L):
    if not va(L, 'cuid', 'salud', 'ambiente', 'higiene', 'aliment', 'residuo', 'recicl', 'seres vivos', 'agua', 'contamin'): return None
    h = dos(marco('✔ ' + L.M('Ayuda'), 50, 1), marco('✘ ' + L.M('No ayuda'), 50, 1))
    if L.ciclo == 2: h += preg(L, '¿Qué cosa podés cambiar vos esta semana? ¿Por qué?', 3)
    return Act('nat-cuido', 'dibujar', L.M('Pensá y dibujá.'), 'conversen un ejemplo de cada lado, relacionado con el tema.', h)

# ───────── Sociales
SO = ['sociales']
@recurso('soc-antes-y-ahora', SO, (1, 2), 'comparar', 3)
def antes(L):
    if not va(L, 'antes', 'historia', 'pasado', 'abuel', 'época', 'tiempo', 'cambi', 'colonial', 'antigu', 'transporte', 'juego', 'escuela'): return None
    h = dos(marco(L.M('Antes'), 60, 1), marco(L.M('Ahora'), 60, 1))
    if L.ciclo == 2: h += preg(L, '¿Qué cambió, qué siguió igual y por qué creés que pasó?', 3)
    return Act('soc-antes-y-ahora', 'dibujar', L.M('Antes y ahora.'), 'pregunten a alguien mayor cómo era; que dibuje las dos situaciones.', h)

@recurso('soc-linea-de-tiempo', SO, (1, 2), 'ordenar', 2)
def linea_t(L):
    if not va(L, 'historia', 'antes', 'tiempo', 'fecha', 'revolución', 'época', 'siglo', 'independencia', 'colonia', 'pueblos', 'mi vida', 'creci', 'efeméride'): return None
    n = 3 if L.ciclo == 1 else 4
    h = '<div class="ltiempo">' + ''.join('<div><div class="dib"></div><i></i><span></span></div>' for _ in range(n)) + '</div>'
    return Act('soc-linea-de-tiempo', 'dibujar', L.M('Línea del tiempo.'), 'de izquierda (primero) a derecha (después): ' + ('tres momentos que conozca.' if L.ciclo == 1 else 'cuatro hechos del tema, con su fecha o momento.'), h)

@recurso('soc-plano-del-recorrido', SO, (1, 2), 'ubicar', 3)
def plano(L):
    if not va(L, 'mapa', 'plano', 'barrio', 'ciudad', 'campo', 'paisaje', 'lugar', 'provincia', 'región', 'territorio', 'camino', 'localidad', 'espacio'): return None
    h = '<div class="cuadricula" style="height:95mm"></div><p class="pregunta">' + L.M('Mis señales:') + '</p><div class="refs"><span></span><span></span><span></span></div>'
    return Act('soc-plano-del-recorrido', 'dibujar', L.M('Hacé tu plano.'), 'un lugar o recorrido conocido que tenga que ver con el tema, visto desde arriba.', h)

@recurso('soc-entrevista', SO + ['ciudadana'], (1, 2), 'preguntar', 2)
def entrevista(L):
    c = conceptos(L, 2)
    if not c: return None
    if L.ciclo == 1: h = preg(L, '¿A quién le pregunté?', 1) + preg(L, f'¿Qué sabés de «{c[0].lower()}»?', 1) + marco('DIBUJO LO QUE ME CONTÓ', 55)
    else: h = preg(L, 'Persona entrevistada y relación conmigo:', 1) + preg(L, f'1. ¿Qué significa para vos «{c[0]}»?', 2) + preg(L, '2. (inventá tu pregunta)', 3) + preg(L, '3. (inventá otra que empiece con «por qué»)', 3) + preg(L, 'Lo que más me llamó la atención:', 2)
    return Act('soc-entrevista', 'escribir', L.M('Entrevistá a alguien.'), 'puede ser alguien de la familia; si todavía no escribe solo, anote lo que le contesten.', h)

@recurso('soc-quien-hace-que', SO, (1, 2), 'organizar', 2)
def roles(L):
    if not va(L, 'trabaj', 'oficio', 'familia', 'comunidad', 'institución', 'gobierno', 'producción', 'circuito', 'servicio', 'escuela'): return None
    return Act('soc-quien-hace-que', 'dibujar' if L.ciclo == 1 else 'escribir', L.M('¿Quién hace qué?'), 'tres personas o instituciones relacionadas con el tema.', tabla([L.M('Quién'), L.M('Qué hace'), L.M('A quién ayuda')], [None] * 3))

@recurso('soc-circuito', SO, (1, 2), 'secuenciar', 3)
def circuito(L):
    if not va(L, 'circuito', 'materia prima', 'fábrica', 'producto', 'industria', 'tambo', 'producción', 'transporte'): return None
    h = '<div class="ltiempo">' + ''.join('<div><div class="dib alta"></div><span></span></div>' for _ in range(4)) + '</div>'
    return Act('soc-circuito', 'dibujar', L.M('Seguí el recorrido.'), 'elijan un producto y que dibuje cuatro pasos, desde el principio hasta llegar a casa.', h)

@recurso('soc-miro-una-fuente', SO, (2,), 'analizar', 1)
def fuente(L):
    h = '<p class="pregunta">Pegá o dibujá una foto, objeto, carta, noticia o mapa relacionado con el tema:</p><div class="marco"><div class="dib" style="height:50mm"></div></div>' + preg(L, '¿Qué es? ¿De cuándo y de quién puede ser?', 2) + preg(L, '¿Qué información te da?', 2) + preg(L, '¿Qué cosa NO te dice y dónde la buscarías?', 2)
    return Act('soc-miro-una-fuente', 'escribir', 'Investigá una fuente.', 'ayude a conseguir la imagen u objeto.', h)

# ───────── Formación Ciudadana
CI = ['ciudadana']
@recurso('ciu-semaforo', CI, (2,), 'decidir', 3)
def semaforo(L):
    c = conceptos(L, 3)
    h = tabla(['Situación (escribila vos)', 'Respeta ☐ · Dudoso ☐ · No respeta ☐', '¿Por qué?'], [None] * 3)
    return Act('ciu-semaforo', 'escribir', 'Pensá tres situaciones.', 'situaciones inventadas o de la vida diaria sobre: ' + ', '.join(c).lower() + '.', h)

@recurso('ciu-caso-y-decision', CI, (2,), 'argumentar', 3)
def caso(L):
    ej_ = L.V.get('ejemplo_solo') or L.V.get('ejemplo_completo') or {}
    p = sin_marcas(ej_.get('planteo', ''))
    if len(p) < 25: return None
    h = f'<div class="globo-texto">{esc(p)}</div>' + preg(L, '¿Quiénes están involucrados y qué necesita cada uno?', 3) + preg(L, 'Dos cosas que se podrían hacer:', 3) + preg(L, 'Cuál elegís y por qué:', 3)
    return Act('ciu-caso-y-decision', 'escribir', 'Analizá el caso.', 'no hay una única respuesta: importa la razón.', h)

@recurso('ciu-derechos-y-deberes', CI + SO, (2,), 'organizar', 2)
def derechos(L):
    if not va(L, 'derecho', 'deber', 'norma', 'ley', 'constitución', 'ciudadan', 'convivencia', 'democracia'): return None
    return Act('ciu-derechos-y-deberes', 'escribir', 'Relacioná.', 'que dé ejemplos cercanos.', tabla(['Derecho o norma', 'Qué obligación o cuidado trae', 'Qué pasa si no se cumple'], [None] * 3))

@recurso('ciu-afiche', CI + NA + SO, (2,), 'crear', 1)
def afiche(L):
    h = '<p class="pregunta">Idea principal que querés comunicar:</p><div class="renglon" style="height:10mm"></div><div class="marco"><div class="dib" style="height:112mm"></div></div><p class="pregunta">Revisá: ☐ título que se lee de lejos &nbsp; ☐ una imagen &nbsp; ☐ poco texto &nbsp; ☐ dice qué hacer o qué saber</p>'
    return Act('ciu-afiche', 'dibujar', 'Diseñá un afiche.', 'sobre el tema de la lección.', h)

# ───────── Tecnología
TE = ['tecnologia']
@recurso('tec-boceto-y-materiales', TE, (2,), 'disenar', 3)
def boceto(L):
    c = conceptos(L, 1)
    h = preg(L, '¿Qué necesidad o problema resuelve tu diseño?', 2) + '<div class="cuadricula" style="height:70mm"></div><p class="pregunta">Materiales (que haya en casa) y para qué usás cada uno:</p>' + tabla(['Material', 'Para qué', 'Cantidad'], [None] * 3, False)
    return Act('tec-boceto-y-materiales', 'dibujar', 'Diseñá y planificá.', f'un diseño relacionado con «{(c[0] if c else L.titulo).lower()}», con medidas y nombres de las partes. No hace falta construirlo.', h)

@recurso('tec-diagrama-de-proceso', TE, (2,), 'secuenciar', 3)
def proceso(L):
    h = '<div class="flujo">' + '<em>↓</em>'.join(f'<div><b>{t}</b></div>' for t in ['Entra (materiales, energía, información):', 'Paso 1:', 'Paso 2:', 'Paso 3:', 'Sale (producto o resultado):']) + '</div>' + preg(L, '¿En qué paso puede fallar? ¿Cómo lo controlarías?', 3)
    return Act('tec-diagrama-de-proceso', 'escribir', 'Dibujá el proceso.', 'sobre un proceso relacionado con el tema.', h)

@recurso('tec-analisis-de-objeto', TE, (2,), 'analizar', 3)
def objeto(L):
    h = '<div class="cuadricula" style="height:45mm"></div>' + tabla(['Parte', 'Material', '¿Qué función cumple?'], [None] * 4) + preg(L, '¿Qué le mejorarías y por qué?', 3)
    return Act('tec-analisis-de-objeto', 'dibujar', 'Analizá un objeto.', 'elijan un objeto de uso diario, sin desarmar nada eléctrico.', h)

@recurso('tec-falla-y-mejora', TE, (2,), 'corregir', 2)
def falla(L):
    h = tabla(['Qué falla', 'Causa posible', 'Cómo lo pruebo', 'Cómo lo arreglo'], [None] * 3) + preg(L, '¿Cuál revisarías primero? ¿Por qué?', 3)
    return Act('tec-falla-y-mejora', 'escribir', 'Pensá como técnico.', 'son fallas para pensar, no para arreglar aparatos de la casa.', h)

@recurso('tec-ficha-comparativa', TE, (2,), 'comparar', 2)
def ficha_comp(L):
    c = conceptos(L, 2)
    if len(c) < 2: return None
    h = tabla(['Criterio', esc(c[0]), esc(c[1])], ['Ventaja', 'Límite', 'Cuándo conviene']) + preg(L, 'Tu elección para un caso concreto (contá el caso):', 4)
    return Act('tec-ficha-comparativa', 'escribir', 'Compará y elegí.', 'importa que justifique.', h)
