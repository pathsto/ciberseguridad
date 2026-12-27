Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

Si no tenés la biblioteca, seguí en papel cada prueba y cada falla.

## 1. Por qué no están protegidos

Son seis fallas:

| Promesa | Qué lo muestra | Qué puede hacer alguien |
| --- | --- | --- |
| 1 | `nonce = numero.to_bytes(12, "big")`. En lo guardado, la ficha 8 tiene el mismo nonce el lunes y hoy | Con las dos copias y uno de los textos, leer el otro. Con AES-GCM, además, puede llegar a fabricar filas que abren |
| 2 | `info=b"club/v1"`: el nombre de la tabla no entra en la cuenta | Con la clave de `cuotas`, la contadora abre las fichas |
| 3 | El `None` de `encrypt` y de `decrypt` | Sin ninguna clave, copiar la ficha 3 al lugar de la 8. Abre sin avisar |
| 4 | `HKDF(…).derive(frase.encode())` | Con el archivo, probar frases a toda velocidad: HKDF es rápida |
| 4 | `hashlib.sha256(SALT + …)` en `alta` | Lo mismo con las contraseñas |
| 5 | Un solo `SALT` para todas. `baltasar` y `profe-lidia` tienen el mismo resultado | Saber quiénes repiten contraseña, y probar cada candidata contra todas las cuentas a la vez |

La segunda empeora la primera: como la clave es la misma, la ficha 8 y la cuota 8 también comparten clave y nonce.

El comentario del programa, «cada fila tiene su número, así no se repite», es cierto entre filas y falso entre dos versiones de la misma fila.

## 2. La ficha 8

Dice hoy: «Ficha 8. Jimena, florete. No combate hasta agosto: muñeca derecha.»

```python
import json

with open("guardado.json", encoding="utf-8") as archivo:
    guardado = json.load(archivo)
sabido = "Ficha 8. Jimena, florete. Apta sin restricciones hasta diciembre de 2027.".encode()
lunes = bytes.fromhex(guardado["copia-del-lunes"]["fichas"]["8"]["cifrado"])[:-16]
hoy = bytes.fromhex(guardado["hoy"]["fichas"]["8"]["cifrado"])[:-16]
print(bytes(a ^ b ^ c for a, b, c in zip(lunes, sabido, hoy)).decode())
```

Lo hicieron posible dos cosas: el nonce repetido con la misma clave, y conocer uno de los dos textos. La clave no apareció nunca.

**El objetivo 1 queda en «logrado»** si encontraste las seis, cada una con su línea o su dato, si el texto coincide y si dijiste qué dos cosas lo hicieron posible. La de SHA-256 y la del salt único pueden venir juntas, si dijiste las dos. También vale contar como una de las dos cosas que estaban las dos copias.

## 3. Un programa que cumple

Cambia esto de `archivo.py`. El `import os` va con los otros, y también `from cryptography.hazmat.primitives.kdf.argon2 import Argon2id`. `SALT` ya no se usa.

```python
def lenta(salt, texto):
    """Argon2id, con un mínimo de la guía de OWASP: 19 MiB, 2 pasadas, 1 carril."""
    return Argon2id(salt=salt, length=32, iterations=2, lanes=1, memory_cost=19 * 1024).derive(texto.encode())


def clave_para(datos, frase, tabla):
    if "salt" not in datos:
        datos["salt"] = os.urandom(16).hex()
    secreto = lenta(bytes.fromhex(datos["salt"]), frase)
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=f"club/v2/{tabla}".encode()).derive(secreto)


def guardar(datos, clave, tabla, numero, texto):
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), f"tabla={tabla};numero={numero}".encode())
    datos[tabla][str(numero)] = {"nonce": nonce.hex(), "cifrado": cifrado.hex()}


def leer(datos, clave, tabla, numero):
    fila = datos[tabla][str(numero)]
    asociados = f"tabla={tabla};numero={numero}".encode()
    return AESGCM(clave).decrypt(bytes.fromhex(fila["nonce"]), bytes.fromhex(fila["cifrado"]), asociados).decode()


def alta(datos, usuario, contrasena):
    salt = os.urandom(16)
    datos["cuentas"][usuario] = {"salt": salt.hex(), "resultado": lenta(salt, contrasena).hex()}


def entra(datos, usuario, contrasena):
    if usuario not in datos["cuentas"]:
        return False
    cuenta = datos["cuentas"][usuario]
    return hmac.compare_digest(cuenta["resultado"], lenta(bytes.fromhex(cuenta["salt"]), contrasena).hex())
```

La frase pasa una vez por la función lenta, y HKDF separa las tablas. También valen `hashlib.scrypt`, PBKDF2 o bcrypt con los valores de la guía, una derivación lenta por tabla con su propio salt, o datos asociados con el número solo, porque cada tabla ya tiene su clave.

**No valen,** aunque los datos vayan y vuelvan:

| Arreglo | Por qué no |
| --- | --- |
| `NONCE = os.urandom(12)` arriba del programa | Se sortea una vez por corrida: todas las filas de ese día lo comparten |
| Un salt al azar que no se guarda | Al volver a abrir el archivo sale otra clave, y nada abre |
| HKDF con un salt al azar y sin función lenta | Sigue siendo rápida: el salt viaja en el mismo archivo |
| SHA-256 con un salt por cuenta | Arregla la promesa 5 y no la 4 |
| Guardar el número adentro de la fila y usar ese al leer | La fila movida trae su propio número y abre |
| Datos asociados en `fichas` y no en `cuotas` | Una cuota movida abre: la promesa 3 vale para las dos tablas |

