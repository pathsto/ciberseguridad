# Solución: tres cuentas para reservar el horno

Las salidas son reales. Se obtuvieron el 23 de diciembre de 2026 en una computadora con macOS y procesador M4 Pro, que en ese momento hacía otras tareas, con Python 3.12.8 y `cryptography` 50.0.2. En las tablas, los ocho caracteres del salt y del resultado cambian en cada corrida: los tuyos van a ser otros.

## 1. Lo que dice la guía

1. Obliga a atacar un hash por vez, inutiliza lo calculado de antes y no deja ver si dos personas tienen la misma contraseña.
2. Porque cada ingreso también lo paga: la aplicación se vuelve lenta y alguien puede agotar el servidor con muchos intentos. Como regla general, menos de un segundo por cálculo.
3. La de 7 MiB. A cambio pide 5 pasadas.
4. Cuando la persona vuelve a ingresar. El registro de quien no vuelve puede no actualizarse nunca; según el caso, conviene borrarlo y pedir una contraseña nueva.
5. El 23 de diciembre de 2026 coincidían: 19 MiB, 2 pasadas y 1 carril.

## 2. Medir

Tres corridas por la ruta A:

```text
control: 32ca1f2411258461
sha256: 1948068 por segundo
argon2id: 46.6 por segundo

control: 32ca1f2411258461
sha256: 2258610 por segundo
argon2id: 58.2 por segundo

control: 32ca1f2411258461
sha256: 2649646 por segundo
argon2id: 56.3 por segundo
```

Una por la ruta B, en la misma máquina:

```text
control: 6751890f9a82faac
sha256: 3227858 por segundo
scrypt: 4.8 por segundo
```

Los números cambian entre corridas porque la máquina reparte su tiempo con otros programas. El control no cambia nunca.

Un cálculo de Argon2id tardó 1 ÷ 56,3 = 0,018 segundos. Uno de scrypt, 0,21. Los dos cumplen la regla.

**Un resultado que no esperábamos.** En la misma máquina, con `cryptography` 50.0.1 en lugar de la 50.0.2, el programa dio 9.0 por segundo: unas seis veces menos, con el mismo control. No investigamos la causa. Es un buen ejemplo de que tu medición habla de **tu programa**, no de lo que cuesta el cálculo para otro.

**Lo que demuestra:** cuántas veces más cara es una función que otra, acá. **Lo que no:** a qué velocidad trabaja quien ataca.

## 3. Cuánto lleva la lista

Con los valores del medio, 2.258.610 y 56,3 por segundo:

| Tarea | Cuántos cálculos | SHA-256 | Argon2id |
| --- | --- | --- | --- |
| Diez millones contra una cuenta | 10.000.000 | 4,4 segundos | 177.620 segundos, unas 49 horas |
| Contra tres cuentas, cada una con su salt | 30.000.000 | 13,3 segundos | unas 148 horas |
| Contra tres cuentas sin salt | 10.000.000 | 4,4 segundos | unas 49 horas |
| La del puesto 500, contra una cuenta | 500 | 0,0002 segundos | 8,9 segundos |

Con scrypt a 4,8 por segundo, la primera fila da unos 24 días y la última, 104 segundos.

1. El salt cambia la segunda fila: multiplica por la cantidad de cuentas. La función lenta cambia toda la columna.
2. Que la cambie. Con cualquier función lenta razonable, cae en segundos o minutos.
3. Por ejemplo: «un programa como este, en esta máquina y de a un cálculo por vez, tardaría esto en recorrer la lista entera». Quien ataca puede tener más máquinas y mejores programas, y no necesita recorrerla entera.

## 4. Alta e ingreso

`cuentas.py` completo, con el cambio de la parte 5 incluido. En la parte 4 es igual, sin las dos líneas que empiezan en `if registro["costo"] != costo_actual`.

```python
# cuentas.py
import hmac
import secrets

from lenta import FUNCION, calcular


def mostrar(tabla):
    for usuario in tabla:
        registro = tabla[usuario]
        print(usuario, registro["costo"], registro["salt"][:8], registro["resultado"][:8])


def alta(tabla, usuario, contrasena, costo):
    salt = secrets.token_bytes(16)
    resultado = calcular(contrasena, salt, costo)
    tabla[usuario] = {"funcion": FUNCION, "costo": costo,
                      "salt": salt.hex(), "resultado": resultado.hex()}


def ingresar(tabla, usuario, contrasena, costo_actual):
    if usuario not in tabla:
        return False
    registro = tabla[usuario]
    salt = bytes.fromhex(registro["salt"])
    resultado = calcular(contrasena, salt, registro["costo"])
    if not hmac.compare_digest(resultado.hex(), registro["resultado"]):
        return False
    if registro["costo"] != costo_actual:
        alta(tabla, usuario, contrasena, costo_actual)
    return True
```

`python taller.py`, por la ruta A:

