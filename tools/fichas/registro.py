"""Banco de recursos: cada recurso dice para qué materias y ciclos sirve. Devuelve una actividad (Act) o None si la lección no le da datos."""
BANCO = []
def recurso(nombre, materias, ciclos, familia, prioridad=1):
    """materias: 'todas' o lista; ciclos: (1,), (2,) o (1,2); familia: lo que hace el chico (no se repite en una misma ficha);
    prioridad: 3 = propio del tema de la lección, 2 = propio de la materia, 1 = general, 0 = relleno."""
    def deco(f):
        BANCO.append(dict(nombre=nombre, materias=materias, ciclos=ciclos, familia=familia, prioridad=prioridad, f=f))
        return f
    return deco