**El objetivo 2 queda en «logrado»** si tu programa pasa las pruebas de la parte 4, también la de la fila movida en `cuotas`, si la frase y las contraseñas van por una función lenta con los valores de la guía y si un archivo guardado se vuelve a abrir con la misma frase.

Queda algo sin cubrir: una versión vieja de la fila 8, repuesta en el lugar de la 8, abre. Ninguna de las cinco promesas lo pide.

## 4. Las pruebas

```python
def prueba_guardar_otra_vez():
    datos = archivo.nuevo()
    clave = archivo.clave_para(datos, FRASE, "fichas")
    nonces = []
    for numero in (3, 8, 8, 8, 3):
        archivo.guardar(datos, clave, "fichas", numero, "algo")
        nonces.append(datos["fichas"][str(numero)]["nonce"])
    assert len(set(nonces)) == 5


def prueba_la_contadora_no_abre_fichas():
    datos = archivo.nuevo()
    fichas = archivo.clave_para(datos, FRASE, "fichas")
    cuotas = archivo.clave_para(datos, FRASE, "cuotas")
    archivo.guardar(datos, fichas, "fichas", 3, "tres")
    assert archivo.leer(datos, fichas, "fichas", 3) == "tres"
    assert se_rechaza(archivo.leer, datos, cuotas, "fichas", 3)


def prueba_fila_movida():
    datos = archivo.nuevo()
    clave = archivo.clave_para(datos, FRASE, "fichas")
    archivo.guardar(datos, clave, "fichas", 3, "tres")
    archivo.guardar(datos, clave, "fichas", 8, "ocho")
    assert archivo.leer(datos, clave, "fichas", 8) == "ocho"
    datos["fichas"]["8"] = datos["fichas"]["3"]
    assert se_rechaza(archivo.leer, datos, clave, "fichas", 8)


def prueba_contrasenas_iguales():
    datos = archivo.nuevo()
    archivo.alta(datos, "una", "la misma")
    archivo.alta(datos, "otra", "la misma")
    assert datos["cuentas"]["una"] != datos["cuentas"]["otra"]
    assert archivo.entra(datos, "una", "la misma") and not archivo.entra(datos, "una", "otra cosa")
```

Con el programa recibido, las cuatro dan `FALLA` con `AssertionError`, y la de ida y vuelta pasa. Con el corregido pasan las cinco.

**Repetí `prueba_fila_movida` con `cuotas` en lugar de `fichas`,** porque la promesa 3 vale para las dos tablas. Con el programa recibido también da `FALLA`, y con el corregido pasa. Si tu programa protege solo las fichas, esta es la que lo nota. Sirve para comprobar tu programa: no hace falta que la hayas escrito vos.

**Para probar tus pruebas,** volvé a poner en tu programa una falla por vez. Cada una tiene que hacer fallar por lo menos una:

| Falla | La nota |
| --- | --- |
| El nonce es el número de fila | Guardar otra vez |
| El nonce se sortea una vez, arriba del programa | Guardar otra vez |
| El `info` no lleva la tabla | La contadora no abre fichas |
| Los datos asociados son `None` | Fila movida |
| El salt de las cuentas es fijo | Contraseñas iguales |

**La promesa 4** no se ve en un resultado: SHA-256 y Argon2id devuelven 32 bytes. Se lee en la línea que llama a la función lenta y se compara con la guía de OWASP.

**El objetivo 3 queda en «logrado»** cuando tus pruebas fallan con el recibido, pasan con el tuyo y notan las cinco, si cada una que busca un rechazo muestra también que sin el defecto se acepta, y si dijiste qué línea cumple la promesa 4 y de dónde salen los valores.

## 5. Lo que ya estaba

- **Las filas.** Se abren con el programa viejo y se guardan de nuevo con el corregido. Después se borran las viejas, también de la copia del lunes.
- **Las cuentas.** No se pueden pasar sin la contraseña. Se hace cuando cada persona ingresa, después de comprobarla. A quien no vuelve se le pide que la cambie, o se envuelve su resultado viejo con la función lenta. También vale pedirles a todos que la cambien.
- **La frase.** Conviene cambiarla. Con una copia vieja se la puede probar a toda velocidad, y si es la misma, abre también lo nuevo.
- **Lo que no vuelve.** Quien se llevó la copia del lunes la sigue teniendo, con sus filas y sus cuentas viejas. Hay que dar por leídas las fichas que se puedan recuperar como la 8 y pedir que cambien las contraseñas, también en otros sitios donde las usen.

**El objetivo 4 queda en «logrado»** si lo que decidiste para las filas, las cuentas y la frase es alguna de estas salidas y si dijiste que la copia que alguien se llevó no se arregla. No cambiar la frase vale solo si diste una razón que conteste la de acá.

## 6. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su caso como una prueba y correla con los dos programas. Vale lo que da.

> **Fuente:** el caso, el programa y las pruebas son propios. Los resultados salen de correrlos con cryptography 51.0.1 y 48.0.1. Los valores de Argon2id y las maneras de pasar cuentas viejas, adaptados de [Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que un nonce repetido en AES-GCM permite falsificar, del §5.1.1 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), que solo se enlaza.
