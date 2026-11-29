from dibujo import *

OBRAS = {}

# ---------- 5.1 Veleros: equilibrio, ritmo y foco ----------
def vela(x, y, e, col, borde=INK):
    return (P(f'M{x} {y-92*e:.0f}L{x} {y-12*e:.0f}L{x+52*e:.0f} {y-14*e:.0f}Z', col, borde) + P(f'M{x-6*e:.0f} {y-74*e:.0f}L{x-6*e:.0f} {y-12*e:.0f}L{x-38*e:.0f} {y-14*e:.0f}Z', col, borde) +
            P(f'M{x-48*e:.0f} {y-6*e:.0f}H{x+62*e:.0f}L{x+44*e:.0f} {y+12*e:.0f}H{x-34*e:.0f}Z', '#3b3a48' if col != PAPEL else PAPEL, borde))
FLOTA = [(100, 234, 1.3), (228, 190, .72), (308, 172, .46), (365, 160, .3)]
def a1():
    def mini(x, nom, dentro):
        return R(x, 14, 112, 78) + dentro + T(x + 56, 108, nom, 11, b=False)
    return (mini(20, 'A: todo en fila', ''.join(vela(46 + i * 32, 78, .28, PAPEL) for i in range(3))) + mini(144, 'B: simétrico', vela(200, 80, .55, PAPEL) + vela(166, 76, .22, PAPEL) + vela(234, 76, .22, PAPEL)) +
            mini(268, 'C: grande y tres chicos', vela(298, 80, .55, PAPEL) + vela(336, 66, .26, PAPEL) + vela(356, 60, .18, PAPEL) + vela(370, 56, .12, PAPEL)) + R(268, 14, 112, 78, 'none', '#c4551f', 3) +
            L(20, 210, 380, 210) + ''.join(vela(x, y, e * .8, PAPEL) for x, y, e in FLOTA))
def a2():
    return R(2, 118, 396, 180, PAPEL, 'none', 0) + guia('M133 120V300M266 120V300M0 180H400M0 240H400') + L(0, 160, 400, 160) + ''.join(vela(x, y, e, PAPEL) for x, y, e in FLOTA)
def a3():
    return (R(2, 2, 396, 158, '#f3c9a0', 'none', 0) + R(2, 160, 396, 138, '#3f6f8c', 'none', 0) + C(352, 62, 20, '#f6e3a1') +
            P('M0 160Q70 126 140 160Q210 140 280 160H0Z', '#8a7690') + ''.join(vela(x, y, e, '#f6f0e2') for x, y, e in FLOTA))
def a4():
    return vela(*FLOTA[0], '#d9482f') + ''.join(ondas(x - 40 * e, y + 20 * e, x + 52 * e, y + 36 * e, 7, '#f6f0e2', 1.2, 14) for x, y, e in FLOTA)
def a5():
    return ondas(2, 266, 398, 296, 10, '#9cc3d6', 1.4, 30) + ''.join(P(f'M{x} {y}q7 -8 14 0q7 -8 14 0', w=1.6) for x, y in ((186, 56), (226, 40), (264, 58)))

OBRAS['1'] = dict(
    titulo='Veleros: equilibrio y ritmo', capas=[a1, a2, a3, a4, a5],
    que='Una composición con elementos que se repiten, un foco claro y los pesos equilibrados.',
    consigna='Componé una escena con un elemento repetido, con equilibrio, ritmo y un punto de interés.',
    desafio='Decidir la composición antes de dibujar: comparar opciones y justificar la que elegís.',
    materiales=['Hoja de dibujo n.º 5', 'hoja para bocetos', 'lápiz y regla', 'témpera, fibras o papeles de colores'],
    pasos=[('Tres composiciones', 'Elegí un elemento para repetir. En tres recuadros chicos, probá distintas organizaciones. Elegí la que se mueva más sin volcarse para un lado y anotá por qué.'),
           ('Pasar a la hoja', 'Marcá los tercios. Ubicá la figura más grande sobre una de esas líneas y compensá del otro lado con varias chicas. Dibujalas con tamaños que vayan bajando.'),
           ('Fondo y figuras', 'Pintá el fondo en pocas zonas grandes y las figuras repetidas con el mismo color claro, para que formen un ritmo.'),
           ('El foco', 'Hacé que una sola figura sea distinta, por color o contraste. Repetí detalles en las demás sin competir con ella.'),
           ('Revisar el recorrido', 'Mirá la lámina desde lejos y al revés. Sumá pocos elementos que lleven la mirada y equilibren un hueco.')],
    version='Elegí otro elemento: bicicletas, aves, paraguas, casas o instrumentos. Armá tus propias tres composiciones.',
    revisa=['Hay un elemento que se repite con variaciones.', 'Se ve un único punto de interés.', 'Ningún lado queda mucho más pesado.', 'La mirada recorre la obra.', 'La composición sale de tus bocetos.'],
    detalle='¿Qué cambiaste al mirar la obra desde lejos?')

