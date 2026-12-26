# Dos claves de un solo secreto

Lo esencial de la práctica son las partes 1, 3, 4, 5 y 6, y suma 140 minutos. La parte 2 y una lectura, al final de la parte 1, son **optativas** y agregan 45. Lo demás de la clase se hace entero sin ellas. Podés cortar al terminar cualquiera. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 5 y 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de correr algo**, escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con la biblioteca instalada:** Linux, Mac o Windows, con Python 3.9.2 o posterior. Hacés todo.
- **Sin instalar:** leés los mismos programas, escribís las mismas predicciones y las comparás con las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

Las planillas, las personas y los secretos son inventados. **No pongas una contraseña tuya en ningún paso.** `pin.py` es una demostración insegura: busca un PIN que él mismo sorteó.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el [README del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/08-derivar-claves).

## 1. Instalar (20 min)

La **terminal** es el programa donde se escriben comandos: se llama Terminal en Linux y en Mac, y PowerShell en Windows. Escribí un comando, apretá Enter y esperá a que termine.

1. Conseguí el laboratorio. Con `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/08-derivar-claves
   ```

   `git clone` descarga el repositorio y `cd` entra en una carpeta. Sin `git`, descargá el [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), descomprimilo y entrá con `cd` en esa misma carpeta del laboratorio.
2. Creá un **entorno virtual**: una carpeta con su propio Python, donde se instalan bibliotecas sin tocar el resto del sistema. Una **biblioteca** es código que escribieron otros y que tu programa puede usar.

   ```sh
   python3 -m venv .venv
   ```

   `python3` es el programa que corre Python, `-m venv` usa su módulo para crear entornos y `.venv` es el nombre de la carpeta. En Windows es `py -m venv .venv`.
3. Instalá la biblioteca adentro de ese entorno:

   ```sh
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   `pip` descarga e instala bibliotecas. `--only-binary=:all:` acepta solo instaladores ya armados: si no hay uno para tu equipo, falla enseguida en lugar de intentar compilar. Lo que está entre comillas pide esa versión o una posterior.

   En Windows, desde acá y en toda la práctica, escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`.
