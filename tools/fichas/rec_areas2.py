"""Ciencias Naturales, Sociales y Formación de primer ciclo: observar, ordenar en el tiempo, decidir y cuidar."""
import re
from base import *
from registro import recurso
from comun import *
import letras

AREAS = ['naturales', 'sociales', 'ciudadana']
def es(L, patron): return bool(re.search(patron, f'{L.titulo} {L.objetivo} {L.nombre} ' + ' '.join(w for w, _ in L.glos), re.I))
DIAS = ['LUNES', 'MARTES', 'MIÉRCOLES', 'JUEVES', 'VIERNES', 'SÁBADO', 'DOMINGO']

@recurso('soc-tren-de-los-dias', ['sociales', 'naturales', 'lengua'], (1, 2), 'secuenciar', 3)
def tren_dias(L):
    if not es(L, r'días de la semana|calendario|semana'): return None
    h = ''
    for i in range(7):
        x, y = 4 + (i % 4) * 172, 4 + (i // 4) * 86
        h += caja(x, y, 166, 60, 8) + circ(x + 38, y + 70, 9) + circ(x + 128, y + 70, 9) + (txt(x + 83, y + 40, 'LUNES', 22) if i == 0 else txt(x + 16, y + 20, i + 1, 13, True))
    h += linea(0, 186, 690, 186, 2, '#111', 'stroke-dasharray="8 7"')
    for i, d in enumerate(desordenar(L, DIAS[1:])):
        x, y = 8 + (i % 4) * 172, 198 + (i // 4) * 58; h += caja(x, y, 160, 50, 0, True, 1.8) + txt(x + 80, y + 33, d, 20)
    return Act('soc-tren-de-los-dias', 'recortar', L.M('Armá el tren semanal.'), 'digan los días en orden. Que pegue cada vagón en su lugar, empezando por el lunes.', svg(690, 314, h))

@recurso('soc-mi-semana', ['sociales', 'naturales'], (1, 2), 'registrar-semana', 3)
def mi_semana(L):
    if not es(L, r'días de la semana|calendario|semana'): return None
    h = ''
    for i, d in enumerate(DIAS):
        x, y = 4 + (i % 4) * 172, 4 + (i // 4) * 166
        h += caja(x, y, 166, 158, 10) + txt(x + 83, y + 27, d, 18) + linea(x, y + 38, x + 166, y + 38, 1.5)
    h += caja(520, 170, 166, 158, 10, True) + dibujo_svg('📅', 558, 204, 90)
    return Act('soc-mi-semana', 'dibujar', L.M('Dibujá tu semana.'), 'en cada día dibuja algo que hace ese día. Pregunten qué días hay escuela.', svg(690, 334, h))

@recurso('soc-meses-y-festejos', ['sociales'], (1, 2), 'ubicar-mes', 3)
def meses(L):
    if not es(L, r'meses|calendario|fechas'): return None
    ms = ['ENERO', 'FEBRERO', 'MARZO', 'ABRIL', 'MAYO', 'JUNIO', 'JULIO', 'AGOSTO', 'SEPTIEMBRE', 'OCTUBRE', 'NOVIEMBRE', 'DICIEMBRE']
    h = ''.join(caja(4 + (i % 4) * 172, 4 + (i // 4) * 96, 166, 90, 10) + txt(87 + (i % 4) * 172, 28 + (i // 4) * 96, m, 17) for i, m in enumerate(ms))
    return Act('soc-meses-y-festejos', 'dibujar', L.M('Marcá tus meses.'), 'que dibuje una torta en el mes de su cumpleaños y un sol en el mes en que empiezan las vacaciones.', svg(690, 296, h))

@recurso('ciu-que-harias', ['sociales', 'ciudadana'], (1, 2), 'resolver-caso', 3)
def que_harias(L):
    if not es(L, r'prejuicio|discrimin|acuerdo|derecho|respet|conflicto|norma|costumbre|convivencia|dañ'): return None
    casos = [('LLEGA ALGUIEN NUEVO.', 'En el recreo llega alguien que no conocen.'), ('ALGUIEN QUEDA AFUERA.', 'Todos juegan y alguien mira solo.'), ('SOMOS DISTINTOS.', 'Un compañero come algo que nunca viste.')]
    h = ''
    for i, (c, _) in enumerate(casos[:2] if L.grado == 1 else casos):
        x = 4 + i * (346 if L.grado == 1 else 231); w = 336 if L.grado == 1 else 222
        h += caja(x, 4, w, 62, 10, relleno='#eee')
        h += ''.join(txt(x + w / 2, 30 + j * 24, t, 17 if L.grado == 1 else 14) for j, t in enumerate(partir(c, 15)))
        h += caja(x, 74, w, 220, 10, True) + txt(x + w / 2, 98, '¿Y VOS?', 13, True)
    return Act('ciu-que-harias', 'dibujar', L.M('Dibujá qué harías vos.'), 'lea cada situación: ' + ' '.join(t for _, t in casos) + ' Que dibuje y explique cómo la resolvería.', svg(690, 300, h))

@recurso('ciu-medallas-de-buen-trato', ['sociales', 'ciudadana'], (1, 2), 'reconocer', 3)
def medallas(L):
    if not es(L, r'prejuicio|discrimin|acuerdo|derecho|respet|conflicto|convivencia|costumbre'): return None
    h = ''
    for i, w in enumerate(['INVITAR', 'ESCUCHAR', 'AYUDAR']):
        x = 4 + i * 231
        h += f'<path d="M{x+70} 4 L{x+111} 70 L{x+152} 4" fill="none" stroke="#111" stroke-width="10"/>' + circ(x + 111, 168, 106, '#fff', 4) + circ(x + 111, 168, 94, '#fff', 1.5) + txt(x + 111, 236, w, 20)
    return Act('ciu-medallas-de-buen-trato', 'recortar', L.M('Decorá y entregá.'), 'en cada medalla dibuja esa acción. Después la recorta y se la da a alguien que la haga.', svg(690, 282, h))

@recurso('soc-pueblo-y-ciudad', ['sociales'], (1, 2), 'distinguir-lugares', 3)
def pueblo_ciudad(L):
    if not es(L, r'pueblo|ciudad|campo'): return None
    piezas = L.alguna(['🏢', '🚇', '🚦', '🏬', '🚜', '🐮', '🌾', '🐔'], 8)
    h = ''
    for i, t in enumerate(['CAMPO', 'CIUDAD']):
        x = 4 + i * 346; h += caja(x, 4, 336, 220, 12) + txt(x + 168, 34, t, 24) + linea(x + 14, 190, x + 322, 190, 3)
    h += linea(0, 240, 690, 240, 2, '#111', 'stroke-dasharray="8 7"')
    for i, e in enumerate(piezas):
        x, y = 8 + (i % 4) * 172, 252 + (i // 4) * 80; h += caja(x, y, 160, 72, 0, True, 1.8) + dibujo_svg(e, x + 50, y + 6, 60)
    return Act('soc-pueblo-y-ciudad', 'recortar', L.M('Armá los dos paisajes.'), 'imprima a una sola cara. Que pegue cada dibujo donde lo encontraría y explique por qué.', svg(690, 414, h))

@recurso('obs-lupa', ['naturales', 'sociales'], (1, 2), 'observar', 2)
def lupa(L):
    tema = plano_txt(L.nombre).lower()
    h = ''
    for i in range(2):
        cx = 175 + i * 340
        h += circ(cx, 135, 128, '#fff', 7) + linea(cx + 92, 228, cx + 142, 282, 18)
    pie = '' if L.grado == 1 else '<p class="pregunta">VEO QUE…</p><div class="renglon" style="height:10mm"></div>'
    return Act('obs-lupa', 'dibujar', L.M('Mirá y dibujá.'), f'busquen en casa o por la ventana dos cosas que tengan que ver con «{tema}» y que las dibuje con detalles.', svg(690, 292, h) + pie)

@recurso('obs-mi-foto-y-yo', ['naturales', 'sociales', 'ciudadana'], (1, 2), 'relacionar-conmigo', 2)
def foto(L):
    tema = plano_txt(L.nombre).lower()
    h = caja(90, 4, 510, 300, 4, g=4) + caja(108, 22, 474, 230, 2) + (txt(345, 286, 'YO', 22) if L.grado == 1 else txt(150, 286, 'Acá estoy', 16, False, 700, 'start') + renglon(250, 290, 560))
    return Act('obs-mi-foto-y-yo', 'dibujar', L.M('Dibujate en la foto.'), f'que se dibuje viviendo algo relacionado con «{tema}» y lo cuente.', svg(690, 312, h))

@recurso('obs-preguntale-a-un-grande', ['naturales', 'sociales', 'ciudadana'], (1, 2), 'preguntar-en-casa', 2)
def pregunta_grande(L):
    tema = plano_txt(L.nombre).lower()
    h = dibujo_svg('👵', 10, 20, 110) + caja(140, 4, 546, 300, 30, True) + txt(412, 30, 'ME CONTÓ ESTO', 16)
    return Act('obs-preguntale-a-un-grande', 'dibujar', L.M('Preguntá y dibujá.'), f'que le pida a un adulto que le cuente algo sobre «{tema}» y después dibuje lo que le contaron.', svg(690, 310, h))

@recurso('obs-sello-de-explorador', ['naturales'], (1, 2), 'registrar-hallazgo', 2)
def sello(L):
    h = ''
    for i, t in enumerate(['VI', 'TOQUÉ', 'ESCUCHÉ']):
        x = 4 + i * 231; h += caja(x, 4, 222, 262, 100) + txt(x + 111, 236, t, 22)
    return Act('obs-sello-de-explorador', 'dibujar', L.M('Explorá y dibujá.'), f'salgan a explorar algo del tema («{plano_txt(L.nombre).lower()}»). Nada de probar ni tocar cosas peligrosas.', svg(690, 270, h))
