# Cinco fallas que la prueba no ve

La práctica suma 175 minutos en cinco partes. Podés cortar al terminar cualquiera. Si la hacés en dos sesiones, el mejor corte es al final de la parte 2.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de correr algo**, escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con la biblioteca instalada:** Linux, Mac o Windows, con Python 3.9.2 o posterior. Hacés todo.
- **Sin instalar:** leés los mismos programas, escribís las pruebas en papel y comparás tus predicciones con las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

El taller, el cuaderno y las claves son inventados. `copias.py` tiene fallas a propósito: **no lo uses para proteger nada**. No pongas una contraseña tuya en ningún paso.

**Si algo falla de una manera que la consigna no anuncia, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el [README del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/15-errores-que-pasan).

## 1. Leer e instalar (40 min)

**Las lecturas (20 min).** Las dos están en inglés.

De [A04:2025](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), de OWASP, leé la sección «Description», con su lista de preguntas. *Initialization vector* es otro nombre del nonce; *seed*, la semilla; *key derivation function*, una función que saca una clave de otro secreto.

1. Copiá las preguntas de la lista que servirían para revisar un programa que guarda copias cifradas en un disco. Dejá afuera las que hablan de otra cosa, y decí de qué.
2. ¿Alguna pregunta manda a mirar qué hace el programa cuando la comprobación falla?