# ---------- 5.2 Historieta: tres encuadres ----------
VIN = [(12, 20, 122, 250), (139, 20, 122, 250), (266, 20, 122, 250)]
def marcos():
    return ''.join(R(*v) for v in VIN)
def escena_general(c):
    return (L(14, 218, 132, 218) + R(26, 120, 58, 98, c.get('casa', PAPEL)) + poli([(20, 122), (55, 92), (90, 122)], c.get('techo', PAPEL)) + R(46, 176, 18, 42, c.get('puerta', PAPEL)) +
            C(108, 188, 7, c.get('piel', PAPEL)) + P('M108 195v14M108 209l-6 9M108 209l6 9M108 200l-10 5M108 200l10 5', w=2) + R(94, 226, 28, 17, c.get('sobre', PAPEL)) + P('M94 226l14 9l14 -9', w=1.4))
def escena_media(c):
    brazos = ''.join(P(d, 'none', INK, 15) + P(d, 'none', c.get('ropa', PAPEL), 11) for d in ('M175 172Q154 214 178 222', 'M226 172Q247 214 224 222'))
    return (P('M150 268Q156 160 200 146Q246 160 252 268Z', c.get('ropa', PAPEL)) + C(200, 106, 34, c.get('piel', PAPEL)) + P('M166 100Q170 62 204 68Q236 70 234 104Q214 86 190 90Q178 92 166 100Z', c.get('pelo', PAPEL)) + C(189, 106, 3.5, INK) + C(213, 106, 3.5, INK) + C(201, 125, 6) +
            brazos + R(178, 204, 46, 30, c.get('sobre', PAPEL)) + P('M178 204l23 18l23 -18') + C(178, 222, 7, c.get('piel', PAPEL)) + C(224, 222, 7, c.get('piel', PAPEL)))
def escena_detalle(c):
    palma = P('M268 268V238Q274 220 290 212L316 214Q324 220 316 228Q326 232 318 240Q322 248 310 250Q292 262 268 268Z', c.get('piel', PAPEL))
    pulgar = P('M284 232Q290 214 306 206Q318 204 316 214Q304 220 298 236Z', c.get('piel', PAPEL))
    return (palma + R(290, 108, 84, 116, c.get('sobre', PAPEL)) + P('M290 108l42 40l42 -40') + C(332, 150, 9, c.get('sello', PAPEL)) +
            pulgar + L(308, 176, 362, 176, w=1.2) + L(308, 190, 350, 190, w=1.2))
def b1():
    return marcos() + escena_general({}) + escena_media({}) + escena_detalle({})
def b2():
    return ''.join(T(x + 61, 288, n, 11, b=False) for (x, _, _, _), n in zip(VIN, ('plano general', 'plano medio', 'primer plano detalle'))) + guia('M12 103H134M12 186H134M139 103H261M139 186H261M266 103H388M266 186H388')
def b3():
    col = dict(casa='#e0b46c', techo='#a4452f', puerta='#6b4226', piel='#e9c09a', pelo='#4a2f24', ropa='#2f6f7a', sobre='#fdf6d8', sello='#c4452f')
    fondos = ''.join(R(x + 1, y + 1, a - 2, b - 2, c, 'none', 0) for (x, y, a, b), c in zip(VIN, ('#bfdcea', '#f0d9b8', '#33405c')))
    return fondos + escena_general(col) + escena_media(col) + escena_detalle(col) + marcos().replace('fill="' + 'none"', 'fill="none"')
def b4():
    return (clip('s1', 'M14 218h118v50h-118Z', trama(10, 214, 136, 272, 7, 20)) + clip('s2', 'M214 156Q246 172 252 268H220Z', trama(206, 150, 258, 270, 6, 60)) +
            clip('s3', 'M268 22h120v70h-120Z', trama(266, 20, 390, 92, 8, 135, '#8b93ad')) + L(148, 74, 162, 84, w=2.5) + L(252, 74, 238, 84, w=2.5) + L(146, 96, 160, 98, w=2.5) + L(254, 96, 240, 98, w=2.5))