4. Comprobá qué versión quedó, y anotala:

   ```sh
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   `-c` corre el programa que está entre comillas. `import` carga una biblioteca para poder usarla.
5. Prepará tus copias. Vas a cambiar las copias, nunca los originales:

   ```sh
   mkdir trabajo
   cp caso.py tren.py trabajo/
   ```

   `mkdir` crea una carpeta y `cp` copia archivos. En Windows, copiá de a uno: `cp caso.py trabajo/` y después `cp tren.py trabajo/`.

Sin instalar: abrí los programas en la [página del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/08-derivar-claves).

**Para retomar:** guardá la versión. La carpeta `.venv` queda ahí; no hay que instalar de nuevo.

### Optativa: leer las normas (25 min)

**Esta parte es optativa.** Si la salteás, no ves en las normas para qué sirve `info` ni por qué una clave va para un solo uso. Las tres lecturas ya lo explican: pasá a la parte 3, o a la 2 si querés hacerla.

Las dos están en inglés. Del [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html#section-3.2), leé los §§3.2 y 4. De la [SP 800-57 del NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), el §5.2: empieza en la página 33 y sigue en la 34, según el número impreso al pie. En total son unas dos páginas.

| En el texto | Qué es |
| --- | --- |
| *input keying material*, IKM | El secreto del que se parte |
| *bind* | Atar una cosa a otra: acá, la clave a su uso |
| *low entropy* | Que sale de pocos valores probables |
| *dictionary attack* | Probar una lista de contraseñas probables |
| *shall* | Algo obligatorio en la norma |

Contestá con la frase que lo sostiene:

1. Según el §3.2 del RFC, ¿para qué está `info`? ¿Qué ejemplos da de lo que puede llevar?
2. ¿Qué requisito técnico tiene que cumplir `info`?
3. Según el §4, ¿qué puede hacer HKDF con la entropía que hay, y qué no?
4. Contra quien prueba contraseñas hacen falta dos ingredientes. ¿Cuál acepta HKDF y cuál no trae?
5. El §5.2 del NIST da tres razones para no usar una clave en dos cosas. ¿Cuál pesa más en las planillas del tren?
6. ¿En qué caso admite que una sola clave dé dos servicios?

Si un documento no abre, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá tus seis respuestas.

## 2. Optativa: un caso con resultado conocido (20 min)

**Esta parte es optativa.** Si la salteás, no comprobás que tu biblioteca da el resultado que publica el RFC. En la parte 3, el verificador prueba tu función con otros secretos: pasá a esa parte.

¿Cómo sabés que estás usando bien HKDF? Todas las claves se ven igual de raras. Hace falta un caso publicado, con sus datos y su resultado.

1. Abrí el [apéndice A.1 del RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html#appendix-A.1). Trae los cuatro datos y dos resultados: `PRK`, que es un paso intermedio, y `OKM`, que es la clave que sale.
2. Abrí `trabajo/caso.py` con un editor de texto y completá `IKM`, `SALT`, `INFO`, `LARGO` (la `L` del RFC) y `OKM`. Los datos están en **hexadecimal**: cada byte se escribe con dos caracteres, del 0 al 9 y de la `a` a la `f`. Copiá sin el `0x` del comienzo y sin lo que está entre paréntesis.
3. **La predicción.** ¿Cuántos caracteres va a tener la salida, si `L` cuenta bytes? Corré:

   ```sh
   .venv/bin/python trabajo/caso.py
   ```

   Tiene que decir `coincide:  True`. Si dice `False`, compará lo que copiaste, dato por dato. Si aparece `ValueError`, quedó un carácter que no es hexadecimal.
4. **La predicción.** Cambiá el último dígito de `INFO`: `f9` por `f8`. ¿Cuántos caracteres de la salida van a quedar iguales, en el mismo lugar? Correlo y mirá los primeros diez. Después volvé a poner `f9`.
5. ¿Qué demuestra que el caso coincida? ¿Qué error de tu próximo programa no detectaría?

Sin instalar: **salidas A**.

**Para retomar:** guardá las dos salidas.

## 3. Una clave por planilla (40 min)

1. Abrí `trabajo/tren.py`. No hace falta entender cada línea. Esto es lo que quizás no viste antes:

   | En el programa | Qué hace |
   | --- | --- |
   | `from … import …` | Trae una parte de una biblioteca |
   | `os.urandom(32)` | Pide 32 bytes al azar al sistema |
   | `.encode()` y `.decode()` | Convierten un texto en bytes, y bytes en un texto |
   | `.hex()` y `bytes.fromhex(…)` | Muestran bytes en **hexadecimal**, con dos caracteres por byte, del 0 al 9 y de la `a` a la `f`, y al revés |
   | `try` y `except InvalidTag` | Intenta algo. Si la biblioteca avisa `InvalidTag`, sigue por el otro camino. Ese aviso es una **excepción**: corta el programa, salvo que el código diga qué hacer |
   | `nonce` | Un valor que AES-GCM pide en cada cifrado y que no se repite con la misma clave. No es secreto y se guarda junto a lo cifrado |
   | `sys.argv` | La lista de lo que escribiste después de `python` |
   | `f"… {uso}"` | Un texto que lleva adentro el valor de una variable |

   Mirá `derivar`. Recibe `secreto` y `uso`. ¿Qué hace con `uso`?
2. **La predicción.** Tal como está, ¿qué va a abrir quien se lleve la clave de la caldera? Corré:

   ```sh
   .venv/bin/python trabajo/tren.py
   .venv/bin/python trabajo/tren.py filtrar caldera
   ```

   El primero muestra el comienzo de cada clave y abre las planillas. El segundo prueba qué se abre con una sola cosa filtrada.
3. **Escribí `derivar`** en tu copia. Tiene que devolver una clave de 32 bytes con HKDF, SHA-256 y el `SALT` del programa, y un info que cambie según `uso` y nada más. La segunda lectura muestra cómo se llama en Python.
4. **La predicción.** Completá la tabla antes de correr nada, con «abre» o «se rechaza»:

   | Se filtra | Pasajeros | Caldera |
   | --- | --- | --- |
   | `caldera` | | |
   | `pasajeros` | | |
   | `secreto` | | |

   Después corré las tres, con `filtrar caldera`, `filtrar pasajeros` y `filtrar secreto`. Compará.
5. El programa prueba lo filtrado de dos maneras: como clave y como si fuera el secreto. ¿Por qué hace falta probar la segunda?
6. Corré el verificador. Antes, anotá qué esperás que diga:

   ```sh
   .venv/bin/python comprobar.py
   ```

   Prueba tu función con otros secretos. Si dice «REVISAR», muestra qué no pasó.
7. Al taller, ¿qué le mandarías: el secreto, el programa, el salt, el info o una clave? Decí cuáles podría tener sin problema.

Si `derivar` da un error, leé la última línea del mensaje. `TypeError` suele querer decir que falta `.encode()`. `AlreadyFinalized`, que usaste dos veces el mismo `HKDF(…)`. Si no lo encontrás, copiá de nuevo `tren.py` y empezá otra vez.

Sin instalar: para el punto 2, **salidas B**; para el 4, **salidas C**. Escribí `derivar` en papel y comparala con la solución después de guardar tu resultado.

**Para retomar:** guardá tu copia, la tabla y la salida del verificador.

## 4. El mismo salt y el mismo info (15 min)

1. En tu copia, hacé que `derivar` use el mismo info para los dos usos, por ejemplo `"tren-vapor/v1"`.
2. **La predicción.** ¿Va a aparecer algún error? ¿Qué va a mostrar `tren.py`? ¿Y `filtrar caldera`? Corré los dos.
3. ¿Qué se perdió? ¿Qué sigue funcionando? ¿Con cuál de los dos comandos te diste cuenta, sin mirar las claves?
4. Un compañero propone: «Para evitarlo, que el salt sea `os.urandom(32)` adentro de `derivar`». Las claves serían distintas. ¿Qué dejaría de andar?
5. Volvé a tu versión de la parte 3 y corré otra vez `comprobar.py`.

Sin instalar: **salidas D**.

**Para retomar:** guardá las salidas y tus respuestas.

## 5. Sin ayuda: ¿HKDF o una función lenta? (35 min)

**El PIN (15 min).** `pin.py` sortea un PIN de cuatro cifras, cifra una nota con una clave que saca de él con HKDF y después lo busca. Para buscar usa solo lo que está a la vista.

1. **La predicción.** ¿Cuántos intentos hacen falta, como mucho? ¿Cuánto va a tardar? Correlo tres veces:

   ```sh
   .venv/bin/python pin.py
   ```

2. La clave tiene 32 bytes. ¿Por qué se la encontró igual?
3. La última línea mide un cálculo de Argon2id en tu máquina y hace la cuenta para los 10.000. ¿Alcanza para proteger un PIN?

Sin instalar: **salidas E**.

**Los cinco secretos (20 min).** Caso ficticio. Un taller de globos aerostáticos quiere derivar claves para sus archivos. Tiene estos cinco secretos:

| | El secreto | De dónde salió |
| --- | --- | --- |
| A | 32 bytes, en un archivo | De `os.urandom` |
| B | `El viento del norte no perdona, 1987` | Lo eligió la dueña |
| C | `40718265` | Ocho cifras que sorteó una caja fuerte al fabricarla |
| D | Doce palabras en un papel, separadas por espacios | Un programa sorteó cada una entre 2.048 |
| E | 64 caracteres hexadecimales | Es el SHA-256 de la contraseña que usa todo el taller |

Para cada uno, escribí:

- quién eligió, y entre cuántos valores, si se puede contar;
- si va HKDF, una función lenta o ninguna de las dos alcanza;
- qué parte del secreto te podría haber engañado.

Para C, calculá cuánto llevaría recorrer todos los valores con Argon2id, con el tiempo que midió `pin.py`.

Por último, corregí esta frase, en dos o tres renglones: «con HKDF y un salt largo, una contraseña débil queda convertida en una clave fuerte».

**Para retomar:** guardá la tabla y la frase corregida.

**Para terminar con la computadora:** borrá la carpeta `.venv` desde el administrador de archivos. En Linux y en Mac puede estar oculta, porque su nombre empieza con un punto.

## 6. Sin ayuda: la salina (30 min)

Las dos vías hacen esta parte igual, en papel. Caso ficticio.

Una salina tiene doce piletas, con doce sensores en cada una. Cada sensor manda sus mediciones cifradas con AES-GCM a la oficina. Los datos son del caso, escritos para la clase; no son salidas de un programa.

| | Qué se miró | Qué se encontró |
| --- | --- | --- |
| A | El secreto | 32 bytes de `os.urandom`. Está solo en la computadora de la oficina |
| B | Cómo se deriva cada clave | HKDF con SHA-256. El salt es uno para todos y está escrito en el programa. El info es `"pileta"` seguido del número de pileta y el número de sensor, sin nada en el medio |
| C | Cada sensor | Tiene guardada su clave, y nada más. La oficina se la cargó al instalarlo |
| D | Un robo | El martes se llevaron el sensor 3 de la pileta 7. El miércoles pusieron otro en el mismo lugar, y el programa le derivó su clave como siempre |
| E | La copia del secreto | Un pendrive en el comedor, con el secreto cifrado. La clave que lo abre sale de la contraseña de la encargada, con HKDF, un salt al azar y el info `respaldo`. El salt está en el mismo pendrive |

Este es el informe de Rufino, que instaló el sistema:

1. «El salt es el mismo para todos los sensores y está a la vista: es lo primero que hay que cambiar.»
2. «Por el robo no hace falta cambiar la clave de los sensores que están en los otros 143 lugares.»
3. «El sensor nuevo ya tiene su clave, así que la del robado no sirve más.»
4. «No hay dos sensores con la misma clave.»
5. «Quien encuentre el pendrive tendría que adivinar una clave de 32 bytes.»

Entregá:

- un dictamen de cada punto: qué dato lo sostiene o lo contradice;
- los dos cambios que harías primero y por qué esos;
- para cada cambio, una prueba que hoy falle y después pase;
- qué quedaría sin proteger, y algo que no se puede saber con estos datos.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, del 23 de diciembre de 2026, en macOS con Python 3.12.8 y cryptography 51.0.1. El secreto, los nonces y el PIN son al azar: si lo corrés, cambian el comienzo de las claves, el PIN y los tiempos. Las de la parte A son siempre iguales.

**Salidas A.** `caso.py` completo, y con el último dígito de `INFO` cambiado:

```text
salida:    3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865
coincide:  True

