# Copias que la notebook no puede abrir

La práctica suma 185 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de correr algo** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python:** en Linux, macOS o Windows, con Python 3.9.2 o posterior. Hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas predicciones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. El taller, los archivos y las claves son inventados, y todo queda en tu computadora: las «personas» y las «máquinas» de esta práctica son carpetas.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el [README del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/10-copias-para-el-taller).

## 1. Instalar y hacer una copia (40 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. En macOS y en Linux se llama Terminal; en Windows, PowerShell.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta del laboratorio. `cd` cambia de carpeta: escribí `cd`, un espacio y la ruta hasta `tramos/criptografia/labs/10-copias-para-el-taller`, o arrastrá la carpeta a la ventana para que la escriba sola. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `primera_copia.py`.
3. Creá un **entorno virtual**: una carpeta con su propio Python, donde se instalan bibliotecas sin tocar el resto de la computadora. Después **activalo**, para que `python` sea el de esa carpeta. Un comando por renglón.

   En Linux y macOS:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   ```

   En Windows:

   ```powershell
   py -m venv trabajo\entorno
   trabajo\entorno\Scripts\Activate.ps1
   ```

4. Instalá la biblioteca. `pip` es el programa que las descarga; `--only-binary=:all:` le pide una versión ya preparada, para no tener que compilar nada:

   ```sh
   python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.
5. Abrí `primera_copia.py` con un editor de texto y leelo antes de correrlo. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `from … import …` | Trae una herramienta que escribió otra persona, de una biblioteca |
   | `b"Martes…"` | La `b` pide los **bytes** del texto: los números de 0 a 255 con los que se guarda. Se cifran bytes |
   | `.decode()` | El camino inverso: de bytes a texto |
   | `Suite(…)` | Elige las tres piezas de HPKE: cómo se encapsula el secreto, cómo se deriva la clave y con qué se cifra |
   | `SUITE.encrypt(texto, publica, info=…)` | Cifra con la clave pública |
   | `SUITE.decrypt(copia, privada, info=…)` | Abre con la clave privada |

6. **La predicción.** ¿Las dos copias del mismo texto van a ser iguales? ¿Abren las dos? Escribilo, corré `python primera_copia.py` y compará.
7. En el renglón que empieza con `texto =`, poné un texto tuyo mucho más corto o más largo, sin acentos: detrás de `b` Python no los acepta. Con la primera corrida, predecí cuánto va a medir la copia. Corré otra vez.
8. ¿Qué puede averiguar alguien que ve el archivo cifrado y no tiene ninguna clave?

Sin instalar: **salidas A**.

**Para retomar:** guardá tus predicciones y la salida. Cada vez que abras una terminal nueva, repetí el `cd` y el comando que activa el entorno.

## 2. Leer la especificación (25 min)