def b5():
    def globo(x, y, a, t):
        return R(x, y, a, 26, '#fff', INK, 1.4, 12) + T(x + a / 2, y + 17, t, 11)
    return R(16, 25, 92, 20, '#fff2b8', INK, 1) + T(62, 39, 'Esa mañana…', 10) + globo(152, 28, 96, '¿Para mí?') + globo(280, 40, 94, 'Abrime hoy')

OBRAS['2'] = dict(
    titulo='Una historieta en tres viñetas', capas=[b1, b2, b3, b4, b5],
    que='Una historieta corta que cambia de encuadre en cada viñeta.',
    consigna='Contá una situación en tres viñetas usando un plano general, uno medio y un detalle.',
    desafio='Narrar con encuadres: cada plano tiene que mostrar algo que los otros no, y el personaje debe reconocerse.',
    materiales=['Hoja de dibujo n.º 5 acostada', 'lápiz y regla', 'fibra negra', 'lápices de colores o fibras'],
    pasos=[('La historia y las viñetas', 'Escribí en tres renglones qué pasa al principio, en el medio y al final. Dibujá tres viñetas iguales con regla y bocetá cada momento.'),
           ('Elegir los planos', 'Usá un plano general para mostrar el lugar, uno medio para la reacción y un detalle para lo importante. Ordenalos según lo que quieras revelar.'),
           ('El color', 'Pintá. El personaje mantiene sus colores en las tres; el fondo puede cambiar para marcar el momento o la emoción.'),
           ('Sombras y gestos', 'Sumá sombras con rayas y líneas que muestren sorpresa o movimiento. Engrosá el contorno de lo más importante.'),
           ('Textos justos', 'Agregá como máximo un texto corto por viñeta, en globos o carteles. Si la imagen ya lo cuenta, no lo escribas.')],
    version='Inventá tu situación y tu personaje. Podés cambiar el orden de los planos si tu historia lo pide.',
    revisa=['Hay tres planos distintos.', 'El personaje se reconoce en todas.', 'La historia se entiende en orden.', 'Los textos son pocos y se leen.', 'La historia es tuya.'],
    detalle='Tapá los textos: ¿qué parte de la historia se sigue entendiendo?')

# ---------- 5.3 Parada bajo la lluvia: atmósfera ----------
def sentado(col, borde):
    pierna = 'M228 206H252V247H263'
    cuerpo = P(pierna, 'none', borde, 10) + P('M218 172Q228 166 238 172L240 211H218Z', col, borde)
    if col != borde:
        cuerpo += P(pierna, 'none', col, 6)
    return cuerpo + C(229, 158, 11, col, borde)
def banco(col, borde):
    return R(196, 212, 68, 7, col, borde) + L(204, 219, 204, 248, borde, 3) + L(216, 219, 216, 248, borde, 3)
def c1():
    return (L(0, 214, 400, 214) + R(18, 60, 80, 154) + R(98, 96, 62, 118) + R(300, 40, 86, 174) + R(176, 112, 108, 10) + L(184, 122, 184, 248, w=4) + L(276, 122, 276, 248, w=4) + banco('none', INK) +
            sentado(PAPEL, INK) + L(120, 120, 120, 250, w=4) + C(120, 114, 9) + L(0, 252, 400, 252))
def c2():
    return (muestras_c(['#18243d', '#2c4468', '#5a789c', '#f2b84b']) + guia('M0 214L400 214M200 214L60 300M200 214L340 300'))
def muestras_c(cols):
    return ''.join(R(150 + i * 28, 14, 24, 24, c, INK, 1) for i, c in enumerate(cols))
def c3():
    return (R(2, 2, 396, 212, '#2c4468', 'none', 0) + R(2, 214, 396, 38, '#4a566b', 'none', 0) + R(2, 252, 396, 46, '#18243d', 'none', 0) + R(18, 60, 80, 154, '#18243d') + R(98, 96, 62, 118, '#223354') + R(300, 40, 86, 174, '#18243d') +
            R(176, 112, 108, 10, '#10172a') + L(184, 122, 184, 248, '#10172a', 4) + L(276, 122, 276, 248, '#10172a', 4) + banco('#10172a', '#10172a') + sentado('#10172a', '#10172a') + L(120, 120, 120, 250, '#10172a', 4) + C(120, 114, 9, '#10172a'))
def c4():
    ventanas = ''.join(R(x, y, 12, 15, '#f2b84b', 'none', 0) for x, y in ((34, 82), (66, 126), (34, 160), (114, 130), (320, 66), (352, 66), (320, 142)))
    halo = E(120, 114, 26, 26, '#5a789c', 'none', 0) + poli([(112, 118), (128, 118), (172, 250), (68, 250)], '#6f85a0', 'none', 0) + C(120, 114, 9, '#ffe3a1') + L(120, 123, 120, 250, '#10172a', 4)
    refl = ''.join(L(x - 12 + (i % 2) * 8, 258 + i * 7, x + 8 + (i % 2) * 8, 258 + i * 7, '#f2b84b', 2.4) for x in (40, 120, 332) for i in range(5))
    return ventanas + halo + refl
