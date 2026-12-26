"""Mantenimiento: prueba pedido.py y las cuentas publicadas en la clase. Tiene las respuestas."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, str(LAB))
sys.dont_write_bytecode = True
import pedido  # noqa: E402

CLASE = LAB.parents[1] / 'clases/15-repaso-integrador'
fallas = 0


def probar(nombre, bien):
    global fallas
    fallas += not bien
    print(('bien  ' if bien else 'MAL   ') + nombre)


# --- La hoja publicada, evaluada fórmula por fórmula.
def leer_hoja(texto):
    hoja = {}
    for celda, valor in re.findall(r'^(B\d+)\s+(=?\S+)', texto, re.M):
        hoja[celda] = valor
    for renglon in re.findall(r'^1[3-9] .*|^20 .*', texto, re.M):
        partes = re.split(r'\s{2,}', renglon)
        for columna, valor in zip('BCD', partes[2:]):
            hoja[columna + partes[0]] = valor
    for celda, valor in re.findall(r'^([CD]21)\s+(=\S+)', texto, re.M):
        hoja[celda] = valor
    return hoja


def valor(hoja, celda):
    formula = hoja[celda]
    if not formula.startswith('='):
        return float(formula)
    if not re.fullmatch(r'=[A-D0-9+\-*/().]+', formula):
        raise ValueError(formula)
    return eval(re.sub(r'[A-D]\d+', lambda m: f"valor(hoja, '{m[0]}')", formula[1:]),
                {'valor': valor, 'hoja': hoja})


def tres(hoja):
    return tuple(round(valor(hoja, c + '21'), 6) for c in 'BCD')


ARREGLOS = {
    'prueba': {'B17': '0', 'C17': '0'},
    'revision': {'D16': '=B3*4/60*B2*B1'},
    'repetido': {'D20': '0'},
    'salida': {'D18': '=50*B2'},
}
ESPERADO = {
    (): (61200, 51840, 23200),
    ('prueba',): (55200, 45840, 23200),
    ('revision',): (61200, 51840, 42400),
    ('repetido',): (61200, 51840, 26800),
    ('salida',): (61200, 51840, 24200),
    ('prueba', 'revision', 'repetido', 'salida'): (55200, 45840, 47000),
    ('prueba', 'revision', 'repetido'): (55200, 45840, 46000),
    ('revision', 'repetido', 'salida'): (61200, 51840, 47000),
    ('prueba', 'repetido', 'salida'): (55200, 45840, 27800),
    ('prueba', 'revision', 'salida'): (55200, 45840, 43400),
}
hojas = {}
for archivo in ('practica.md', 'practica.en.md'):
    texto = (CLASE / archivo).read_text(encoding='utf-8')
    hojas[archivo] = leer_hoja(texto)
    probar(f'{archivo}: la hoja tiene sus 37 celdas', len(hojas[archivo]) == 10 + 24 + 3)
    for arreglo, totales in ESPERADO.items():
        hoja = dict(hojas[archivo])
        for nombre in arreglo:
            hoja.update(ARREGLOS[nombre])
        probar(f'{archivo}: {" + ".join(arreglo) or "sin corregir"} da {totales}', tres(hoja) == totales)
probar('las dos hojas publicadas son iguales', hojas['practica.md'] == hojas['practica.en.md'])

corregida = dict(hojas['practica.md'])
for cambio in ARREGLOS.values():
    corregida.update(cambio)
probar('con 6000 en las tres, la distancia no cambia',
       tres({**corregida, 'B17': '6000', 'C17': '6000', 'D17': '6000'}) == (61200, 51840, 53000))
probar('sin la mitad del proveedor, 50 600', tres({**corregida, 'B10': '=B5'})[2] == 50600)
for celda, empate in (('B8', '=600-1160/24'), ('B9', '=15-1160/480'), ('B5', '=3+1160/1200')):
    _, reglas, agente = tres({**corregida, celda: empate})
    probar(f'empate en {celda}', abs(reglas - agente) < 0.001)

# --- El sorteo, contra la hoja, que calcula por otro camino.
utiles = pedido.sorteos_utiles()
bien = True
for sorteo in utiles:
    for datos in pedido.cambios(sorteo).values():
        hoja = {**corregida, 'B8': str(datos['precio']), 'B9': str(datos['horas']), 'B5': str(datos['frecuencia'])}
        _, reglas, agente = tres(hoja)
        bien &= (reglas, agente) == pedido.totales(**datos) and reglas != agente
        bien &= pedido.gana(**datos) == ('reglas' if reglas < agente else 'agente')
probar(f'los {len(utiles)} sorteos posibles coinciden con la hoja y ninguno empata', bien)
finales = [pedido.gana(**sorteo) for sorteo in utiles]
probar('con los tres cambios puede ganar cualquiera de las dos', {'reglas', 'agente'} == set(finales))
salen = {tuple(pedido.sortear(n).values()) for n in range(1, 10000)}
probar('los 9999 números alcanzan todos los sorteos', len(salen) == len(utiles))


# --- El verificador.
def completar(numero, escribir=str, reglas='reglas', agente='agente', prediccion='reglas'):
    texto = pedido.plantilla(numero)
    for caso, datos in pedido.cambios(pedido.sortear(numero)).items():
        totales = pedido.totales(**datos)
        ganadora = {'reglas': reglas, 'agente': agente}[pedido.gana(**datos)]
        for campo, dato in (('prediccion', prediccion), ('reglas', escribir(totales[0])),
                            ('agente', escribir(totales[1])), ('gana', ganadora)):
            texto = texto.replace(f'\n{caso}.{campo}:', f'\n{caso}.{campo}: {dato}')
    return texto


def cuantas(texto):
    return pedido.revisar(texto)[1]


def miles(separador):
    return lambda n: f'{n:,}'.replace(',', separador)


formas = {
    'sin separador': str, 'con punto': miles('.'), 'con coma': miles(','), 'con espacio': miles(' '),
    'con espacio duro': miles('\u00a0'), 'con dos decimales': lambda n: f'{n},00',
    'a la española': lambda n: miles('.')(n) + ',00', 'a la inglesa': lambda n: f'{n:,}.00',
    'con el resto de una hoja': lambda n: f'{n}.0000001', 'con pesos': lambda n: f'$ {n}',
    'redondeado en uno': lambda n: str(n + 1),
}
for nombre, escribir in formas.items():
    probar(f'acepta números {nombre}', all(cuantas(completar(n, escribir)) == 0 for n in range(1, 60)))
probar('acepta las palabras en inglés', cuantas(completar(7, reglas='Rules', agente='the agent', prediccion='agent')) == 0)
probar('acepta frases cortas', cuantas(completar(7, reglas='Ajustar las reglas', agente='El agente')) == 0)
probar('una predicción que no coincide no es falla', cuantas(completar(7, prediccion='agente')) == 0)
probar('la plantilla vacía falla entera', cuantas(pedido.plantilla(7)) == 16)
buena = completar(7)
renglones = [r for r in buena.splitlines() if re.match(r'\w+\.\w+:', r)]
probar('rechaza cada renglón vacío', all(cuantas(buena.replace(r, r.split(':')[0] + ':')) == 1 for r in renglones))
probar('rechaza cada total equivocado', all(
    cuantas(buena.replace(r, r + '0')) == 1 and cuantas(re.sub(re.escape(r) + '$', re.sub(r'\d+$', lambda m: str(int(m[0]) + 2), r), buena, flags=re.M)) == 1
    for r in renglones if re.search(r'\d$', r)))
probar('rechaza cada ganador cambiado', all(
    cuantas(buena.replace(r, r.replace('reglas', 'X').replace('agente', 'reglas').replace('X', 'agente'))) == 1
    for r in renglones if '.gana' in r))
sin_salida = completar(7, lambda n: str(n - 1000) if n != 45840 and n != 41040 else str(n)).replace('todos.gana: reglas', 'todos.gana: agente')
probar('a quien le falta la salida le marca sus cuatro totales y el ganador', cuantas(sin_salida) == 5
       and 'con los totales correctos gana la otra' in '\n'.join(pedido.revisar(sin_salida)[0]))
probar('rechaza un ganador que no se entiende', cuantas(buena.replace('todos.gana: reglas', 'todos.gana: reglas o agente')) == 1)
probar('rechaza las respuestas de otro sorteo', cuantas(buena.replace('sorteo: 7', 'sorteo: 2')) > 0)
probar('rechaza un archivo sin sorteo', cuantas(buena.replace('sorteo: 7', '')) == 1)
probar('rechaza texto en lugar de un total', cuantas(buena.replace('45840', 'mucho', 1)) == 1)

# --- Las órdenes, como las corre quien estudia, en una copia.
with tempfile.TemporaryDirectory() as temporal:
    copia = pathlib.Path(temporal) / 'laboratorio con espacios'
    copia.mkdir()
    for archivo in ('pedido.py', 'check.sh', 'preparar.sh'):
        shutil.copy(LAB / archivo, copia)

    def correr(*orden):
        return subprocess.run(orden, cwd=copia, capture_output=True, text=True, encoding='utf-8')

    probar('revisar sin sortear avisa', correr(sys.executable, 'pedido.py', 'revisar').returncode == 1)
    probar('un número mal escrito avisa', correr(sys.executable, 'pedido.py', 'sortear', '-3').returncode == 1
           and not (copia / 'trabajo').exists())
    salida = correr(sys.executable, 'pedido.py', 'sortear', '7')
    probar('sortear 7 funciona', salida.returncode == 0)
    for archivo in ('practica.md', 'practica.en.md'):
        probar(f'{archivo} publica esa salida',
               'pedido.py sortear 7\n' + salida.stdout in (CLASE / archivo).read_text(encoding='utf-8'))
    probar('no pisa un sorteo que ya está', correr('sh', 'preparar.sh').returncode == 1)
    respuestas = copia / 'trabajo/respuestas.txt'
    probar('check.sh rechaza la plantilla', correr('sh', 'check.sh').returncode == 1)
    respuestas.write_text(completar(7), encoding='utf-8-sig')
    probar('check.sh acepta las correctas, con marca de orden de bytes', correr('sh', 'check.sh').returncode == 0)
    shutil.rmtree(copia / 'trabajo')
    probar('sortear sin número funciona', correr('sh', 'preparar.sh').returncode == 0 and respuestas.exists())

print('Todo bien.' if not fallas else f'Fallas: {fallas}')
sys.exit(1 if fallas else 0)
