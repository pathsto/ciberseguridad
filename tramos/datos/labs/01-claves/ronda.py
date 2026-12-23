#!/usr/bin/env python3
"""Arma una ronda nueva de préstamos y revisa las respuestas.

Uso:
  python3 ronda.py armar [número]   escribe trabajo/ronda.sql y trabajo/respuestas.txt
  python3 ronda.py revisar          compara trabajo/respuestas.txt con trabajo/ronda.sql

No guarda las respuestas en ningún lado: las calcula con las filas de la ronda.
Sale con 0 si todo coincide, con 1 si algo no coincide y con 2 si no puede leer un archivo.
"""
import datetime
import random
import re
import sys
from pathlib import Path

COLUMNAS = ('recibo', 'socio', 'herramienta', 'salida', 'vence')
CLAVES = (
    ('socio',),
    ('herramienta',),
    ('socio', 'salida'),
    ('socio', 'herramienta'),
    ('herramienta', 'salida'),
)
SOCIOS = ('Vera', 'Hugo', 'Nilda', 'Ciro')
HERRAMIENTAS = ('gubia-1', 'raspador-3', 'prensa-2', 'cuchilla-1', 'lima-4')
FILAS = 9
TRABAJO = Path('trabajo')
FILA = re.compile(r"^INSERT INTO prestamos VALUES \((\d+), *'([^']*)', *'([^']*)', *'([^']*)', *'([^']*)'\);$")


class Ilegible(Exception):
    """Un archivo que no se puede leer como se espera."""


def valores(fila, clave):
    return tuple(fila[COLUMNAS.index(columna)] for columna in clave)


def distintos(filas, clave):
    """Cuántas filas entran: la primera de cada valor de la clave."""
    return len({valores(fila, clave) for fila in filas})


def sortear(azar):
    dia = datetime.date(2026, 4, 1) + datetime.timedelta(days=azar.randrange(20))
    recibo = azar.randrange(300, 900)
    filas = []
    for _ in range(FILAS):
        filas.append((recibo, azar.choice(SOCIOS), azar.choice(HERRAMIENTAS),
                      dia.isoformat(), (dia + datetime.timedelta(days=7)).isoformat()))
        recibo += 1
        dia += datetime.timedelta(days=azar.choice((0, 0, 1, 3)))
    return filas


def armar(semilla):
    azar = random.Random(semilla)
    while True:
        filas = sortear(azar)
        descartadas = sum(distintos(filas, clave) < FILAS for clave in CLAVES[2:])
        # Que no todas las claves de dos columnas terminen igual.
        if descartadas in (1, 2):
            return filas


def escribir(semilla):
    filas = armar(semilla)
    base = Path('prestamos.sql').read_text(encoding='utf-8').splitlines()
    crear = base[1:base.index(') STRICT;') + 1]
    cierre = [linea for linea in base if linea.startswith('SELECT ')]
    ancho = [max(len(fila[i]) for fila in filas) + 3 for i in (1, 2)]
    inserts = []
    for recibo, socio, herramienta, salida, vence in filas:
        inserts.append(f"INSERT INTO prestamos VALUES ({recibo}, " +
                       f"'{socio}',".ljust(ancho[0]) + ' ' +
                       f"'{herramienta}',".ljust(ancho[1]) + ' ' +
                       f"'{salida}', '{vence}');")
    TRABAJO.mkdir(exist_ok=True)
    (TRABAJO / 'ronda.sql').write_text(
        '\n'.join([f'-- Ronda {semilla} (caso ficticio).', *crear, '', *inserts, '', *cierre]) + '\n',
        encoding='utf-8')
    (TRABAJO / 'respuestas.txt').write_text(
        '# Un renglón por clave: la clave | cuántas filas entran | dos recibos que la descartan\n'
        '# Si no encontrás dos filas que la descarten, escribí: ninguno\n'
        '# Ejemplo, con números que no son de esta ronda: vence | 4 | 101 105\n' +
        ''.join(f'{", ".join(clave)} | ? | ?\n' for clave in CLAVES),
        encoding='utf-8')