salida:    9cb41d4b92ce7c7709c40f48fd3f9fa44c30bbb3d76dd55f3bec92e870d0fe5ec45a22f6b49cb6e91937
coincide:  False
```

**Salidas B.** `tren.py` y `tren.py filtrar caldera`, tal como vienen:

```text
pasajeros: clave d0a78471…, vagón 2, asiento 11: Nélida, viaja con silla de ruedas
caldera: clave d0a78471…, 9 de junio: se cambió la válvula 2

Se filtró: caldera
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: 9 de junio: se cambió la válvula 2
```

**Salidas C.** Con `derivar` ya escrita, las tres filtraciones:

```text
Se filtró: caldera
  pasajeros: RECHAZADO (InvalidTag)
  caldera: 9 de junio: se cambió la válvula 2

Se filtró: pasajeros
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: RECHAZADO (InvalidTag)

Se filtró: secreto
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: 9 de junio: se cambió la válvula 2
```

**Salidas D.** Con el mismo info para los dos usos:

```text
pasajeros: clave cdc64052…, vagón 2, asiento 11: Nélida, viaja con silla de ruedas
caldera: clave cdc64052…, 9 de junio: se cambió la válvula 2

Se filtró: caldera
  pasajeros: vagón 2, asiento 11: Nélida, viaja con silla de ruedas
  caldera: 9 de junio: se cambió la válvula 2
```

**Salidas E.** `pin.py`, tres veces:

```text
largo de la clave: 32 bytes
HKDF: abrió con el PIN 6989, en el intento 6990, en 0.022 segundos
Argon2id: un cálculo lleva 0.0130 segundos; los 10000, unos 130 segundos

largo de la clave: 32 bytes
HKDF: abrió con el PIN 0392, en el intento 393, en 0.001 segundos
Argon2id: un cálculo lleva 0.0123 segundos; los 10000, unos 123 segundos

largo de la clave: 32 bytes
HKDF: abrió con el PIN 2002, en el intento 2003, en 0.006 segundos
Argon2id: un cálculo lleva 0.0125 segundos; los 10000, unos 125 segundos
```

> **Fuente:** el caso de la parte 2 es el del apéndice A.1 del [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html#appendix-A.1); las preguntas de la parte 1, sobre sus §§3.2 y 4 y sobre el §5.2 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). `HKDF` y `Argon2id`, en [Key derivation functions](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/), y `AESGCM` e `InvalidTag`, en [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography. Los valores de Argon2id de `pin.py` son un mínimo de la [guía de contraseñas de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El RFC y la documentación solo se enlazan. El laboratorio y los casos son propios.