Del [README de Wycheproof](https://github.com/C2SP/wycheproof), leé el comienzo y «Getting started».

3. ¿Para quién dice que son estos casos?
4. Según el paso 4, ¿contra qué se compara el resultado de tu programa?

Si una página no abre, contestá con las lecturas de la clase y anotá que no la cotejaste.

**La instalación (20 min).** La **terminal** es el programa donde se escriben comandos: se llama Terminal en Linux y en Mac, y PowerShell en Windows. Escribí un comando, apretá Enter y esperá a que termine.

1. Conseguí el laboratorio. Con `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/15-errores-que-pasan
   ```

   `git clone` descarga el repositorio y `cd` entra en una carpeta. Sin `git`, descargá el [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), descomprimilo y entrá con `cd` en esa misma carpeta del laboratorio.
2. Creá un **entorno virtual**, una carpeta con su propio Python, e instalá ahí la biblioteca:

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   Una **biblioteca** es código que escribieron otros y que tu programa puede usar. `pip` la descarga; `--only-binary=:all:` acepta solo instaladores ya armados, y lo que está entre comillas pide esa versión o una posterior. El último comando muestra cuál quedó: anotala.

   En Windows, el primero es `py -m venv .venv`, y desde ahí y en toda la práctica escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`.
3. Prepará tu copia. Vas a cambiar la copia, nunca el original:

   ```sh
   cp -r entrega trabajo
   ```

   `cp -r` copia una carpeta con todo lo que tiene adentro. Corré esto una sola vez.

Sin instalar: hacé las lecturas y abrí los programas en la [página del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/15-errores-que-pasan).

**Para retomar:** guardá tus respuestas y la versión.

## 2. La única prueba pasa (30 min)

1. Corré la prueba que vino con el programa:

   ```sh
   .venv/bin/python trabajo/pruebas.py
   ```

2. Usalo como lo usaría el taller. Guardá una copia y restaurala:

   ```sh
   .venv/bin/python trabajo/copias.py guardar 2026-11-03
   .venv/bin/python trabajo/copias.py restaurar 2026-11-03
   ```

3. **La predicción.** Alguien que puede escribir en la carpeta cambia un bit de la copia, sin la clave. ¿Qué va a decir el programa? ¿Cómo va a quedar `trabajo/cuaderno.txt`? Corré los dos y abrí el cuaderno:

   ```sh
   .venv/bin/python cambiar_byte.py trabajo/copia-2026-11-03.json
   .venv/bin/python trabajo/copias.py restaurar 2026-11-03
   ```

4. Recuperá el cuaderno para seguir: `cp entrega/cuaderno.txt trabajo/`.
5. Abrí `trabajo/copias.py` con un editor de texto. Esto es lo que quizás no viste antes:

   | En el programa | Qué hace |
   | --- | --- |
   | `import …` y `from … import …` | Traen código de otro archivo o de una biblioteca |
   | `b"campanas-001"` | La `b` indica **bytes**: números de 0 a 255, uno por carácter en este caso |
   | `.encode()` y `.decode()` | Convierten un texto en bytes, y bytes en un texto |
   | `.hex()` y `bytes.fromhex(…)` | Escriben bytes con los dígitos 0 a 9 y a a f, dos por byte, y al revés |
   | `.ljust(32, b"0")[:32]` | Completa con ceros hasta 32 y se queda con los primeros 32 |
   | `try` y `except` | Intenta lo primero; si aparece un error, hace lo segundo |
   | `with open(…) as archivo` | Abre un archivo, para leerlo o para escribirlo si dice `"w"`, y lo cierra al terminar |
   | `json.dump` y `json.load` | Guardan un diccionario en un archivo y lo leen |

6. **Buscá las cinco fallas.** Son de uso, no de programación: el programa hace lo que dice. Las lecturas ya mostraron algunas: acá las tenés que ubicar en el programa y decir qué rompen. Para cada una anotá:

   | Línea | Qué promesa rompe | Pregunta de OWASP que la encuentra | ¿Se ve en un resultado, armando la situación o solo leyendo? |
   | --- | --- | --- | --- |

   Dedicale unos 15 minutos. La lista está al comienzo de la parte 3: no la mires antes. Una de las cinco no aparece en la lista de preguntas de OWASP. ¿Cuál?
7. Anotá también una decisión del programa que esté **bien** tomada, y qué evita.

Sin instalar: **salidas A** para los puntos 1 a 3.

**Para retomar:** guardá tu tabla.

## 3. Primero las pruebas (45 min)

Las cinco fallas: el nonce es fijo, el error de verificación se ignora, el código para retirar una copia sale de `random`, la frase se usa como clave y la clave de las copias está en el código. Compará con tu tabla.

**No corrijas nada todavía.** Vas a escribir pruebas en `trabajo/pruebas.py`, debajo de «Escribí tus pruebas acá». Cada una es una función con un nombre que empieza con `prueba_`. Después de cada una, corré el archivo: tiene que decir `FALLA`. No cambies en `copias.py` los nombres de las funciones ni lo que reciben.

1. **El nonce, resuelto.** Copiá `prueba_nonce_distinto` de la segunda lectura, correlo y mirá que falle.
2. **El error ignorado, a medio hacer.** Completá los dos puntos suspensivos:

   ```python
   def prueba_copia_alterada():
       copia = copias.cifrar(CLAVE, "colada 41", FECHA)
       assert …            # el control: intacta, abre y da el texto
       cifrado = bytearray.fromhex(copia["cifrado"])
       cifrado[0] ^= 1
       copia["cifrado"] = cifrado.hex()
       assert se_rechaza(…)
   ```

   `bytearray` es una lista de bytes que se puede cambiar, y `^= 1` da vuelta un bit. A `se_rechaza`, que ya está en el archivo, se le pasa la función **sin paréntesis** y después sus datos: `se_rechaza(copias.abrir, …)`.
3. **El código con `random`, sola.** `random.seed(7)` fija la semilla. Agregá `import random` arriba, con los otros. ¿Qué tiene que pasar con dos códigos pedidos con la misma semilla?
4. **La frase como clave, sola.** Hacé una copia con `cifrar_con_frase`. Después ponete en el lugar de quien leyó el programa y prueba una frase: fabricá la clave completándola con ceros, como hace `clave_de_frase`, y dásela a `copias.abrir`. Una copia bien hecha tiene que rechazarla. No olvides el control: con `abrir_con_frase`, la frase correcta abre.
5. **La clave en el código.** Decidí: ¿la mostraría alguna prueba que compare lo que sale? Si no, escribí qué línea la delata y qué tuvo que pasar para que alguien la vea. Si además escribís una prueba que quite el archivo de la clave, hacé que aparte `clave.txt` si existe y lo devuelva al terminar: el verificador le da uno al programa bueno, y vos vas a tener el tuyo en la parte 4.
6. Tu prueba del punto 4 falla hoy. ¿Podés estar seguro de que es por la frase? Mirá qué devuelve `abrir` cuando la clave no es la correcta.
7. Corré el verificador. Prueba **tus pruebas**: las corre contra un programa bueno y contra otros a los que les dejó una sola falla. Antes, anotá qué esperás:

   ```sh
   .venv/bin/python comprobar.py pruebas
   ```

   Si dice «REVISAR», esa prueba no distingue el programa malo del bueno. Los dos renglones que empiezan con «dato» no son errores: guardalos para la parte 4.

Si aparece `NameError`, falta un `import` o hay un nombre mal escrito. Si aparece `IndentationError`, revisá los espacios del comienzo de cada renglón.

Sin instalar: escribí las pruebas en papel, predecí cuáles fallan y compará con las **salidas B**.

**Para retomar:** guardá `trabajo/pruebas.py` y la salida.

## 4. Corregir de a una y repetir (35 min)

Trabajá en `trabajo/copias.py`. Después de **cada** arreglo, predecí qué pruebas pasan y cuáles siguen fallando, y corré `trabajo/pruebas.py`.

1. **Los casos publicados, antes de tocar nada.** `publicados.py` le da a tu función `abrir` los 81 casos `ModifiedTag`, y además 81 controles con el tag correcto. Predecí los dos números y corré los dos comandos. El segundo se los da directo a la biblioteca:

   ```sh
   .venv/bin/python publicados.py
   .venv/bin/python publicados.py --biblioteca
   ```

   ¿Quién acepta las copias alteradas?
2. **El error ignorado.** Hacé que `abrir` deje pasar el error en lugar de devolver algo. Quien la llame no puede confundir un error con un cuaderno. Corré tus pruebas y otra vez `publicados.py`. ¿Qué dicen ahora los 81 casos sobre las otras cuatro fallas?
3. **El nonce.** Como en la segunda lectura.
4. **El código.** `import secrets` y `secrets.token_hex(16)`, que da 32 dígitos hexadecimales.
5. **La frase.** Agregá el `import` arriba, y convertí la frase con Argon2id, con los valores mínimos de la guía de OWASP:

   ```python
   from cryptography.hazmat.primitives.kdf.argon2 import Argon2id

   def clave_de_frase(frase, salt):
       return Argon2id(salt=salt, length=32, iterations=2, lanes=1, memory_cost=19456).derive(frase.encode())
   ```

   Falta tu parte. `cifrar_con_frase` tiene que elegir un salt con `os.urandom(16)` y guardarlo en la copia: `copia["salt"] = salt.hex()`. `abrir_con_frase` tiene que leerlo de ahí.
6. **La clave.** Antes de cambiarla, hacé una copia más: `.venv/bin/python trabajo/copias.py guardar 2026-11-02`. Después corré `.venv/bin/python crear_clave.py`, que deja una clave nueva en `trabajo/clave.txt`, y hacé que `leer_clave` la lea. `CARPETA` ya está en el programa:

   ```python
   with open(os.path.join(CARPETA, "clave.txt"), encoding="utf-8") as archivo:
       return bytes.fromhex(archivo.read())
   ```

   Predecí qué pasa si restaurás la copia del 2026-11-02, que nadie tocó. Correlo.
7. ¿Por qué no alcanzaba con mudar la misma clave a `clave.txt`? La carpeta del programa la ven quienes colaboran con el taller. ¿Qué harías con las copias viejas?
8. Corré todo junto y, antes, anotá qué esperás. El verificador revisa tus pruebas y tu programa:

   ```sh
   .venv/bin/python comprobar.py
   ```

9. Mirá los dos renglones de «dato». Si tus pruebas no notan una frase pasada por SHA-256, ¿están mal? ¿Qué línea delataría ese programa?
10. Con todo corregido, ¿qué puede hacer todavía alguien que escribe en la carpeta y no tiene la clave? Nombrá dos cosas.

Sin instalar: **salidas C** para los puntos 1 y 2, **salidas D** para los arreglos, y **salidas E** para la copia vieja. Escribí en papel las líneas que cambiarías.

**Para terminar con la computadora:** borrá la carpeta `.venv` desde el administrador de archivos. En Linux y en Mac puede estar oculta, porque su nombre empieza con un punto.

**Para retomar:** guardá tus dos archivos, las salidas y tus respuestas.

## 5. El inventario de estampillas (25 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

Un club de filatelia guarda cifrado el inventario de cada socio: qué estampillas tiene y dónde las guarda. El programa lo escribió un asistente y vino con pruebas y un informe. Los datos son del caso, escritos para la clase; no son salidas de un programa.

| | Qué se miró | Qué se encontró |
| --- | --- | --- |
| A | Prueba 1 | Cifra y abre 500 inventarios. Los 500 vuelven iguales |
| B | Prueba 2 | Altera un inventario y anota «rechazado» si `abrir` termina en cualquier error. Dio «rechazado». El error fue `TypeError`: a `abrir` le faltaba un dato |
| C | Prueba 3 | Cifra mil inventarios seguidos, sin cerrar el programa. Salen mil nonces distintos |
| D | El código que elige el nonce | Es un contador. Empieza en 1 cada vez que se abre el programa y no se guarda en ningún lado |
| E | Prueba 4 | Le pasa los 81 casos `ModifiedTag` a la biblioteca, sin usar `abrir`. Se rechazan los 81 |
| F | La clave | Es una sola, siempre la misma. Se lee de `clave.txt`, que está en la carpeta del programa. Esa carpeta se sube entera a un repositorio que ven todos los socios |
| G | El uso | El programa se abre todos los jueves, y ese día se cifran los inventarios que cambiaron |

Este es el informe:

1. «Nuestro programa rechaza un inventario alterado: lo muestran las pruebas 2 y 4.»
2. «El nonce no se repite. Lo probamos con mil inventarios.»
3. «La clave no está en el código, así que quien mira el repositorio no la tiene.»
4. «La prueba 1 no muestra nada, así que se puede borrar.»
5. «La biblioteca rechaza esos 81 tags alterados.»

Entregá:

- un dictamen de cada punto y con qué fila: **correcto** si las filas lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- para el 1 y el 2, la prueba que escribirías, con su control, y qué esperás que dé hoy. Si no se puede saber, decilo;
- qué corregirías primero y por qué;
- qué no se sabe con estas filas.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS, con Python 3.12.8 y cryptography 51.0.1.

**Salidas A.** Parte 2, puntos 1 a 3:

```text
pasa   prueba_ida_y_vuelta

Copia guardada: copia-2026-11-03.json
Cuaderno restaurado. Renglones: 3

primer byte cifrado, antes:   1b
primer byte cifrado, después: 1a
Cuaderno restaurado. Renglones: 0
```

`trabajo/cuaderno.txt` quedó vacío: 0 bytes.

**Salidas B.** Las pruebas de la solución contra el programa sin corregir, y el verificador:

```text
pasa   prueba_ida_y_vuelta
FALLA  prueba_nonce_distinto - AssertionError()
FALLA  prueba_copia_alterada - AssertionError()
FALLA  prueba_codigo_sin_semilla - AssertionError()
FALLA  prueba_frase_completada - AssertionError()
```

```text
== pruebas
bien    tus pruebas pasan con un programa sin las cinco fallas
bien    tus pruebas notan el nonce repetido
bien    tus pruebas notan el error de verificación ignorado
bien    tus pruebas notan el código hecho con random
bien    tus pruebas notan la frase usada como clave
dato    la clave escrita en el código: tus pruebas no la notan
dato    una frase pasada por SHA-256, con salt: tus pruebas no la notan
Todo pasa.
```

**Salidas C.** `publicados.py`, primero con el programa sin corregir y después con `--biblioteca`:

```text
casos con el tag alterado: 81
  rechazados: 0
  aceptados:  81
controles con el tag correcto: 81
  abren bien: 81
```

```text
casos con el tag alterado: 81
  rechazados: 81
  aceptados:  0
controles con el tag correcto: 81
  abren bien: 81
```

Con el error ignorado ya corregido, y las otras cuatro fallas todavía ahí, tu programa da lo mismo que `--biblioteca`.

**Salidas D.** Las pruebas de la solución después de corregir **solo** el error ignorado:

```text
pasa   prueba_ida_y_vuelta
FALLA  prueba_nonce_distinto - AssertionError()
pasa   prueba_copia_alterada
FALLA  prueba_codigo_sin_semilla - AssertionError()
FALLA  prueba_frase_completada - AssertionError()
```

Con cada arreglo siguiente pasa una más. Después de la frase, pasan las cinco.

**Salidas E.** Última línea de `restaurar 2026-11-02`, con la clave nueva. El cuaderno no cambió:

```text
cryptography.exceptions.InvalidTag
```

> **Fuente:** las lecturas son [A04:2025 Cryptographic Failures](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es), y el README de [Wycheproof](https://github.com/C2SP/wycheproof), de C2SP y colaboradores, [Apache 2.0](https://github.com/C2SP/wycheproof/blob/main/LICENSE). Los 81 casos son de Wycheproof; de dónde salen y qué se cambió está en `wycheproof/ORIGEN.md`, en el laboratorio. Los valores de Argon2id, de la [guía de contraseñas de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), mirados el 23 de diciembre de 2026. `Argon2id` y `AESGCM`, en la documentación de [cryptography](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/), que solo se enlaza. El programa, las pruebas y los casos son propios.
