"""Opciones, clasificar, ordenar y el intruso se guardan mezclados."""
import random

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
    if '[[memorama]]' in q['p']:
        # el memorama forma las parejas por posición: la derecha va en el mismo orden que la izquierda (las tarjetas se mezclan en pantalla)
        q['o']['derecha'] = [q['r']['pares'][x] for x in q['o']['izquierda']]
        return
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

