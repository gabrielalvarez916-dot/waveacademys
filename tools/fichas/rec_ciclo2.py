"""3º a 6º: más variedad para Lengua, Inglés y Matemática."""
from base import *
from registro import recurso
from comun import *

def tema(L): return plano_txt(L.nombre).lower()
def rens(n, alto=9): return f'<div class="renglon" style="height:{alto}mm"></div>' * n
def preg(t, n=2): return f'<p class="pregunta">{esc(t)}</p>' + rens(n)

def nuevo(nombre, mats, familia, prioridad, orden, adulto, cuerpo, verbo='escribir'):
    def f(L):
        if L.grado < 3: return None
        return Act(nombre, verbo, orden, adulto.format(tema=tema(L)), cuerpo(L))
    recurso(nombre, mats, (2,), familia, prioridad)(f)

def vinetas(L):
    h = ''
    for i in range(4):
        x, y = 4 + (i % 2) * 346, 4 + (i // 2) * 190
        h += caja(x, y, 336, 182, 6) + f'<ellipse cx="{x+100}" cy="{y+42}" rx="88" ry="30" fill="#fff" stroke="#111" stroke-width="2"/>' + f'<ellipse cx="{x+240}" cy="{y+80}" rx="86" ry="28" fill="#fff" stroke="#111" stroke-width="2"/>' + txt(x + 18, y + 170, i + 1, 14)
    return svg(690, 382, h)

def cuadros(titulos, alto=150, cols=2):
    def f(L):
        an = (690 - (cols - 1) * 10) / cols; h = ''
        for i, t in enumerate(titulos):
            x, y = (i % cols) * (an + 10) + 2, (i // cols) * (alto + 10) + 4
            h += caja(x, y, an - 4, alto, 10) + texto_fit(x + an / 2, y + 26, t, an - 24, 15) + ''.join(renglon(x + 14, y + 66 + j * 32, x + an - 20) for j in range(int((alto - 56) // 32)))
        return svg(690, ((len(titulos) + cols - 1) // cols) * (alto + 10) + 6, h)
    return f

def red(centro_de, n=6):
    def f(L):
        c = (vocab(L, 12) or [tema(L).upper()[:14]])[0]
        pos = [(120, 50), (345, 40), (570, 50), (120, 250), (345, 262), (570, 250)][:n]; h = ''
        for x, y in pos: h += linea(345, 150, x, y, 2) 
        for x, y in pos: h += caja(x - 100, y - 30, 200, 60, 28)
        h += caja(240, 118, 210, 66, 14, relleno='#eee') + texto_fit(345, 160, c, 190, 24)
        return f'<p class="pregunta">{esc(centro_de)}</p>' + svg(690, 300, h)
    return f

LEN = ['lengua']
nuevo('len-historieta-con-globos', LEN, 'historieta', 2, 'Convertí el relato en historieta.', 'cuatro viñetas sobre el texto o el tema «{tema}», con diálogo en los globos.', vinetas, 'dibujar')
nuevo('len-entrevista-al-personaje', LEN, 'entrevistar', 2, 'Entrevistá a un personaje.', 'elige un personaje o autor ligado a «{tema}», inventa tres preguntas y contesta como si fuera él.', lambda L: ''.join(preg(f'Pregunta {i} y su respuesta', 3) for i in (1, 2, 3)))
nuevo('len-otro-final', LEN, 'reescribir', 2, 'Escribí otro final.', 'toma un relato visto en «{tema}» y le cambia el final sin cambiar los personajes.', lambda L: preg('¿Qué parte vas a cambiar?', 2) + preg('Mi final', 8))
nuevo('len-red-de-palabras', LEN, 'asociar', 2, 'Armá una red de palabras.', 'palabras que se relacionen con la del centro; después elige dos y las usa en una oración.', lambda L: red('Completá con palabras relacionadas.')(L) + preg('Una oración con dos de ellas:', 2))
nuevo('len-sinonimos-y-antonimos', LEN, 'comparar-palabras', 2, 'Buscá parecidas y contrarias.', 'elige tres palabras importantes de «{tema}». Puede usar diccionario.', cuadros(['Palabra 1', 'Palabra 2', 'Palabra 3', 'Un sinónimo', 'Un sinónimo', 'Un sinónimo', 'Un antónimo', 'Un antónimo', 'Un antónimo'], 100, 3))
nuevo('len-clases-de-palabras', LEN, 'clasificar-palabras', 2, 'Cazá palabras en un texto.', 'busca un texto sobre «{tema}» (libro, revista o la lección) y saca palabras de cada clase.', cuadros(['Sustantivos', 'Adjetivos', 'Verbos'], 250, 3))
nuevo('len-recomendacion', LEN, 'recomendar', 2, 'Recomendá una lectura.', 'puede ser cualquier texto leído en relación con «{tema}».', lambda L: preg('Título y autor', 1) + preg('¿De qué trata? (sin contar el final)', 4) + preg('Lo recomiendo porque…', 3))
nuevo('len-escribir-un-dialogo', LEN, 'dialogar-escrito', 2, 'Escribí un diálogo.', 'dos personajes conversan sobre algo de «{tema}». Que use la raya de diálogo.', lambda L: preg('¿Quiénes hablan y dónde están?', 1) + ''.join(f'<p class="pregunta">—</p>{rens(1)}' for _ in range(7)))
nuevo('len-describir-con-detalle', LEN, 'describir', 2, 'Describí con los sentidos.', 'elige un lugar o personaje de «{tema}» y lo describe sin nombrarlo hasta el final.', cuadros(['Lo que se ve', 'Lo que se oye', 'Lo que se huele', 'Lo que se siente'], 150))

ING = ['ingles']
nuevo('en-comic-en-ingles', ING, 'historieta', 2, 'Armá un cómic en inglés.', 'usa en los globos frases y palabras de la lección («{tema}»).', vinetas, 'dibujar')
nuevo('en-red-de-vocabulario', ING, 'asociar', 2, 'Armá una red de palabras.', 'palabras en inglés relacionadas con la del centro.', red('Write words in English.'))
nuevo('en-mi-diccionario', ING, 'registrar-vocabulario', 2, 'Armá tu diccionario ilustrado.', 'en cada cuadro una palabra nueva de «{tema}», un dibujo chico y una oración en inglés.', cuadros(['Word 1', 'Word 2', 'Word 3', 'Word 4', 'Word 5', 'Word 6'], 150, 3))
nuevo('en-entrevista-en-ingles', ING, 'entrevistar', 2, 'Entrevistá a alguien en inglés.', 'prepara tres preguntas en inglés sobre «{tema}», se las hace a alguien y anota la respuesta.', lambda L: ''.join(preg(f'Question {i}', 1) + preg('Answer', 1) for i in (1, 2, 3)))
nuevo('en-dos-columnas', ING, 'clasificar-palabras', 2, 'Ordená tu vocabulario.', 'inventa dos grupos para clasificar las palabras de «{tema}», les pone nombre en inglés y las ubica.', cuadros(['Group 1:', 'Group 2:'], 250))
nuevo('en-mensaje-corto', ING, 'producir', 2, 'Escribí un mensaje en inglés.', 'un mensaje de tres o cuatro oraciones usando lo de «{tema}».', lambda L: preg('To:', 1) + preg('Message:', 5) + preg('From:', 1))

MA = ['matematica']
nuevo('mate-explicar-como-lo-pense', MA, 'explicar', 2, 'Explicá cómo lo pensaste.', 'que invente o elija una situación de «{tema}», la resuelva y explique los pasos.', lambda L: preg('Mi situación', 2) + '<p class="pregunta">La resuelvo acá:</p><div class="cuadricula alta"></div>' + preg('Primero… Después… Al final…', 3))
nuevo('mate-dos-caminos', MA, 'estrategias', 2, 'Resolvé de dos maneras.', 'una misma situación de «{tema}» resuelta con dos estrategias distintas.', lambda L: preg('La situación', 2) + '<p class="pregunta">Camino 1</p><div class="cuadricula media"></div><p class="pregunta">Camino 2</p><div class="cuadricula media"></div>' + preg('¿Cuál te resultó más corto? ¿Por qué?', 2))
nuevo('mate-donde-se-usa', MA, 'aplicar-a-la-vida', 2, 'Buscá dónde se usa.', 'busca en casa un ejemplo real relacionado con «{tema}» (envases, boletas sin datos personales, recetas, mapas).', lambda L: preg('¿Dónde lo encontraste?', 2) + '<p class="pregunta">Dibujalo o copiá los datos:</p><div class="cuadricula media"></div>' + preg('Una pregunta que se pueda contestar con esos datos, y su respuesta:', 4))