Abrí el [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html#section-9.1), en inglés. Leé el §9.1 hasta donde empieza el 9.1.1 y después el [§9.7.3](https://www.rfc-editor.org/rfc/rfc9180.html#section-9.7.3), que es un párrafo. Es más o menos una página, y es denso: leelo dos veces.

Palabras que ayudan: *sender*, quien manda; *recipient*, quien recibe; *skR*, la clave privada de quien recibe; *PSK*, una clave que las dos partes ya compartían; *replay*, repetir un mensaje viejo; *forward secrecy*, que exponer una clave hoy no abra lo que se cifró antes.

Los modos son cuatro: Base, PSK, Auth y AuthPSK. Contestá, y al lado de cada respuesta copiá las palabras que la sostienen:

1. ¿En qué modos se prueba quién mandó? ¿Cuál falta en esa lista?
2. `SUITE.encrypt` recibe el texto, la clave pública y el info. ¿Hay algo ahí que solo tenga quien manda? ¿Con cuál de los modos coincide?
3. En el modo Base, ¿qué tiene que cumplirse para que los mensajes sigan siendo secretos? ¿Hasta cuándo?
4. ¿Contra qué repeticiones protege HPKE? En este laboratorio cada archivo se cifra con un `encrypt` aparte, que empieza de cero. ¿Le sirve esa protección?

**Para retomar:** guardá tus cuatro respuestas.

## 3. Guardar una clave de dos partes (35 min)

1. Corré `python preparar.py`. Crea estas carpetas dentro de `trabajo`:

   | Carpeta | Hace de | Tiene |
   | --- | --- | --- |
   | `taller` | la computadora del taller | las dos partes de la clave privada |
   | `notebook` | la notebook de Odilia | las dos partes de la clave pública y los archivos originales |
   | `ajena` | otra organización cualquiera | otra clave privada |

   Mirá las medidas que muestra y comparalas con la tabla de la lectura 3. En los archivos de claves, cada byte está escrito con dos caracteres.
2. Abrí `hibrida.py`. `def` define una función, y `return` dice qué devuelve. Le faltan dos pasos.
3. Corré `python check.py`. Va a marcar todo con `REVISAR`, porque las funciones todavía devuelven `None`, que es «nada».
4. **Paso 1:** completá `armar_privada`. Reemplazá `return None` por lo que falta. La lectura 3 muestra el ejemplo.
5. **Paso 2:** completá `armar_publica`. Es la misma idea con otras tres herramientas, que ya están en los `import` de arriba. Lo que se escribe dentro de la función va con cuatro espacios adelante.
6. Después de cada paso, predecí cuántas marcas quedan y corré `python check.py`.
7. Tu compañera de trabajo propone: «En lugar de cargar la parte X25519, creemos una nueva con `generate()`; total, mide lo mismo». ¿Qué diría `check.py`, y por qué?

`bash check.sh` hace lo mismo que `python check.py`. Si en 25 minutos no sale, seguí con las **salidas C** y volvé a esta parte después de leer la solución.

Sin instalar: escribí las dos funciones en papel y compará el largo de cada parte con las **salidas B**.

**Para retomar:** guardá tu `hibrida.py`.

## 4. ¿Qué abre y qué no? (40 min)

1. Leé `respaldar.py`, que corre en la notebook. ¿Qué claves lee? Corrélo con `python respaldar.py`. Al lado de cada archivo muestra una **huella**: los primeros 16 caracteres del SHA-256 del original. Copiá las tres huellas **en papel**.
2. Leé `abrir.py`. `try` quiere decir «intentá esto». Si la biblioteca avisa que algo no salió, lo hace con una **excepción**, y se corre lo que está en el `except` de ese nombre. `InvalidTag` es la del cifrado autenticado; `TypeError`, la de quien recibe una cosa de otro tipo.
3. **La predicción.** Copiá la tabla y completala antes de correr nada:

   | Prueba | ¿Cuáles de las tres copias abren? ¿Por qué? |
   | --- | --- |
   | 1. El taller, con su clave privada | |
   | 2. La notebook, con lo que tiene | |
   | 3. Otra organización, con su clave privada | |
   | 4. El taller, con otro uso en el info | |
   | 5. El taller, después de que alguien intercambió dos copias | |
   | 6. El taller, después de que alguien puso un `visitas.txt` inventado | |
   | 7. El taller, después de que alguien repuso una copia vieja | |

4. Corré las cuatro primeras y compará:

   ```sh
   python abrir.py
   python abrir.py --con notebook
   python abrir.py --con ajena
   python abrir.py --uso taller/fotos/v1
   ```

5. `tercero.py` hace de alguien de afuera: puede escribir en la carpeta de copias y tiene la clave pública. Leelo y buscá si abre alguna clave privada. Después, la prueba 5:

   ```sh
   python tercero.py intercambiar
   python abrir.py
   ```

6. La prueba 6. El primer comando vuelve a hacer copias buenas:

   ```sh
   python respaldar.py
   python tercero.py inventar
   python abrir.py
   ```

   Compará las huellas con las que copiaste en papel. ¿Cuál cambió? Explicá con el §9.1 por qué abrió. ¿Por qué servía tener las huellas en papel, y qué habría pasado si estuvieran en la carpeta de copias?
7. La prueba 7. Hacé copias buenas y dejá que el tercero se guarde una:

   ```sh
   python respaldar.py
   python tercero.py llevarse
   ```

   Abrí `trabajo/notebook/originales/visitas.txt` con el editor, cambialo por `Martes, San Roque: la llave ahora la tiene Elvio` y guardalo. Después:

   ```sh
   python respaldar.py
   python tercero.py reponer
   python abrir.py
   ```

   ¿Qué dato tendría que llevar el info para que esto no abra? ¿De dónde lo sacaría el taller?

Sin instalar: **salidas C**.

**Para retomar:** guardá la tabla con tus predicciones y lo que dio cada prueba.

## 5. La prueba de recuperación (20 min)

1. Hacé copias buenas con `python respaldar.py` y anotá las huellas. Guardá la clave privada en un segundo lugar. `cp -r` copia una carpeta entera:

   ```sh
   cp -r trabajo/taller trabajo/caja
   ```

2. **Se pierde una parte.** Predecí qué pasa si el taller se queda sin la mitad X25519, y si alguien intenta completarla con una mitad ajena. `mv` mueve un archivo y `cp` lo copia:

   ```sh
   mv trabajo/taller/privada-x25519.txt trabajo/perdida.txt
   python abrir.py
   cp trabajo/ajena/privada-x25519.txt trabajo/taller/privada-x25519.txt
   python abrir.py
   ```

   Suponé que `caja` no existiera. ¿Qué le queda al taller de lo respaldado, y de dónde lo saca?
3. **La recuperación.** Corré `python abrir.py --con caja` y compará las huellas con las que anotaste. ¿Qué te dice esa comparación que no te decía «ABRE»?
4. **Claves nuevas.** Este comando reemplaza las claves del taller y de la notebook, y no toca las copias:

   ```sh
   python preparar.py --claves-nuevas
   ```

   Predecí qué dan `python abrir.py` y `python abrir.py --con caja`, y corrélos. Ahora suponé que la clave de `caja` no la tiene el taller, sino alguien que la copió. ¿Qué protegió el cambio y qué no?

Sin instalar: **salidas D**.

**Para retomar:** guardá tus respuestas. Al terminar la clase, borrá la carpeta `trabajo`: tiene las claves de prueba y el entorno virtual.

## 6. Los informes de las cuevas (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un grupo de exploración de cuevas guarda en secreto dónde están las que tienen pinturas antiguas, para que nadie las dañe. Usa HPKE en modo Base, con la misma biblioteca que vos. Todas las fechas son de marzo de 2026.

| | Constancia |
| --- | --- |
| A | Las tres tablets del grupo cifran informes con la clave pública del grupo. No tienen la privada, y borran cada informe después de mandarlo |
| B | La clave pública está en la página del grupo, para que cualquier vecino pueda avisar de una cueva |
| C | El info de todos los informes es `cuevas/informe/v1`. Está escrito en la misma página |
| D | Los informes llegan a una carpeta en línea. Cualquiera que tenga el enlace puede leerla y agregar archivos |
| E | El 5 apareció un informe que dice ser de la tablet 2. Cuenta una visita del 4. Abrió con la clave privada del grupo |
| F | La tablet 2 estuvo sin batería, en un armario de la sede, del 1 al 10 |
| G | El 8 robaron la computadora de la sede. Tenía la clave privada en un archivo sin cifrar. Hasta ese día se usó solo ahí |
| H | El 9 usaron la segunda copia de la clave, que estaba en la casa de Bruno. Con ella abrieron los 40 informes que había en la carpeta |

Este es el resumen que circula:

1. «El informe del 5 lo mandó la tablet 2: si no, no habría abierto con la clave del grupo.»
2. «Quien tenga la computadora y el enlace a la carpeta puede leer los 40 informes.»
3. «Como la copia de Bruno abre todo, alcanza con seguir usando esa clave.»
4. «El informe del 5 lo mandó un vecino.»
5. «Si el info hubiera llevado la fecha, el informe del 5 no habría abierto.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice o si la razón que da no vale, **sin sustento** si ninguna lo muestra ni lo contradice;
- qué harías hoy, en orden, y qué ya no se puede arreglar;
- un cambio para poder saber qué tablet mandó cada informe, y cómo lo comprobarías con un caso que tiene que pasar y otro que no;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en macOS, con Python 3.12.16 y cryptography 51.0.1. Detrás de `$` está el comando.

**Salidas A.** `primera_copia.py`, como se entrega y con el texto `No`:

```text
$ python primera_copia.py
El texto mide 49 bytes. La copia mide 1185
Cifré dos veces el mismo texto. Las dos copias son iguales: False
La primera abre: Martes: San Roque. La llave queda bajo la maceta.
La segunda abre: Martes: San Roque. La llave queda bajo la maceta.
```

```text
El texto mide 2 bytes. La copia mide 1138
Cifré dos veces el mismo texto. Las dos copias son iguales: False
La primera abre: No
La segunda abre: No
```

**Salidas B.** `preparar.py`, y `check.py` con las dos funciones sin completar, con el paso 1 y completas:

```text
$ python preparar.py
trabajo/taller/privada-mlkem.txt: 64 bytes
trabajo/taller/privada-x25519.txt: 32 bytes
trabajo/ajena/privada-mlkem.txt: 64 bytes
trabajo/ajena/privada-x25519.txt: 32 bytes
trabajo/notebook/publica-mlkem.txt: 1184 bytes
trabajo/notebook/publica-x25519.txt: 32 bytes
Tres archivos inventados en trabajo/notebook/originales
```

```text
$ python check.py
REVISAR  armar_privada, con una clave. la función devuelve None: falta completarla, o falta return
REVISAR  armar_publica, con una clave. la función devuelve None: falta completarla, o falta return
REVISAR  armar_privada, con otra clave. la función devuelve None: falta completarla, o falta return
REVISAR  armar_publica, con otra clave. la función devuelve None: falta completarla, o falta return
Para revisar: 4 de 4
```

```text
$ python check.py
bien     armar_privada, con una clave
REVISAR  armar_publica, con una clave. la función devuelve None: falta completarla, o falta return
bien     armar_privada, con otra clave
REVISAR  armar_publica, con otra clave. la función devuelve None: falta completarla, o falta return
Para revisar: 2 de 4
```

```text
$ python check.py
bien     armar_privada, con una clave
bien     armar_publica, con una clave
bien     armar_privada, con otra clave
bien     armar_publica, con otra clave
Todo coincide: las claves guardadas se vuelven a armar
```

**Salidas C.** Las siete pruebas de la parte 4, en orden:

```text
$ python respaldar.py
medidas.txt      huella 03082ca0b5e0062a  copia de 1193 bytes
presupuesto.txt  huella 0cda6010d632d88a  copia de 1183 bytes
visitas.txt      huella b32fb97b06ae90b1  copia de 1185 bytes

$ python abrir.py
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella b32fb97b06ae90b1  Martes, San Roque: la llave queda bajo la maceta

$ python abrir.py --con notebook
NO ABRE  medidas.txt      TypeError: esta clave no es privada
NO ABRE  presupuesto.txt  TypeError: esta clave no es privada
NO ABRE  visitas.txt      TypeError: esta clave no es privada

$ python abrir.py --con ajena
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag

$ python abrir.py --uso taller/fotos/v1
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag
```

```text
$ python tercero.py intercambiar
Intercambié las copias de visitas.txt y medidas.txt

$ python abrir.py
NO ABRE  medidas.txt      InvalidTag
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
NO ABRE  visitas.txt      InvalidTag
```

```text
$ python tercero.py inventar
Puse un visitas.txt inventado en lugar de la copia verdadera

$ python abrir.py
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella 27be9aa65e4dc0fc  Martes, San Roque: dejar la puerta abierta para el flete
```

Con el original cambiado. La huella de ese archivo puede darte otra si el editor agrega o saca un renglón vacío:

```text
$ python tercero.py llevarse
Me guardé la copia de visitas.txt de hoy

$ python respaldar.py
medidas.txt      huella 03082ca0b5e0062a  copia de 1193 bytes
presupuesto.txt  huella 0cda6010d632d88a  copia de 1183 bytes
visitas.txt      huella c230e254bc27c907  copia de 1185 bytes

$ python tercero.py reponer
Puse de nuevo la copia de visitas.txt que me había guardado

$ python abrir.py
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella b32fb97b06ae90b1  Martes, San Roque: la llave queda bajo la maceta
```

**Salidas D.** La parte 5, con el original ya cambiado. Primero sin la mitad X25519, después con una mitad ajena y después con `caja`:

```text
$ python respaldar.py
medidas.txt      huella 03082ca0b5e0062a  copia de 1193 bytes
presupuesto.txt  huella 0cda6010d632d88a  copia de 1183 bytes
visitas.txt      huella c230e254bc27c907  copia de 1185 bytes

$ python abrir.py
Falta trabajo/taller/privada-x25519.txt

$ python abrir.py
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag

$ python abrir.py --con caja
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella c230e254bc27c907  Martes, San Roque: la llave ahora la tiene Elvio
```

Con las claves nuevas y las copias de antes:

```text
$ python preparar.py --claves-nuevas
trabajo/taller/privada-mlkem.txt: 64 bytes
trabajo/taller/privada-x25519.txt: 32 bytes
trabajo/notebook/publica-mlkem.txt: 1184 bytes
trabajo/notebook/publica-x25519.txt: 32 bytes

$ python abrir.py
NO ABRE  medidas.txt      InvalidTag
NO ABRE  presupuesto.txt  InvalidTag
NO ABRE  visitas.txt      InvalidTag

$ python abrir.py --con caja
ABRE     medidas.txt      huella 03082ca0b5e0062a  San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro
ABRE     presupuesto.txt  huella 0cda6010d632d88a  San Roque: limpiar el fuelle y cambiar 9 tubos
ABRE     visitas.txt      huella c230e254bc27c907  Martes, San Roque: la llave ahora la tiene Elvio
```

> **Fuente:** la lectura de la parte 2 es el [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html), de R. Barnes, K. Bhargavan, B. Lipp y C. Wood. `encrypt`, `decrypt` y el campo info, del manual de [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/) de cryptography; guardar y cargar cada parte, de los de [ML-KEM](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/) y [X25519](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/x25519/). El entorno virtual, de la documentación de [venv](https://docs.python.org/es/3/library/venv.html), de Python. Todos solo se enlazan. El laboratorio y los casos son propios.
