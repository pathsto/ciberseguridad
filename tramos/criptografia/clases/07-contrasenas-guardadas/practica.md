# Tres cuentas para reservar el horno

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, la [guía de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) y la [documentación de hashlib](https://docs.python.org/es/3/library/hashlib.html). Sirve para buscar cómo se usa algo, no para que te den el programa hecho. En las partes 5 y 6, **sin ayuda**. Todo es gratis y sin cuenta.

Las cuentas y las contraseñas son inventadas. **No pongas una tuya ni pruebes ninguna ajena**: no hace falta en ningún paso.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Lo esencial de la práctica son las partes 2 a 6, y suma 160 minutos. La parte 1 es **optativa** y agrega 25. Lo demás de la clase se hace entero sin ella. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

## 1. Optativa: lo que dice la guía (25 min)

**Esta parte es optativa.** Si la salteás, no comparás los valores de la clase con los que la guía tiene hoy. Los que hacen falta están en la segunda lectura y en la parte 6: pasá a la parte 2.

Leé en inglés, en la [guía de contraseñas de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), «Salting», «Using Work Factors» (con «Upgrading the Work Factor») y «Argon2id». Contestá con tus palabras y copiá la frase corta en la que te apoyás:

1. ¿Contra qué ayuda el salt? Buscá tres cosas.
2. ¿Por qué no conviene el costo más alto que aguante la máquina? ¿Qué regla general da para el tiempo?
3. De las cinco combinaciones de Argon2id, ¿cuál tiene menos memoria? ¿Qué pide a cambio?
4. ¿Cuándo se recalcula con el costo nuevo? ¿Qué pasa con quien no vuelve a entrar?
5. Compará los valores de la guía con los de la lectura 2. Si cambiaron, anotá los nuevos y la fecha. Hacé igual la práctica con los de la clase, para que coincida el control de la parte 2.

Si la página no abre, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá las cinco respuestas.

## 2. Medir en tu máquina (35 min)

**Preparar la carpeta.** Vas a escribir comandos en una **terminal**: la aplicación Terminal en macOS y Linux, o «Símbolo del sistema» en Windows. Cada renglón es un comando: escribilo y apretá Enter. Hace falta Python 3.10 o posterior; `python3 --version` (en Windows, `py --version`) te dice cuál tenés. Si no hay ninguno, o es más viejo, se baja gratis de [python.org](https://www.python.org/downloads/).

En macOS o Linux:

```sh
mkdir vitrales07
cd vitrales07
python3 -m venv entorno
source entorno/bin/activate
```

En Windows:

```bat
mkdir vitrales07
cd vitrales07
py -m venv entorno
entorno\Scripts\activate.bat
```

Los dos primeros crean una carpeta y entran en ella. El tercero crea un **entorno virtual**: una copia de Python solo para esta carpeta, para no mezclar lo que instales con el resto de tu máquina. El cuarto lo activa: el renglón pasa a empezar con `(entorno)`, y desde ahí el comando es `python` en cualquier sistema. Si cerrás la terminal, volvé a la carpeta con `cd` y repetí solo el cuarto.

**Elegir una ruta.** Las dos sirven para toda la práctica.

- **Ruta A, Argon2id.** Instala la biblioteca `cryptography`, una vez y con conexión:

  ```sh
  python -m pip install --only-binary=:all: "cryptography>=48.0.1"
  ```

- **Ruta B, scrypt.** No instala nada. Comprobá que tu Python lo traiga con `python -c "import hashlib; print(hashlib.scrypt)"`. Si contesta con un `AttributeError`, no lo trae, como le pasa al 3.9 que viene con macOS: usá la ruta A con un Python más nuevo.

**Escribir los programas.** Usá un editor de texto, como el Bloc de notas, o TextEdit después de elegir «Convertir en texto sin formato». Guardá cada uno en `vitrales07`, con el nombre que figura en su primer renglón. Estos podés copiarlos. Primero `lenta.py`, **solo el de tu ruta**:

```python
# lenta.py, ruta A
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id

FUNCION = "argon2id"
COSTO_VIEJO = {"memoria": 9216, "pasadas": 2, "carriles": 1}
COSTO_GUIA = {"memoria": 19456, "pasadas": 2, "carriles": 1}


def calcular(contrasena, salt, costo):
    funcion = Argon2id(salt=salt, length=32, memory_cost=costo["memoria"],
                       iterations=costo["pasadas"], lanes=costo["carriles"])
    return funcion.derive(contrasena.encode())
```

```python
# lenta.py, ruta B
import hashlib

FUNCION = "scrypt"
COSTO_VIEJO = {"n": 2**14, "r": 8, "p": 1}
COSTO_GUIA = {"n": 2**17, "r": 8, "p": 1}


def calcular(contrasena, salt, costo):
    return hashlib.scrypt(contrasena.encode(), salt=salt, dklen=32,
                          n=costo["n"], r=costo["r"], p=costo["p"],
                          maxmem=256 * 1024 * 1024)
```

En scrypt, `n` y `r` deciden la memoria: 16 MiB en el costo viejo y 128 MiB en el de la guía. `maxmem` es el permiso para usarla; sin él, Python se detiene con `memory limit exceeded`.

Después, `medir.py`, igual para las dos rutas:

```python
# medir.py
import hashlib
import secrets
import time

from lenta import COSTO_GUIA, FUNCION, calcular

print("control:", calcular("prueba", bytes(16), COSTO_GUIA).hex()[:16])
salt = secrets.token_bytes(16)

inicio = time.perf_counter()
for i in range(1000000):
    hashlib.sha256(salt + str(i).encode()).digest()
tardo = time.perf_counter() - inicio
print("sha256:", round(1000000 / tardo), "por segundo")

inicio = time.perf_counter()
for i in range(50):
    calcular(str(i), salt, COSTO_GUIA)
tardo = time.perf_counter() - inicio
print(FUNCION + ":", round(50 / tardo, 1), "por segundo")
```

Lo que quizás no viste:

- `import` trae algo ya escrito: de Python (`hashlib`), de una biblioteca instalada o de **otro archivo tuyo** (`from lenta import calcular`).
- Estas funciones trabajan con **bytes**, números de 0 a 255, y no con texto. `.encode()` pasa un texto a bytes. `.hex()` muestra bytes como letras y números, dos por byte, y `[:16]` se queda con los 16 primeros.
- `secrets.token_bytes(16)` da 16 bytes al azar. `bytes(16)` da 16 ceros: solo sirve para el control.
- `time.perf_counter()` es un cronómetro: se mira antes y después, y se resta.

El programa calcula los hashes de `0`, `1`, `2`… No los compara con ninguna cuenta.

**Medir.**

1. **Predicción.** Anotá cuántos cálculos por segundo esperás de cada función y cuántas veces más rápida va a ser una.
2. Corré tres veces `python medir.py` y copiá las salidas. Puede tardar unos segundos cada vez.
3. Fijate en el control: tiene que decir `32ca1f2411258461` en la ruta A o `6751890f9a82faac` en la B. Es el resultado conocido de un caso fijo. Si no coincide, revisá `lenta.py` antes de seguir.
4. ¿Las tres corridas dieron lo mismo? ¿Qué puede cambiar entre una y otra?
5. ¿Cuánto tarda **un** cálculo lento en tu máquina? ¿Cumple la regla general de la segunda lectura?

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `ModuleNotFoundError: No module named 'cryptography'`: el entorno no está activado o falta instalar. Mirá si el renglón empieza con `(entorno)`.
- `No module named 'lenta'`: `lenta.py` no está en la misma carpeta o tiene otro nombre, como `lenta.py.txt`.
- `python3 -m venv` falla en Debian o Ubuntu porque falta un paquete: seguí por la ruta B, sin entorno, y escribí `python3` donde dice `python`.
- `pip` no encuentra un instalador para tu sistema: seguí por la ruta B.
- **Si no podés correr Python,** escribí igual los programas y las predicciones, y usá las salidas guardadas de la solución. Anotá «leído», no «ejecutado».

**Para retomar:** guardá las tres salidas, la ruta y el nombre de tu carpeta.

## 3. Cuánto lleva la lista (20 min)

De tus tres corridas, quedate con el valor del medio de cada función: ni el más alto ni el más bajo. Con una calculadora, completá. Los segundos salen de dividir cálculos por velocidad; las horas, de dividir los segundos por 3.600.

| Tarea | Cuántos cálculos | SHA-256 | Tu función lenta |
| --- | --- | --- | --- |
| Diez millones de candidatas contra una cuenta | … | … | … |
| La misma lista contra tres cuentas, cada una con su salt | … | … | … |
| La misma lista contra tres cuentas sin salt | … | … | … |
| Una contraseña que está en el puesto 500 de la lista, contra una cuenta | … | … | … |

Después contestá:

1. ¿Qué fila cambia por el salt? ¿Qué columna cambia por la función lenta?
2. ¿Qué le dirías a alguien cuya contraseña está en el puesto 500?
3. Alguien lee tu tabla y escribe: «quien se lleve nuestra tabla va a tardar esto». Corregí la frase.

**Para retomar:** guardá la tabla y las tres respuestas.

## 4. Alta e ingreso (45 min)

La tabla es un diccionario: la clave es el nombre de la cuenta y el valor, otro diccionario con el registro. `for usuario in tabla` recorre las claves, una por vuelta. Este es `cuentas.py`, para completar:

```python
# cuentas.py, para completar
import hmac
import secrets

from lenta import FUNCION, calcular


def mostrar(tabla):
    for usuario in tabla:
        registro = tabla[usuario]
        print(usuario, registro["costo"], registro["salt"][:8], registro["resultado"][:8])


def alta(tabla, usuario, contrasena, costo):
    salt = ____
    resultado = calcular(____, ____, ____)
    tabla[usuario] = {"funcion": FUNCION, "costo": ____,
                      "salt": salt.hex(), "resultado": resultado.hex()}


def ingresar(tabla, usuario, contrasena, costo_actual):
    # Si la cuenta no está en la tabla, devolver False.
    # Buscar el registro. bytes.fromhex(...) convierte el salt guardado en bytes.
    # Calcular con lo que se escribió, y con el salt y el costo del registro.
    # Comparar con hmac.compare_digest(uno, otro), que da True o False. Devolver eso.
    # costo_actual todavía no se usa: es para la parte 5.
```

`hmac.compare_digest` compara como `==`, pero sin que el tiempo que tarda dé pistas sobre en qué se diferencian los dos valores. Para comprobar un secreto se usa siempre.

Y este es `taller.py`, para copiar:

```python
# taller.py
from cuentas import alta, ingresar, mostrar
from lenta import COSTO_VIEJO

tabla = {}
alta(tabla, "irma", "vidrio azul 24", COSTO_VIEJO)
alta(tabla, "tobias", "plomo y soldadura", COSTO_VIEJO)
alta(tabla, "lena", "vidrio azul 24", COSTO_VIEJO)
mostrar(tabla)
print("irma, la correcta:", ingresar(tabla, "irma", "vidrio azul 24", COSTO_VIEJO))
print("irma, una errada:", ingresar(tabla, "irma", "vidrio rojo 24", COSTO_VIEJO))
print("irma, la de tobias:", ingresar(tabla, "irma", "plomo y soldadura", COSTO_VIEJO))
print("sin cuenta:", ingresar(tabla, "olga", "vidrio azul 24", COSTO_VIEJO))
```

1. Escribí `cuentas.py`: completá los `____` de `alta` y escribí `ingresar` siguiendo los comentarios.
2. Copiá `taller.py`.
3. **Predicción.** ¿Qué columnas van a ser iguales entre `irma` y `lena`? ¿Qué va a decir cada uno de los cuatro ingresos? ¿Qué cambia si lo corrés de nuevo?
4. Corré `python taller.py` dos veces y compará.
5. **Una prueba que tiene que salir mal.** En `alta`, cambiá la línea del salt por `salt = bytes(16)`. Anotá qué esperás y corré de nuevo. ¿Los ingresos siguen dando bien? ¿Qué se perdió? Volvé a dejar el salt al azar.
6. Con lo que viste en el paso 5, corregí esta frase: «los ingresos funcionan, así que las contraseñas están bien guardadas».

**Para retomar:** guardá `cuentas.py`, las salidas y la frase corregida.

## 5. Sin ayuda: subir el costo (30 min)

El taller arrancó con `COSTO_VIEJO` y pasa a `COSTO_GUIA`. Cambiá `ingresar` para que suba el costo de un registro viejo sin pedirle nada a la persona. `alta` no cambia. Este es `subir.py`, para copiar:

```python
# subir.py
from cuentas import alta, ingresar, mostrar
from lenta import COSTO_GUIA, COSTO_VIEJO

tabla = {}
alta(tabla, "irma", "vidrio azul 24", COSTO_VIEJO)
alta(tabla, "tobias", "plomo y soldadura", COSTO_VIEJO)
alta(tabla, "lena", "vidrio azul 24", COSTO_VIEJO)
mostrar(tabla)
print("irma, una errada:", ingresar(tabla, "irma", "vidrio rojo 24", COSTO_GUIA))
mostrar(tabla)
print("irma, la correcta:", ingresar(tabla, "irma", "vidrio azul 24", COSTO_GUIA))
mostrar(tabla)
print("irma, otra vez la correcta:", ingresar(tabla, "irma", "vidrio azul 24", COSTO_GUIA))
print("irma, otra vez una errada:", ingresar(tabla, "irma", "vidrio rojo 24", COSTO_GUIA))
mostrar(tabla)
```

1. Copiá `subir.py` y leelo sin correrlo.
2. **Predicción.** La tabla se muestra cuatro veces. Anotá, para cada una, qué cambia respecto de la anterior: en qué cuenta y en qué datos.
3. Escribí el cambio, corré `python subir.py` y compará.
4. Corré el verificador. En la [página del repositorio](https://github.com/pathsto/ciberseguridad), elegí «Code» y «Download ZIP», y descomprimilo adentro de `vitrales07`. Después:

   ```sh
   python ciberseguridad-main/tramos/criptografia/labs/07-contrasenas-guardadas/comprobar.py .
   ```

   Dice `bien` o `FALLA` en cada renglón. Si no podés bajarlo, con `subir.py` tenés lo principal: mirá que la errada no cambie nada y que la correcta cambie una sola cuenta.
5. ¿Qué le pasa al registro de `tobias`, que no volvió? Elegí una de las dos salidas de la lectura 3 y escribí qué va a notar él.

**Para retomar:** guardá `cuentas.py`, la salida de `subir.py` y la del verificador.

## 6. Sin ayuda: la tabla de la relojería (30 min)

En papel. Caso ficticio, con valores inventados. Una relojería guarda cuentas para que sus clientes sigan cada reparación. Donde dos comienzos coinciden, los valores completos también. Todos los costos llevan un carril.

| Cuenta | Función y costo | Salt | Resultado | Último ingreso |
| --- | --- | --- | --- | --- |
| abril | sha256 | `5e1c…` | `90ab…` | ayer |
| bruno | argon2id, 19456 KiB, 2 pasadas | `77d0…` | `c41f…` | ayer |
| carla | argon2id, 19456 KiB, 2 pasadas | `77d0…` | `c41f…` | hace un mes |
| dario | argon2id, 9216 KiB, 2 pasadas | `0b93…` | `2e68…` | hace dos años |
| elsa | argon2id, 47104 KiB, 1 pasada | `e2a7…` | `71b5…` | ayer |

En la máquina del local se midieron 2.000.000 de SHA-256 por segundo y 50 de Argon2id con 19456 KiB y 2 pasadas.

El 23 de diciembre de 2026, la guía de OWASP daba por equivalentes estos mínimos de Argon2id, con un carril: 47104 KiB y 1 pasada; 19456 y 2; 12288 y 3; 9216 y 4; 7168 y 5.

Entregá:

1. Por cada cuenta: si está bien guardada, qué dato de la fila lo decide y qué harías, y cuándo.
2. Cuánto llevaría, en esa máquina, una lista de diez millones contra `abril`. Y contra `bruno` y `carla` juntas.
3. **La novedad.** El 10 de mayo se corrigió el programa, y ese día `abril` entró y su registro pasó a Argon2id con un salt nuevo. El 3 de junio aparece en una carpeta pública una copia de la tabla **del 1 de mayo**. La dueña anota: «lo de abril ya está resuelto». Escribí un dictamen de esa nota, a quiénes les pedirías algo, en qué orden y por qué.
4. Qué no podés saber con estos datos.

**Para retomar:** guardá tu dictamen antes de abrir la solución.