def c5():
    return trama(0, 0, 400, 300, 21, 108, '#9fb6d1', .9).replace('<path ', '<path stroke-dasharray="13 17" ') + ''.join(E(x, y, a, 3, 'none', '#9fb6d1', 1) for x, y, a in ((60, 284, 16), (190, 270, 22), (292, 288, 14))) + E(238, 251, 32, 3, '#10172a', 'none', 0)

OBRAS['3'] = dict(
    titulo='La parada bajo la lluvia', capas=[c1, c2, c3, c4, c5],
    que='Un espacio con una atmósfera que se sienta: hora, clima y estado de ánimo.',
    consigna='Representá un lugar y construí su atmósfera con luz, color y detalles del clima.',
    desafio='Unir lo aprendido: espacio, luz, color y textura trabajan juntos para crear un clima.',
    materiales=['Hoja de dibujo n.º 5', 'lápiz y regla', 'témpera, acuarela o pasteles', 'fibra blanca o témpera blanca', 'un pincel fino'],
    pasos=[('El lugar', 'Elegí un lugar público o privado. Dibujá su estructura con planos cercanos y lejanos, y una figura u objeto que muestre el tamaño.'),
           ('El plan de atmósfera', 'Escribí la hora, el clima y la sensación que buscás. Elegí la paleta: tres colores parecidos y uno que contraste. Marcá las líneas del piso.'),
           ('La base', 'Pintá todo con los colores parecidos, cambiando el valor para separar cielo, edificios, piso y figuras.'),
           ('Las fuentes de luz', 'Usá el color de contraste solo donde hay luz. Mostrá qué ilumina cada fuente y cómo se refleja en las superficies.'),
           ('El clima', 'Agregá lluvia, niebla, viento o polvo con trazos finos en una misma dirección, y sus efectos: charcos, reflejos o sombras.')],
    version='Elegí otro lugar y otra atmósfera: una siesta de verano, un recreo, una estación de madrugada o una cocina.',
    revisa=['Se entiende qué lugar es.', 'Se reconoce la hora o el clima.', 'La luz tiene fuentes claras.', 'El contraste se usa poco.', 'La sensación se percibe sin escribirla.'],
    detalle='¿Qué elemento aporta más a la atmósfera? Probá tapándolo.')

# ---------- 5.4 Maqueta de una plaza ----------
def iso(x, y, z=0):
    return (round(238 + (x - y) * .86), round(120 + (x + y) * .5 - z))
def cara(pts, col):
    return poli([iso(*p) for p in pts], col)
def planta(c):
    return (R(60, 40, 280, 220, c.get('base', PAPEL)) + P('M60 150H340M200 40V260', s=c.get('camino', INK), w=16 if c else 2) + C(200, 150, 38, c.get('centro', PAPEL)) +
            ''.join(C(x, y, 20, c.get('arbol', PAPEL)) for x, y in ((100, 82), (140, 100), (296, 220), (260, 76))) + R(86, 196, 58, 18, c.get('banco', PAPEL)) + R(252, 118, 18, 52, c.get('banco', PAPEL)))
def e1():
    return planta({}) + T(200, 286, 'PLANTA (vista desde arriba)', 12)
def e2():
    arb = ''.join(L(x, 220, x, 196, '#6b4226', 5) + C(x, 182, 22, '#7aa866') for x in (92, 148, 300))
    return (R(2, 2, 396, 296, PAPEL, 'none', 0) + L(30, 220, 370, 220, w=2) + arb + R(180, 196, 42, 8, '#b5794a') + L(186, 204, 186, 220) + L(216, 204, 216, 220) + R(236, 140, 8, 80, '#8b898c') + R(250, 186, 36, 34, '#d99a3c') +
            L(386, 160, 386, 220) + L(380, 160, 392, 160) + L(380, 220, 392, 220) + T(372, 150, '6 cm', 11, b=False) + T(200, 286, 'VISTA DE FRENTE (alturas)', 12))
