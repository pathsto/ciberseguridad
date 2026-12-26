#!/usr/bin/env python3
"""Sortea tres datos del pedido del agente y revisa las cuentas que hizo quien estudia.

    python3 pedido.py sortear [número]    arma trabajo/respuestas.txt
    python3 pedido.py revisar             revisa trabajo/respuestas.txt
"""
import itertools
import pathlib
import random
import re
import sys

LAB = pathlib.Path(__file__).resolve().parent
PRECIOS = (480, 510, 540, 570, 630, 690, 750)
HORAS = (8, 10, 12, 14, 18, 20)
FRECUENCIAS = (1, 2, 4, 5)
FICHA = {'precio': 600, 'horas': 15, 'frecuencia': 3}
CASOS = ('precio', 'horas', 'frecuencia', 'todos')


# De acá para abajo están las cuentas que pide la práctica: miralas después de hacerlas.
def totales(precio, horas, frecuencia):
    """Totales a 24 meses de ajustar las reglas y de contratar el agente."""
    # Frecuencia en % por mes; cada incidente cuesta 10 000 en promedio.
    reglas = 60 * 20 + 24 * (75 * 20 + 3 * 20 + frecuencia * 100)
    agente = (80 + 50) * 20 + 24 * (precio + horas * 20 + 40 * 20 + frecuencia * 50)
    return reglas, agente


def gana(precio, horas, frecuencia):
    reglas, agente = totales(precio, horas, frecuencia)
    return 'reglas' if reglas < agente else 'agente'


def cambios(sorteo):
    """Los datos de cada caso: un cambio solo, o los tres juntos."""
    casos = {nombre: {**FICHA, nombre: sorteo[nombre]} for nombre in FICHA}
    casos['todos'] = dict(sorteo)
    return casos


def sorteos_utiles():
    """Los que dan vuelta la decisión con uno o con dos de los cambios, no con todos ni con ninguno."""
    utiles = []
    for valores in itertools.product(PRECIOS, HORAS, FRECUENCIAS):
        sorteo = dict(zip(FICHA, valores))
        casos = cambios(sorteo)
        vueltas = sum(gana(**casos[nombre]) == 'agente' for nombre in FICHA)
        if vueltas in (1, 2):
            utiles.append(sorteo)
    return utiles


def sortear(numero):
    utiles = sorteos_utiles()
    # Con la misma semilla, random() da lo mismo en todas las versiones de Python.
    return utiles[int(random.Random(numero).random() * len(utiles))]


def plantilla(numero):
    sorteo = sortear(numero)
    renglones = [
        f'# Sorteo {numero}. Escribí después de cada dos puntos. No cambies los nombres.',
        '# prediccion y gana llevan una palabra: reglas o agente.',
        '# reglas y agente llevan el total a 24 meses de cada opción.',
        f'sorteo: {numero}',
    ]
    titulos = {
        'precio': f"Solo cambia el precio: {sorteo['precio']} por mes.",
        'horas': f"Solo cambia el mantenimiento: {sorteo['horas']} horas por mes.",
        'frecuencia': f"Solo cambia la frecuencia: {sorteo['frecuencia']} % por mes.",
        'todos': 'Los tres cambios juntos.',
    }
    for caso in CASOS:
        renglones += ['', f'# {titulos[caso]}']
        renglones += [f'{caso}.{campo}:' for campo in ('prediccion', 'reglas', 'agente', 'gana')]
    return '\n'.join(renglones) + '\n'


def numero_escrito(texto):
    """Lee 45840, 45 840, 45.840, 45,840 o 45.840,00. Devuelve None si no es un número."""
    limpio = re.sub(r"[\s$'’]", '', texto)
    if not re.fullmatch(r'\d[\d.,]*', limpio):
        return None
    if '.' in limpio and ',' in limpio:
        decimal = max('.,', key=limpio.rfind)
        entero, _, resto = limpio.rpartition(decimal)
        miles = ',' if decimal == '.' else '.'
        if not re.fullmatch(rf'\d{{1,3}}(\{miles}\d{{3}})+', entero) or not resto.isdigit():
            return None
        return float(entero.replace(miles, '') + '.' + resto)
    if re.fullmatch(r'\d{1,3}([.,]\d{3})+', limpio):
        return float(re.sub(r'[.,]', '', limpio))
    if re.fullmatch(r'\d+([.,]\d+)?', limpio):
        return float(limpio.replace(',', '.'))
    return None