def leer(nombre):
    try:
        return (TRABAJO / nombre).read_text(encoding='utf-8').splitlines()
    except (OSError, UnicodeDecodeError) as error:
        raise Ilegible(f'No pude leer trabajo/{nombre}: {error}') from error


def leer_filas():
    filas = []
    for linea in leer('ronda.sql'):
        if linea.startswith('INSERT'):
            partes = FILA.match(linea.strip())
            if not partes:
                raise Ilegible(f'No entiendo esta línea de trabajo/ronda.sql: {linea}')
            filas.append((int(partes[1]), *partes.groups()[1:]))
    if not filas:
        raise Ilegible('trabajo/ronda.sql no tiene filas.')
    return filas


def leer_respuestas():
    respuestas = {}
    for numero, linea in enumerate(leer('respuestas.txt'), 1):
        linea = linea.strip()
        if not linea or linea.startswith('#'):
            continue
        partes = [parte.strip() for parte in linea.split('|')]
        clave = tuple(columna.strip() for columna in partes[0].split(','))
        if len(partes) != 3 or clave not in CLAVES:
            raise Ilegible(f'respuestas.txt, renglón {numero}: se esperan una clave de la lista, '
                           'una cantidad y dos recibos, separados por |')
        if clave in respuestas:
            raise Ilegible(f'respuestas.txt, renglón {numero}: esa clave ya está.')
        respuestas[clave] = partes[1:]
    return respuestas


def revisar_clave(filas, clave, cantidad, par):
    """Devuelve la lista de lo que no coincide."""
    avisos = []
    entran = distintos(filas, clave)
    if not cantidad.isascii() or not cantidad.isdigit():
        avisos.append('falta la cantidad de filas que entran')
    elif int(cantidad) != entran:
        avisos.append('la cantidad de filas que entran no coincide')
    if par.lower() in ('ninguno', 'ninguna'):
        if entran < len(filas):
            avisos.append('hay al menos dos filas que la descartan')
        return avisos
    recibos = re.findall(r'\d+', par)
    por_recibo = {str(fila[0]): fila for fila in filas}
    if len(recibos) != 2:
        avisos.append('faltan los dos recibos, o la palabra ninguno')
    elif recibos[0] == recibos[1]:
        avisos.append('los dos recibos son el mismo: hacen falta dos filas distintas')
    elif not all(recibo in por_recibo for recibo in recibos):
        avisos.append('uno de los recibos no está en la ronda')
    else:
        una, otra = (valores(por_recibo[recibo], clave) for recibo in recibos)
        if una != otra:
            avisos.append('esas dos filas no tienen el mismo valor en todas las columnas de la clave')
    return avisos


def revisar():
    filas, respuestas = leer_filas(), leer_respuestas()
    mal = 0
    for clave in CLAVES:
        avisos = (revisar_clave(filas, clave, *respuestas[clave]) if clave in respuestas
                  else ['falta el renglón'])
        mal += bool(avisos)
        print(f'{"MAL " if avisos else "bien"}  {", ".join(clave)}' +
              (f': {"; ".join(avisos)}' if avisos else ''))
    print('Las cinco claves coinciden con las filas de la ronda.' if not mal
          else 'Volvé a las filas antes de cambiar la respuesta.')
    return 1 if mal else 0


def main(argumentos):
    if argumentos == ['revisar']:
        return revisar()
    if argumentos[:1] == ['armar'] and len(argumentos) <= 2:
        numero = argumentos[1] if len(argumentos) == 2 else str(random.randrange(1, 100000))
        if not numero.isascii() or not numero.isdigit():
            raise Ilegible('El número de ronda va con cifras, por ejemplo: 7')
        escribir(int(numero))
        return 0
    raise Ilegible(__doc__.strip())


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Ilegible as error:
        print(error, file=sys.stderr)
        sys.exit(2)