```text
irma {'memoria': 9216, 'pasadas': 2, 'carriles': 1} aaae6113 8a70dbc4
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 9aae9f4d b2f8dd7c
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 1c2c0578 8ce4acb6
irma, la correcta: True
irma, una errada: False
irma, la de tobias: False
sin cuenta: False
```

Entre `irma` y `lena` solo coincide el costo. En otra corrida cambian todos los salts y resultados, y los cuatro ingresos dan lo mismo.

**Con `salt = bytes(16)`** los cuatro ingresos también dan lo mismo. Pero `irma` y `lena` quedan con el mismo resultado: se ve que comparten la contraseña, y un solo cálculo prueba las dos cuentas. En cada corrida sale lo mismo.

La frase corregida: «los ingresos funcionan, así que el programa reconoce a cada persona; para saber si están bien guardadas hay que mirar la tabla». Esa falla no aparece en ninguna prueba de ingreso.

## 5. Subir el costo

`python subir.py`, por la ruta A:

```text
irma {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 02931735 57dab568
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
irma, una errada: False
irma {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 02931735 57dab568
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
irma, la correcta: True
irma {'memoria': 19456, 'pasadas': 2, 'carriles': 1} cc70a7ea 142ca822
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
irma, otra vez la correcta: True
irma, otra vez una errada: False
irma {'memoria': 19456, 'pasadas': 2, 'carriles': 1} cc70a7ea 142ca822
tobias {'memoria': 9216, 'pasadas': 2, 'carriles': 1} 96376699 daf07171
lena {'memoria': 9216, 'pasadas': 2, 'carriles': 1} ae13c413 9ed58e6c
```

La segunda tabla es igual a la primera: la errada no toca nada. En la tercera cambian el costo, el salt y el resultado de `irma`, y de nadie más. La cuarta es igual a la tercera.

Si pusiste el cambio **antes** de comparar, `irma, una errada` da `True`: cualquiera entra a una cuenta vieja con cualquier contraseña, y además la reemplaza. Es el error más peligroso de la clase, y no se nota si solo probás la correcta.

`tobias` sigue con el costo viejo. Si se borra su registro, la próxima vez va a tener que recuperar la cuenta. Si se envuelve, no va a notar nada. Las dos sirven si dijiste qué nota él.

**Lo que este programa no resuelve:** `alta` reemplaza una cuenta que ya existe sin preguntar, no hay límite de intentos y una cuenta que no existe contesta más rápido que una que sí. Un sistema real necesita las tres cosas.

## 6. La relojería

**1. Cuenta por cuenta**

- **abril: mal.** Decide la función: SHA-256 es rápida, aunque el salt sea solo suyo. Se pasa a Argon2id en el próximo ingreso o se envuelve ya.
- **bruno y carla: mal.** La función y el costo están bien. Decide el salt repetido: con el mismo resultado, se ve que tienen la misma contraseña. Hay que corregir el alta, que está repitiendo salts, y darle a cada uno un salt nuevo cuando entre.
- **dario: mal.** Con 9216 KiB, la guía pide 4 pasadas y tiene 2. Y no entra hace dos años: esperar el próximo ingreso puede ser esperar siempre. Se borra y se le pide recuperar la cuenta si vuelve, o se envuelve.
- **elsa: bien.** Una sola pasada parece poco, pero con 47104 KiB (46 MiB) es una de las combinaciones de la guía.

**2. La lista.** Contra `abril`: 10.000.000 ÷ 2.000.000 = 5 segundos. Contra `bruno` y `carla` juntas: 10.000.000 ÷ 50 = 200.000 segundos, unas 56 horas. Como comparten el salt, cada cálculo prueba las dos. Con salts distintos serían 111.

**3. La nota de la dueña está equivocada.** El registro nuevo protege la tabla de hoy. La copia es del 1 de mayo y ahí `abril` sigue con SHA-256: quien la tenga prueba la lista en segundos. Lo que la corta es **cambiar la contraseña**, y no volver a usar la vieja en ningún lado.

Se lo pediría a las cinco, porque los cinco registros están en la copia y un costo alto da tiempo, no una garantía. El [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html) (§3.1.1.2) manda forzar el cambio cuando hay evidencia de que una contraseña quedó comprometida. `abril` va primero. Después, `dario`, `bruno` y `carla`: el costo de uno está por debajo del mínimo, y las otras dos comparten contraseña. Al final, `elsa`. Otro orden después de `abril` también sirve si lo justificaste con un dato de la tabla. A `dario`, que no entra, se le anula el registro y se le avisa. Y hay que retirar la copia de esa carpeta, aunque eso no recupera las que ya se bajaron.

**4. Lo que no se sabe.** Quién bajó la copia y cuántas veces, si alguien encontró alguna contraseña, si son contraseñas comunes, si las repiten en otros sitios y si hay otras copias.