def opcion_escrita(texto):
    texto = texto.lower()
    reglas = 'regla' in texto or 'rule' in texto
    agente = 'agent' in texto
    if reglas == agente:
        return None
    return 'reglas' if reglas else 'agente'


def leer(texto):
    datos = {}
    for renglon in texto.splitlines():
        renglon = renglon.split('#')[0]
        if ':' in renglon:
            clave, valor = renglon.split(':', 1)
            datos[clave.strip().lower()] = valor.strip()
    return datos


def revisar(texto):
    """Devuelve los renglones para mostrar y la cantidad de fallas."""
    datos = leer(texto)
    if not re.fullmatch(r'\d+', datos.get('sorteo', '')):
        return ['FALLA  falta el renglón «sorteo:» con su número. Volvé a sortear.'], 1
    casos = cambios(sortear(int(datos['sorteo'])))
    salida, fallas = [], 0
    for caso in CASOS:
        reglas, agente = totales(**casos[caso])
        esperado = {'reglas': reglas, 'agente': agente}
        for campo, total in esperado.items():
            clave = f'{caso}.{campo}'
            escrito = datos.get(clave, '')
            valor = numero_escrito(escrito)
            if not escrito:
                mensaje = 'falta'
            elif valor is None:
                mensaje = f'no leo un número en «{escrito}»'
            elif abs(valor - total) > 1:
                mensaje = f'{escrito} no es el total con ese dato'
            else:
                salida.append(f'bien   {clave}')
                continue
            fallas += 1
            salida.append(f'FALLA  {clave}: {mensaje}')
        clave = f'{caso}.gana'
        elegida, prediccion = (opcion_escrita(datos.get(f'{caso}.{campo}', ''))
                               for campo in ('gana', 'prediccion'))
        if elegida == gana(**casos[caso]):
            salida.append(f'bien   {clave}')
        else:
            fallas += 1
            salida.append(f'FALLA  {clave}: ' + ('con los totales correctos gana la otra' if elegida
                                                else 'escribí reglas o agente'))
        if prediccion is None:
            fallas += 1
            salida.append(f'FALLA  {caso}.prediccion: escribí reglas o agente')
        elif elegida:
            acerto = 'coincide' if prediccion == elegida else 'no coincide: explicá por qué'
            salida.append(f'       {caso}.prediccion: {acerto} con lo que pusiste en gana')
    salida.append('Las cuentas del sorteo están bien.' if not fallas else f'Faltan o fallan: {fallas}.')
    return salida, fallas


def main(argumentos):
    trabajo = LAB / 'trabajo'
    respuestas = trabajo / 'respuestas.txt'
    if argumentos[:1] == ['sortear'] and len(argumentos) <= 2:
        if respuestas.exists():
            sys.exit('Ya hay un sorteo en trabajo/. Para hacer otro, mové o borrá esa carpeta.')
        if len(argumentos) == 2 and not re.fullmatch(r'[0-9]{1,9}', argumentos[1]):
            sys.exit('El número del sorteo tiene que ser entero, por ejemplo 7.')
        numero = int(argumentos[1]) if len(argumentos) == 2 else random.SystemRandom().randint(1, 9999)
        sorteo = sortear(numero)
        trabajo.mkdir(exist_ok=True)
        respuestas.write_text(plantilla(numero), encoding='utf-8')
        print(f'Sorteo {numero}')
        print(f"  Precio del agente, por mes: {sorteo['precio']} (era 600)")
        print(f"  Mantenimiento del agente, en horas por mes: {sorteo['horas']} (eran 15)")
        print(f"  Probabilidad de un incidente por mes: {sorteo['frecuencia']} % (era 3 %)")
        print('Escribí tus predicciones en trabajo/respuestas.txt antes de tocar la hoja.')
    elif argumentos == ['revisar']:
        if not respuestas.exists():
            sys.exit('No encuentro trabajo/respuestas.txt. Primero: python3 pedido.py sortear')
        salida, fallas = revisar(respuestas.read_text(encoding='utf-8-sig'))
        print('\n'.join(salida))
        sys.exit(1 if fallas else 0)
    else:
        sys.exit(__doc__.strip())


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1:])
