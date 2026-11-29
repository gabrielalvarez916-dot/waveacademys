from dibujo import *

OBRAS = {}

def escamas(x0, y0, x1, y1, a=14, s=INK, w=1.2):
    d = ''
    for f, y in enumerate(range(y0, y1, a - 3)):
        for x in range(x0 + (f % 2) * (a // 2), x1, a):
            d += f'M{x} {y}q{a/2:g} {a*.75:g} {a} 0'
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}"/>'

def rayitas(x0, y0, x1, y1, n, largo=9, ang=90, var=25, s=INK, w=1.2, semilla=2):
    az = random.Random(semilla); d = ''
    for _ in range(n):
        x, y = az.uniform(x0, x1), az.uniform(y0, y1); a = math.radians(ang + az.uniform(-var, var))
        d += f'M{x:.0f} {y:.0f}l{math.cos(a)*largo:.0f} {math.sin(a)*largo:.0f}'
    return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round"/>'

# ---------- 4.1 Búho de texturas ----------
CUERPO = 'M200 52C132 52 118 112 124 162C130 224 160 254 200 254C240 254 270 224 276 162C282 112 268 52 200 52Z'
ALA_I = 'M128 132C98 164 108 220 154 236C140 200 138 166 128 132Z'
ALA_D = 'M272 132C302 164 292 220 246 236C260 200 262 166 272 132Z'
PANZA = 'M200 146C168 148 156 186 164 216Q200 250 236 216C244 186 232 148 200 146Z'
CABEZA = 'M138 92Q146 62 200 74Q254 62 262 92Q266 140 200 142Q134 140 138 92Z'
def ojos():
    return C(172, 104, 22, '#fff') + C(228, 104, 22, '#fff') + C(174, 106, 9, INK) + C(226, 106, 9, INK) + poli([(190, 118), (210, 118), (200, 136)], '#e2902f')
def rama():
    return P('M20 262Q140 246 220 262T390 250L392 268Q300 284 220 276T20 280Z', '#8a6a4a')
def a1():
    return rama() + P(CUERPO, PAPEL) + P(ALA_I, PAPEL) + P(ALA_D, PAPEL) + P(PANZA, PAPEL) + P(CABEZA, PAPEL) + poli([(146, 82), (138, 40), (172, 64)], PAPEL) + poli([(254, 82), (262, 40), (228, 64)], PAPEL) + ojos()
def a2():
    s = ''
    nombres = ['corteza', 'tela', 'hoja', 'malla']
    for i, n in enumerate(nombres):
        x, y = 14, 10 + i * 56
        dentro = [rayitas(x, y, x + 36, y + 34, 40, 8, 90, 15), trama(x, y, x + 40, y + 40, 5, 0) + trama(x, y, x + 40, y + 40, 5, 90), L(x, y + 40, x + 40, y) + trama(x, y, x + 40, y + 40, 7, 20), escamas(x, y, x + 40, y + 40, 10)][i]
        s += R(x, y, 38, 38, '#fff', INK, 1) + clip(f'm{i}', f'M{x} {y}h38v38h-38Z', dentro) + T(x + 19, y + 49, n, 9, b=False)
    return ayuda(s)
def a3():
    return (P(CUERPO, '#c9a06c') + clip('cu', CUERPO, rayitas(115, 50, 285, 258, 320, 10, 90, 20, '#6b4a2a')) + P(CABEZA, '#e6cfa6') + clip('ca', CABEZA, rayitas(134, 68, 266, 142, 90, 8, 100, 60, '#a07c50')) + ojos())
def a4():
    return (P(PANZA, '#f0e2c4') + clip('pz', PANZA, escamas(150, 150, 250, 250, 16, '#8a6a4a')) + P(ALA_I, '#8a5a38') + clip('ai', ALA_I, escamas(94, 134, 160, 240, 14, '#f0e2c4')) +
            P(ALA_D, '#8a5a38') + clip('ad', ALA_D, escamas(240, 134, 306, 240, 14, '#f0e2c4')) + poli([(146, 82), (138, 40), (172, 64)], '#8a5a38') + poli([(254, 82), (262, 40), (228, 64)], '#8a5a38') + rama() + clip('rm', 'M20 262Q140 246 220 262T390 250L392 268Q300 284 220 276T20 280Z', ondas(20, 258, 392, 282, 6, '#4a3320', 1.2, 24)))
def a5():
    patas = ''.join(P(f'M{x} 248v18M{x-8} 266l8 -8l8 8', s='#e2902f', w=4) for x in (178, 222))
    return (R(2, 70, 396, 160, 'none', 'none', 0) + C(338, 62, 30, '#f7efc9', 'none', 0) + puntos(4, 66, 396, 240, 120, lambda x, y: 0 if (x - 200) ** 2 / 8100 + (y - 150) ** 2 / 12100 < 1.3 else 1, '#2f4a6b', 1.4, 3) + patas)

OBRAS['1'] = dict(
    titulo='Un búho hecho de texturas', capas=[a1, a2, a3, a4, a5],
    que='Un animal cuyo cuerpo se construye con texturas distintas.',
    consigna='Creá un animal usando texturas visuales y texturas calcadas de superficies reales.',
    desafio='Elegir qué textura le sirve a cada parte para que parezca pluma, piel o escama.',
    materiales=['Hoja de dibujo n.º 5', 'hojas finas para calcar texturas', 'crayón o lápiz 6B', 'fibras', 'tijera y pegamento'],
    pasos=[('La silueta', 'Elegí un animal y dibujalo grande, dividido en partes claras: cuerpo, cabeza, alas o patas. Sumá dónde está apoyado.'),
           ('Recolectar texturas', 'Poné una hoja fina sobre distintas superficies y frotá con el crayón. Juntá al menos cuatro muestras diferentes y anotá de dónde salió cada una.'),
           ('El cuerpo', 'Resolvé las dos partes más grandes: recortá tus muestras y pegalas, o imitá la textura con líneas. Dejá el contorno limpio.'),
           ('Las partes', 'Usá una textura distinta en alas, panza y apoyo. Poné texturas grandes al lado de otras chicas para que no se confundan.'),
           ('Terminación', 'Sumá un fondo tranquilo, con poca textura, para que el animal se destaque. Repasá los contornos que se perdieron.')],
    version='Elegí otro animal: un pez, un lagarto, un zorro o uno inventado, y tus propias superficies.',
    revisa=['Hay al menos cuatro texturas distintas.', 'Cada parte del animal se distingue.', 'Usaste texturas de superficies reales.', 'El fondo no compite con la figura.', 'Tu animal es distinto del ejemplo.'],
    detalle='¿Qué textura te sorprendió al pasarla al papel?')

# ---------- 4.2 Paisaje en collage y frotage ----------
C1 = 'M0 128L58 82L104 118L176 60L246 124L300 92L400 140V300H0Z'
C2 = 'M0 170Q80 130 168 168T330 154L400 166V300H0Z'
C3 = 'M0 214Q120 186 230 220T400 206V300H0Z'
LAGO = 'M96 246Q170 224 272 244Q320 262 236 274Q120 284 96 246Z'
def b1():
    return ''.join(P(d, PAPEL) for d in (C1, C2, C3, LAGO)) + C(322, 52, 26) + L(66, 262, 66, 196, w=4) + E(66, 184, 22, 34)
def b2():
    return muestras_tex()
def muestras_tex():
    s = ''
    for i in range(4):
        x = 8 + i * 46
        dentro = [rayitas(x, 8, x + 40, 42, 36, 9, 90, 10, '#3d5a44'), escamas(x, 8, x + 42, 46, 10, '#7a4a2a'), puntos(x, 8, x + 40, 44, 70, None, '#2f4a6b', 1, 4), trama(x, 8, x + 40, 46, 5, 45, '#6b4a2a')][i]
        s += R(x, 8, 40, 36, ['#bcd3b8', '#e0bd9a', '#c3d6e6', '#d8c39a'][i], INK, 1) + clip(f't{i}', f'M{x} 8h40v36h-40Z', dentro)
    return s
def b3():
    return (R(2, 2, 396, 184, '#dbe9f0', 'none', 0) + C(322, 52, 26, PAPEL) + P(C1, '#a9a3bd') + clip('k1', C1, trama(0, 55, 400, 180, 7, 60, '#6f688c')) + P(C2, '#bcd3b8') + clip('k2', C2, rayitas(0, 130, 400, 230, 300, 10, 90, 12, '#4f7a58')))
def b4():
    return (P(C3, '#d8c39a') + clip('k3', C3, trama(0, 186, 400, 300, 9, 35, '#a07c50') + trama(0, 186, 400, 300, 9, 145, '#a07c50')) + P(LAGO, '#9fc3dd') + clip('kl', LAGO, ondas(90, 236, 330, 282, 8, '#2f4a6b')))
def b5():
    return (C(322, 52, 26, '#f0b03c') + L(66, 262, 66, 196, '#5c3d24', 6) + E(66, 184, 22, 34, '#3d6b48') + clip('ar', 'M44 184a22 34 0 1 0 44 0a22 34 0 1 0 -44 0', escamas(42, 150, 92, 222, 11, '#bcd3b8')) +
            rayitas(310, 282, 392, 297, 60, 16, 270, 18, '#3d6b48', 1.8, 9) + ''.join(P(f'M{x} {y}q8 -8 16 0q8 -8 16 0', w=1.6) for x, y in ((118, 54), (162, 38))))

OBRAS['2'] = dict(
    titulo='Paisaje en collage', capas=[b1, b2, b3, b4, b5],
    que='Un paisaje armado con papeles, recortes y texturas calcadas.',
    consigna='Construí un paisaje de varios planos combinando frotage para las texturas, collage para las formas y dibujo para unirlas.',
    desafio='Combinar tres técnicas en una sola obra sin que se vea como partes sueltas.',
    materiales=['Cartulina de base', 'revistas, papeles usados y telas', 'hojas finas y crayones', 'tijera y pegamento', 'fibra negra'],
    pasos=[('El boceto de planos', 'En la base, dibujá suave un paisaje dividido en tres o cuatro franjas grandes, más una o dos figuras. Esos serán tus moldes.'),
           ('El banco de materiales', 'Calcá texturas y buscá papeles y telas. Separalos por color y probá cuáles van lejos (más suaves) y cuáles cerca (más marcados).'),
           ('Los planos de atrás', 'Calcá cada molde en tu material, recortalo y pegalo de atrás hacia adelante, tapando un poco el borde del anterior.'),
           ('Los planos de adelante', 'Pegá lo cercano con las texturas más grandes y notorias. Podés rasgar un borde en lugar de cortarlo para que cambie.'),
           ('Unir con dibujo', 'Con fibra o crayón sumá árboles, pastos o aves que crucen de un recorte a otro. Eso une las técnicas.')],
    version='Elegí un paisaje que conozcas o uno imaginado, y materiales que tengas en casa.',
    revisa=['Hay frotage, collage y dibujo.', 'Los planos se ordenan de atrás hacia adelante.', 'Las texturas cercanas se notan más.', 'El dibujo une los recortes.', 'Todo está bien pegado.'],
    detalle='¿Dónde se nota más la unión entre dos técnicas y cómo la resolviste?')

# ---------- 4.3 Un barrio sobre cartón ----------
KRAFT = '#b98d5f'
EDIF = [(34, 130, 58, 128), (94, 96, 66, 162), (162, 150, 74, 108), (238, 114, 56, 144), (296, 140, 70, 118)]
def c1():
    return poli([(8, 20), (390, 10), (394, 286), (14, 292)], KRAFT) + ondas(30, 276, 130, 282, 8, "#9c7248") + L(250, 14, 256, 120, "#a87d52", 3)
c1.a_color = True
def c2():
    s = ''
    for i, (n, d) in enumerate((('témpera', R(22, 28, 36, 30, '#fff', INK, 1)), ('fibra', R(70, 28, 36, 30, KRAFT, INK, 1) + L(74, 52, 102, 34, w=4)), ('lápiz', R(118, 28, 36, 30, KRAFT, INK, 1) + clip('lp', 'M120 30h32v26h-32Z', trama(122, 32, 150, 54, 4, 40, '#6b6b6b', .7))), ('recorte', R(166, 28, 36, 30, '#7fa3b8', INK, 1)))):
        s += d + T(40 + i * 48, 70, n, 9, b=False)
    return ayuda(s) + L(14, 258, 392, 256) + ''.join(R(x, y, a, b) for x, y, a, b in EDIF)
def c3():
    cols = ['#f1ead9', '#c4553d', '#2f5f6f', '#f1ead9', '#d99a3c']
    return ''.join(R(x, y, a, b, c) for (x, y, a, b), c in zip(EDIF, cols)) + poli([(30, 132), (63, 102), (96, 132)], '#3a2c2a') + poli([(160, 152), (199, 120), (238, 152)], '#3a2c2a') + poli([(15, 258), (392, 256), (393, 286), (16, 291)], '#57504a')
def c4():
    s = ''
    for x, y, a, b in EDIF:
        for yy in range(y + 16, y + b - 34, 28):
            for xx in range(x + 10, x + a - 14, 22):
                s += R(xx, yy, 12, 16, '#2a2a33' if (xx + yy) % 3 else '#fff3b8', w=1.2)
        s += R(x + a // 2 - 8, y + b - 24, 16, 24, '#6b4226')
    return s + clip('lad', 'M94 96h66v162H94Z', escamas(94, 98, 164, 250, 12, '#8a3524', .8)) + clip('mad', 'M296 140h70v118h-70Z', trama(296, 140, 366, 258, 8, 90, '#a8701f'))
def c5():
    cables = P('M12 62Q150 100 389 48', w=1.2) + P('M12 74Q170 114 389 62', w=1.2)
    arbol = L(377, 272, 377, 238, '#3a2c2a', 4) + C(377, 228, 12, '#5f8a55')
    return cables + arbol + ''.join(R(x, 272, 26, 5, '#f1ead9', 'none', 0) for x in range(40, 340, 64)) + C(60, 34, 18, '#f1ead9')
OBRAS['3'] = dict(
    titulo='Mi barrio sobre cartón', capas=[c1, c2, c3, c4, c5],
    que='Una obra de un barrio pintada y armada sobre cartón reciclado.',
    consigna='Creá un barrio usando el cartón como soporte y dejando que su color forme parte de la obra.',
    desafio='Trabajar sobre un soporte distinto: hay que probar qué materiales funcionan antes de usarlos.',
    materiales=['Un cartón limpio y plano', 'témpera o acrílico', 'fibras y lápices', 'papeles y recortes', 'pegamento'],
    pasos=[('El soporte', 'Elegí un cartón sin grasa. Mirá su color, sus marcas y su borde. Decidí qué parte va a quedar sin pintar y recortalo del tamaño que quieras.'),
           ('Pruebas y dibujo', 'En una esquina o en un sobrante, probá cada material: cuánto cubre, si se corre, si se pega. Después dibujá las construcciones de tu barrio.'),
           ('Las formas grandes', 'Pintá o pegá las paredes, los techos y la calle. Dejá el cartón visible en el cielo: ese color ya es parte de la obra.'),
           ('Aberturas y materiales', 'Agregá puertas y ventanas. Diferenciá una pared de ladrillo, una de madera y una lisa con textura dibujada o pegada.'),
           ('La vida del barrio', 'Sumá cables, árboles, carteles o lo que haga reconocible tu cuadra. Revisá que lo pegado no se despegue.')],
    version='Hacé tu cuadra, el camino a la escuela o un barrio inventado, con los comercios y detalles que elijas.',
    revisa=['El color del cartón participa de la obra.', 'Probaste los materiales antes de usarlos.', 'Se distinguen distintas superficies.', 'Hay detalles que hacen único el barrio.', 'Nada se despega ni quedó húmedo.'],
    detalle='¿Qué material no funcionó como esperabas sobre el cartón?')

# ---------- 4.4 Retrato en capas ----------
PERFIL = 'M150 286V236Q108 214 104 160Q100 76 180 50Q262 34 280 104L282 132L304 170L282 178Q286 190 278 194Q286 204 276 210Q282 238 252 244L228 242V286Z'
def d1():
    return P(PERFIL, PAPEL) + R(20, 20, 360, 262)
def d2():
    return guia('M112 112Q190 84 280 118M104 168Q200 140 296 168M122 214Q200 200 276 214') + ayuda(''.join(T(x, y, t, 12, b=False) for x, y, t in ((192, 92, 'lo que pienso'), (200, 142, 'mis lugares'), (200, 192, 'lo que hago'))))
def d3():
    return R(20, 20, 360, 262, '#e9ddc4') + puntos(24, 24, 376, 278, 260, None, '#c4a878', 1.1, 12) + clip('marco', 'M20 20H380V282H20Z', trama(20, 20, 380, 282, 34, 20, '#d5c29c', 2)) + P(PERFIL, '#fff')
def d4():
    dentro = (R(100, 40, 220, 76, '#2f4a6b', 'none', 0) + puntos(100, 40, 310, 114, 90, None, '#f7efc9', 1.3, 6) +
              P('M96 118Q190 84 300 122V170Q200 140 96 168Z', '#8fae7a', w=1) + poli([(140, 150), (140, 128), (158, 114), (176, 128), (176, 148)], '#e6c26a', w=1) + poli([(196, 142), (196, 112), (222, 112), (222, 142)], '#c4553d', w=1) +
              P('M96 168Q200 140 306 170V216Q200 200 96 214Z', '#d99a3c', w=1) + escamas(100, 170, 306, 212, 14, '#8a5a1f', 1) + P('M96 214Q200 200 306 216V290H96Z', '#6f4f6f', w=1) + ondas(100, 224, 300, 286, 12, '#e9ddc4'))
    return clip('pf', PERFIL, dentro) + P(PERFIL, 'none', w=2.4)
def d5():
    nota = C(338, 214, 9, INK) + L(346, 214, 346, 170, w=3) + P('M346 170q16 4 14 20', w=3)
    lapiz = poli([(318, 94), (328, 102), (362, 62), (352, 54)], '#e6c26a', w=1.4) + poli([(318, 94), (328, 102), (312, 112)], '#e9dcc0', w=1.4) + poli([(352, 54), (362, 62), (368, 55), (358, 47)], '#c4553d', w=1.4)
    hojita = P('M316 150Q332 122 366 124Q356 154 316 150Z', '#8fae7a') + L(310, 156, 354, 131, w=1.4)
    return P(PERFIL, 'none', w=5) + lapiz + hojita + nota + R(30, 240, 84, 28, '#fff') + T(72, 259, 'SOY ESTO', 13)
OBRAS['4'] = dict(
    titulo='Autorretrato de perfil en capas', capas=[d1, d2, d3, d4, d5],
    que='Una obra de técnica mixta: tu perfil, lleno de capas que hablan de vos.',
    consigna='Creá un autorretrato de perfil donde cada capa cuente algo de vos, combinando al menos tres técnicas distintas.',
    desafio='Planificar el orden de las capas y que todas cuenten algo sobre una misma idea.',
    materiales=['Cartón o cartulina gruesa', 'témpera', 'papeles, telas y recortes', 'fibras y crayones', 'tijera y pegamento', 'una foto de tu perfil o alguien que lo trace'],
    pasos=[('El perfil', 'Dibujá tu perfil grande: podés calcarlo desde una foto o pedir que marquen tu sombra en la pared y después reducirlo. Recortá un molde.'),
           ('El plan de capas', 'Dividí el interior en tres o cuatro zonas y anotá qué cuenta cada una: lo que pensás, tus lugares, lo que te gusta hacer. Elegí una técnica para cada zona.'),
           ('El fondo', 'Hacé el fondo primero, con colores suaves y una textura, y dejalo secar. Volvé a marcar el perfil.'),
           ('El interior', 'Resolvé cada zona con su técnica, de arriba hacia abajo. Usá una paleta que se repita para que se vean como una sola obra.'),
           ('La capa final', 'Sumá pocos elementos que salgan del perfil, un contorno fuerte y un título. Dejá secar acostado.')],
    version='Elegí qué querés contar y qué no. No hace falta poner datos personales: podés usar símbolos.',
    revisa=['Hay al menos tres técnicas.', 'Cada zona cuenta algo y se distingue.', 'El perfil se reconoce.', 'Los colores unen la obra.', 'Las capas están secas y firmes.'],
    detalle='¿Qué capa dice más de vos y por qué elegiste esa técnica?')
