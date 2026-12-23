#!/usr/bin/env python3
"""Arma la base del consultorio con tus reglas y prueba filas contra ella.

  python3 turnos.py crear                    deja trabajo/consultorio.db con tus reglas
  python3 turnos.py filas [REGLAS [FILAS]]   prueba cada fila en una base recién armada
  python3 turnos.py reglas [REGLAS]          prueba las reglas 1 a 9 con filas al azar
  python3 turnos.py completo                 lo que mira check.sh: las dos cosas

Sin nombres de archivo usa trabajo/reglas.sql y trabajo/filas.sql.
Sale con 0 si todo dio lo previsto, con 1 si algo no, con 2 si no pudo leer algo.
"""
import random
import re
import sqlite3
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / 'trabajo'
CLASES = ('PRIMARY KEY', 'NOT NULL', 'UNIQUE', 'CHECK', 'FOREIGN KEY', 'STRICT')
TABLAS = ('sillon', 'paciente', 'turno')


class NoSeLee(Exception):
    pass


def leer(ruta):
    try:
        return Path(ruta).read_text(encoding='utf-8')
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f'No pude leer {ruta}: {error}. ¿Corriste preparar.sh?') from None


def armar(reglas, donde=':memory:', con_datos=True):
    """Base nueva con las reglas y, si se pide, los datos de base.sql."""
    texto = leer(reglas)
    base = sqlite3.connect(donde, isolation_level=None)
    base.execute('PRAGMA foreign_keys = ON')
    try:
        base.executescript(texto)
    except sqlite3.Error as error:
        raise NoSeLee(f'{reglas}: la base no entendió las tablas: {error}') from None
    hay = {fila[0] for fila in base.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    faltan = [tabla for tabla in TABLAS if tabla not in hay]
    if faltan:
        raise NoSeLee(f'{reglas}: falta la tabla {faltan[0]}')
    if con_datos:
        for renglon in leer(AQUI / 'base.sql').splitlines():
            if renglon.startswith('INSERT'):
                try:
                    base.execute(renglon)
                except sqlite3.Error as error:
                    raise NoSeLee(f'{reglas}: tus reglas no dejan entrar un dato que el '
                                  f'consultorio ya tiene.\n  {renglon}\n  {error}') from None
    return base


def que_la_freno(base, error):
    """La clase de restricción que nombra el mensaje, o None si es otro error."""
    texto = str(error)
    if texto.startswith('UNIQUE constraint failed: '):
        # SQLite dice UNIQUE también cuando se repite una clave primaria.
        columnas = {parte.strip() for parte in texto.split(': ', 1)[1].split(',')}
        tabla = next(iter(columnas)).split('.')[0]
        clave = {f'{tabla}.{c[1]}' for c in base.execute(f'PRAGMA table_info("{tabla}")') if c[5]}
        return 'PRIMARY KEY' if columnas == clave else 'UNIQUE'
    for clase in ('NOT NULL', 'CHECK', 'FOREIGN KEY'):
        if texto.startswith(f'{clase} constraint failed'):
            return clase
    if texto.startswith('cannot store ') or texto == 'datatype mismatch':
        return 'STRICT'
    return None


def separar_filas(ruta):
    filas, vistas = [], set()
    for numero, renglon in enumerate(leer(ruta).splitlines(), 1):
        # Es una predicción si después de la etiqueta viene «espera»; lo demás es comentario.
        cabeza = re.match(r'--\s*([vm]\d+):?\s+espera\b:?(.*)$', renglon)
        if cabeza:
            etiqueta, espera = cabeza[1], ' '.join(cabeza[2].split())
            espera = 'entra' if espera.lower() == 'entra' else espera.upper()
            if espera != 'entra' and espera not in CLASES:
                raise NoSeLee(f'{ruta}, línea {numero}: después de «espera:» va entra o una de: '
                              + ', '.join(CLASES))
            if etiqueta in vistas:
                raise NoSeLee(f'{ruta}, línea {numero}: {etiqueta} está repetida')
            vistas.add(etiqueta)
            filas.append([etiqueta, espera, ''])
        elif renglon.strip() and not renglon.lstrip().startswith('--'):
            if not filas:
                raise NoSeLee(f'{ruta}, línea {numero}: falta la línea «-- v1 espera: …» antes')
            filas[-1][2] += renglon + '\n'
    for etiqueta, _, sql in filas:
        if not re.match(r'\s*INSERT\s+INTO\s', sql, re.I) or len(re.findall(r'\bINSERT\b', sql, re.I)) != 1:
            raise NoSeLee(f'{ruta}, {etiqueta}: tiene que haber un INSERT INTO, y uno solo')
    if not filas:
        raise NoSeLee(f'{ruta}: no hay filas')
    return filas


def probar_filas(reglas, ruta, completo=False):
    filas, mal, coinciden, clases = separar_filas(ruta), 0, 0, set()
    for etiqueta, espera, sql in filas:
        base, mensaje = armar(reglas), ''
        try:
            base.execute(sql)
            paso = 'entra'
        except (sqlite3.Error, sqlite3.Warning) as error:
            paso, mensaje = que_la_freno(base, error), str(error)
            if paso is None:
                raise NoSeLee(f'{ruta}, {etiqueta}: esto no lo frenó una restricción: {mensaje}') from None
            clases.add(paso)
        base.close()
        coinciden += paso == espera
        aviso = ''
        if (etiqueta[0] == 'v') != (paso == 'entra'):
            mal += 1
            aviso = '   <- ENTRÓ' if paso == 'entra' else '   <- NO ENTRÓ'
        print(f'{etiqueta:4} esperabas {espera:12} pasó {paso:12} {mensaje}{aviso}'.rstrip())
    print(f'Predicciones que coinciden: {coinciden} de {len(filas)}.')
    if completo:
        validas = sum(etiqueta[0] == 'v' for etiqueta, _, _ in filas)
        malas = len(filas) - validas
        if validas < 3 or malas < 10:
            mal += 1
            print(f'Faltan filas: hay {validas} de 3 válidas y {malas} de 10 que no tienen que entrar.')
        faltan = [clase for clase in CLASES if clase not in clases]
        if faltan:
            mal += 1
            print('Ninguna fila tuya fue frenada por: ' + ', '.join(faltan) + '.')
    return mal


def pruebas():
    """Las reglas 1 a 9, con filas que tienen que entrar y otras que no."""
    r = random.SystemRandom()
    sillon, ficha = f'S{r.randint(10, 99)}', r.randint(100, 800)
    otra, doc = ficha + r.randint(1, 90), f'D-{r.randint(600, 999)}'
    dia, hora = f'2027-0{r.randint(4, 9)}-{r.randint(10, 28)}', f'{r.randint(10, 17)}:{r.choice(["00", "20", "40"])}'
    S = 'INSERT INTO sillon (codigo) VALUES (?)'
    P = 'INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (?, ?, ?, ?)'
    T = 'INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (?, ?, ?, ?, ?, ?)'
    antes = [(S, (sillon,)), (P, (ficha, 'Prueba', doc, 1970)), (P, (otra, 'Otra prueba', None, None)),
             (T, (ficha, sillon, dia, hora, 60, 'primera'))]

    def turno(paciente=otra, silla='S2', d='2027-10-04', h=hora, minutos=60, tipo='control'):
        return T, (paciente, silla, d, h, minutos, tipo)

    si, no = True, False
    return antes, [
        (1, si, 'un sillón nuevo', S, (sillon + 'b',)),
        (1, no, 'un código de sillón repetido', S, (sillon,)),
        (1, no, 'un sillón sin código', S, (None,)),
        (2, no, 'un número de ficha repetido', P, (ficha, 'Repetida', None, None)),
        (3, no, 'un paciente sin nombre', P, (950, None, None, None)),
        (3, no, 'un nombre vacío', P, (950, '', None, None)),
        (4, si, 'otro paciente sin documento', P, (950, 'Sin documento', None, None)),
        (4, no, 'un documento repetido', P, (950, 'Mismo documento', doc, None)),
        (5, si, 'un año de nacimiento', P, (950, 'Con año', None, r.randint(1930, 2020))),
        (5, no, 'un año escrito con letras', P, (950, 'Con letras', None, 'no sé')),
        (6, no, 'un turno de un paciente que no existe', *turno(paciente=990)),
        (6, no, 'un turno sin paciente', *turno(paciente=None)),
        (6, no, 'un turno en un sillón que no existe', *turno(silla='S0')),
        (6, no, 'un turno sin sillón', *turno(silla=None)),
        (7, si, 'un turno de 20 minutos', *turno(minutos=20)),
        (7, si, 'un turno de 40 minutos', *turno(minutos=40)),
        (7, si, 'un turno de 60 minutos', *turno(minutos=60)),
        (7, no, 'un turno de otra duración', *turno(minutos=r.choice([0, 10, 30, 50, 80, -20]))),
        (7, no, 'un turno sin duración', *turno(minutos=None)),
        (7, si, 'una primera visita de 60 minutos', *turno(tipo='primera')),
        (7, no, 'un turno de un tipo que no existe', *turno(tipo='urgencia')),
        (7, no, 'un turno sin tipo', *turno(tipo=None)),
        (8, no, 'el mismo sillón, el mismo día y a la misma hora', *turno(silla=sillon, d=dia)),
        (8, si, 'el mismo día y a la misma hora, en otro sillón', *turno(d=dia)),
        (8, si, 'el mismo sillón y la misma hora, otro día', *turno(silla=sillon, d='2027-10-05')),
        (8, si, 'el mismo sillón y el mismo día, a otra hora', *turno(silla=sillon, d=dia, h='18:20')),
        (9, no, 'un día que no existe', *turno(d='2027-02-30')),
        (9, no, 'un día escrito con palabras', *turno(d='martes')),
        (9, no, 'una hora mal escrita', *turno(h='9:5')),
    ]


def probar_reglas(reglas):
    antes, casos = pruebas()
    mal = 0
    base = armar(reglas)
    for tabla in TABLAS:
        texto = base.execute('SELECT sql FROM sqlite_master WHERE name = ?', (tabla,)).fetchone()[0]
        # Lo que va después del último paréntesis son las opciones de la tabla.
        if not re.search(r'\bSTRICT\b', texto.rsplit(')', 1)[1], re.I):
            mal += 1
            print(f'La tabla {tabla} no es STRICT.')
    base.close()
    for regla, entra, que, sql, valores in casos:
        base = armar(reglas)
        try:
            for orden in antes:
                base.execute(*orden)
        except sqlite3.Error as error:
            raise NoSeLee(f'{reglas}: tus reglas no dejan entrar filas válidas: {error}') from None
        try:
            base.execute(sql, valores)
            paso, mensaje = True, ''
        except sqlite3.Error as error:
            paso, mensaje = False, f' La frenó: {error}'
        base.close()
        if paso != entra:
            mal += 1
            print(f'Regla {regla}: ' + (f'no entró {que}, y tenía que entrar.' if entra
                                        else f'entró {que}.') + mensaje)
    # Con INTEGER PRIMARY KEY la base completa el número: solo es malo si queda guardado NULL.
    base = armar(reglas)
    try:
        base.execute("INSERT INTO paciente (ficha, nombre) VALUES (NULL, 'Sin ficha')")
    except sqlite3.Error:
        pass
    if base.execute('SELECT count(*) FROM paciente WHERE ficha IS NULL').fetchone()[0]:
        mal += 1
        print('Regla 2: entró un paciente sin número de ficha.')
    base.close()
    print(f'Reglas 1 a 9: {len(casos) + 1} filas probadas, ' + ('todas dieron lo previsto.' if not mal
                                                           else f'{mal} avisos.'))
    return mal


def crear():
    destino = TRABAJO / 'consultorio.db'
    reglas = TRABAJO / 'reglas.sql'
    armar(reglas).close()          # si algo está mal, avisa antes de tocar el archivo
    destino.unlink(missing_ok=True)
    armar(reglas, destino).close()
    print('Listo: trabajo/consultorio.db, con tus reglas y los datos de base.sql.')
    return 0


def principal(args):
    if sqlite3.sqlite_version_info < (3, 37):
        raise NoSeLee(f'Tu Python trae SQLite {sqlite3.sqlite_version}. STRICT necesita 3.37 o más nuevo.')
    orden, resto = (args[0], args[1:]) if args else ('', [])
    reglas = resto[0] if resto else TRABAJO / 'reglas.sql'
    if orden == 'crear' and not resto:
        return crear()
    if orden == 'filas' and len(resto) <= 2:
        return 1 if probar_filas(reglas, resto[1] if len(resto) == 2 else TRABAJO / 'filas.sql') else 0
    if orden == 'reglas' and len(resto) <= 1:
        return 1 if probar_reglas(reglas) else 0
    if orden == 'completo' and not resto:
        print('== Tus reglas')
        mal = probar_reglas(reglas)
        print('== Tus filas')
        mal += probar_filas(reglas, TRABAJO / 'filas.sql', completo=True)
        return 1 if mal else 0
    print(__doc__.strip())
    return 0 if not args else 2


if __name__ == '__main__':
    try:
        sys.exit(principal(sys.argv[1:]))
    except NoSeLee as error:
        print(error, file=sys.stderr)
        sys.exit(2)