BASE = [(-90, -20), (110, -20), (110, 160), (-90, 160)]
def e3():
    return (R(2, 2, 396, 296, PAPEL, 'none', 0) + cara([(x, y, 0) for x, y in BASE], '#c9a06c') + cara([(-90, 160, 0), (110, 160, 0), (110, 160, -14), (-90, 160, -14)], '#a67f4e') + cara([(110, -20, 0), (110, 160, 0), (110, 160, -14), (110, -20, -14)], '#8a6538') +
            cara([(-90, 55, 0), (110, 55, 0), (110, 82, 0), (-90, 82, 0)], '#ecdfc2') + cara([(0, -20, 0), (27, -20, 0), (27, 160, 0), (0, 160, 0)], '#ecdfc2'))
def prisma(x, y, a, b, h, col, col2, col3):
    return cara([(x, y + b, 0), (x + a, y + b, 0), (x + a, y + b, h), (x, y + b, h)], col2) + cara([(x + a, y, 0), (x + a, y + b, 0), (x + a, y + b, h), (x + a, y, h)], col3) + cara([(x, y, h), (x + a, y, h), (x + a, y + b, h), (x, y + b, h)], col)
def e4():
    return prisma(-66, 112, 50, 16, 14, '#d99a3c', '#b57a25', '#965f14') + prisma(64, 6, 16, 44, 14, '#d99a3c', '#b57a25', '#965f14') + prisma(4, 56, 20, 20, 34, '#d4d1cb', '#a09da0', '#77757a')
def arbolito(x, y):
    a, b = iso(x, y, 0), iso(x, y, 28)
    return L(a[0], a[1], b[0], b[1], '#6b4226', 4) + C(b[0], b[1] - 8, 14, '#5f8a55')
def e5():
    return arbolito(-60, 8) + arbolito(-12, 8) + arbolito(95, -2) + arbolito(45, 140)
def e6():
    pasto = [[(-90, -20), (0, -20), (0, 55), (-90, 55)], [(27, 82), (110, 82), (110, 160), (27, 160)]]
    s = ''
    for i, z in enumerate(pasto):
        pts = [iso(x, y) for x, y in z]; d = 'M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'Z'
        s += clip(f'pa{i}', d, puntos(min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts), 220, None, '#4f7a40', 1.2, 5 + i))
    for x, y in ((-55, 60), (100, 130)):
        a, b = iso(x, y), iso(x, y, 16)
        s += L(a[0], a[1], b[0], b[1], w=2) + C(b[0], b[1] - 4, 4, '#3b3a48')
    return s + e5() + R(14, 14, 150, 28, '#fff') + T(89, 33, 'PLAZA DEL ENCUENTRO', 11)

OBRAS['4'] = dict(
    titulo='La maqueta de una plaza', capas=[e1, e2, e3, e4, e5, e6],
    que='Una maqueta de una plaza, diseñada primero en planta y vista y construida después.',
    consigna='Diseñá una plaza en planta y vista de frente, y construí su maqueta respetando esas medidas.',
    desafio='Pasar de dos a tres dimensiones respetando medidas: lo que dibujás tiene que poder construirse.',
    materiales=['Cartón firme para la base', 'cartulinas y cartón fino', 'regla, lápiz, tijera y pegamento', 'témpera o papeles de colores', 'palitos, tapitas y materiales reciclados'],
    pasos=[('La planta', 'Dibujá en papel, con medidas, la plaza vista desde arriba: caminos, centro, árboles y bancos. Pensá para quién es y por dónde se camina.'),
           ('La vista de frente', 'Dibujá lo mismo mirado de frente para decidir las alturas. Anotá cuántos centímetros tiene cada cosa y mantené la misma proporción.'),
           ('La base', 'Cortá el cartón y pasá la planta con regla. Pegá o pintá los caminos antes de levantar nada. Si usás un elemento filoso, pedí ayuda a un adulto.'),
           ('Los volúmenes', 'Armá bancos y monumento con cartulina: dibujá las caras, dejá pestañas, plegá y pegá. Comprobá las medidas antes de fijarlos.'),
           ('Armado', 'Hacé los árboles y pegá cada cosa en su lugar de la planta. Verificá que los caminos queden libres y que todo se sostenga.'),
           ('Escala y terminación', 'Sumá texturas, faroles o figuras para que se entienda el tamaño. Limpiá restos de pegamento y poné el nombre de la plaza.')],
    version='Diseñá la plaza que haría falta en tu barrio: elegí qué tiene, cómo se distribuye y para quién.',
    revisa=['La maqueta respeta la planta.', 'Las alturas son proporcionadas.', 'Se puede imaginar a alguien caminando.', 'Las piezas están firmes.', 'Guardaste la planta y la vista.', 'El diseño responde a una necesidad.'],
    detalle='¿Qué tuviste que cambiar cuando pasaste del dibujo a la maqueta?')
