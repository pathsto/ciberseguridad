# Cambiar un pago sin la clave, y hacer que se note

Lo esencial de la práctica suma 147 minutos en seis partes. Hay además dos secciones **optativas**, al final de las partes 1 y 2, que agregan 28. Lo demás de la clase se hace entero sin ellas. Podés cortar al terminar cualquiera. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de correr algo**, escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con la biblioteca instalada:** Linux, Mac o Windows, con Python 3.9.2 o posterior. Hacés todo.
- **Sin instalar:** leés los mismos programas, escribís las mismas predicciones y las comparás con las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

Los pagos y las personas son inventados. **AES-CTR aparece solo como demostración**: no lo uses así para proteger nada.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el [README del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/05-cifrado-autenticado).

## 1. Instalar (25 min)

La **terminal** es el programa donde se escriben comandos: se llama Terminal en Linux y en Mac, y PowerShell en Windows. Escribí un comando, apretá Enter y esperá a que termine.

1. Conseguí el laboratorio. Con `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/05-cifrado-autenticado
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

   | Parte | Qué hace |
   | --- | --- |
   | `.venv/bin/python` | Usa el Python del entorno, no el del sistema |
   | `-m pip install` | `pip` descarga e instala bibliotecas |
   | `--only-binary=:all:` | Acepta solo instaladores ya armados. Si no hay uno para tu equipo, falla enseguida en lugar de intentar compilar |
   | `"cryptography>=48.0.1"` | Esa versión o una posterior. Las comillas evitan que la terminal interprete el `>` |

   En Windows, desde acá y en toda la práctica, escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`.
4. Comprobá qué versión quedó, y anotala:

   ```sh
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   `-c` corre el programa que está entre comillas. `import` carga una biblioteca para poder usarla.

Sin instalar: abrí los programas en la [página del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/05-cifrado-autenticado).

**Para retomar:** guardá la versión. La carpeta `.venv` queda ahí; no hay que instalar de nuevo.

### Optativa: leer la norma (20 min)

**Esta parte es optativa.** Si la salteás, no ves en la norma misma qué entra y qué sale del cifrado autenticado. La segunda y la tercera lectura ya lo cuentan: pasá a la parte 2.

Abrí el [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html#section-2.1), en inglés, y leé los §§2.1 y 2.2. Son unas dos páginas. *Octet string* es una secuencia de bytes; *MUST*, algo obligatorio; *MAY*, algo permitido. Contestá con la frase que lo sostiene:

1. ¿Cuáles son las cuatro entradas del cifrado? Marcá cuál es secreta y cuál no se cifra.
2. ¿Qué dos cosas puede devolver el descifrado?
3. ¿Hay que poner el nonce en los datos asociados para que quede protegido?
4. ¿Qué ejemplos da de datos que conviene autenticar sin cifrar?

**Para retomar:** guardá tus cuatro respuestas.

## 2. Cambiar un monto sin la clave (22 min)

1. Abrí `ctr.py` con un editor de texto. No hace falta entender cada línea. Esto es lo que quizás no viste antes:

   | En el programa | Qué hace |
   | --- | --- |
   | `from … import …` | Trae una parte de una biblioteca |
   | `os.urandom(32)` | Pide 32 bytes al azar al sistema |
   | `PAGO.encode()` y `.decode()` | Convierten un texto en bytes, y bytes en un texto |
   | `sys.argv` | La lista de lo que escribiste después de `python`: el nombre del programa y los dos números |
   | `f"… {largo}"` | Un texto que lleva adentro el valor de una variable |
   | `if __name__ == "__main__":` | Lo que sigue se corre solo si ejecutás este archivo, no si otro lo importa |

   Buscá la función `cambiar`. ¿Qué datos recibe? ¿Está la clave entre ellos? El signo `^` es la operación XOR: da vuelta los bits que la **máscara** tiene en 1.
2. El pago es `monto=0100 pesos; octubre`. Numerá los caracteres desde 0 y anotá en qué lugar está cada dígito.
3. El programa recibe dos números: el lugar del byte y la máscara. Este repite el caso de la lectura:

   ```sh
   .venv/bin/python ctr.py 6 8
   ```

   Compará las dos filas de bytes. ¿Cuántos cambiaron? ¿Apareció algún error?
4. **La predicción.** Con la tabla de bits de la primera lectura, escribí qué monto va a aparecer en cada caso y recién después correlo:

   | Lugar | Máscara | Bits que da vuelta | Predicción | Salió |
   | --- | --- | --- | --- | --- |
   | 7 | 8 | `1000` | | |
   | 7 | 1 | `0001` | | |
   | 7 | 4 | `0100` | | |
   | 6 | 10 | `1010` | | |

   Una de las cuatro no deja un número. ¿Cuál, y por qué?
5. ¿Qué necesitó saber quien hizo el cambio? ¿Qué no necesitó?

Sin instalar: **salidas A**.

**Para retomar:** guardá la tabla y tu respuesta.

### Optativa: buscar otras máscaras (8 min)

**Esta parte es optativa.** Si la salteás, no practicás la cuenta al revés, del monto a la máscara. Nada de lo que sigue la usa: pasá a la parte 3.

Sin probar al azar, encontrá el lugar y la máscara que convierten `0100` en `0200`, y los que lo convierten en `9100`. Escribí la cuenta antes de correrlos.

**Para retomar:** guardá tus dos cuentas.

## 3. El mismo cambio con AES-GCM (20 min)

1. Abrí `gcm.py`. Buscá dónde se cifra, dónde se descifra y qué hace `except InvalidTag`. `from ctr import …` trae funciones del programa anterior: el cambio lo hace el mismo código.
2. **La predicción.** El texto tiene 25 bytes. ¿Cuántos va a tener cifrado, y por qué? Corré `.venv/bin/python gcm.py`, que no cambia nada.
3. Predecí y corré:

   ```sh
   .venv/bin/python gcm.py 6 8
   .venv/bin/python gcm.py 40 1
   ```

   ¿A qué parte pertenece el byte 40?
4. ¿El mensaje dice qué byte cambió? ¿Se ve en algún momento el monto alterado?
5. Con estas salidas, ¿podés decir que hubo un ataque? ¿Qué otra causa da el mismo mensaje?

Sin instalar: **salidas B**.

**Para retomar:** guardá tus respuestas. Si cortás acá, la próxima vez abrí la terminal en la misma carpeta.

## 4. Dos registros cambiados de lugar (40 min)

En la libreta de noviembre hay un registro para Ilda y otro para Tomasa, los dos con AES-GCM.

1. Vas a trabajar sobre una copia:

   ```sh
   mkdir trabajo
   cp registros.py trabajo/
   ```

   `mkdir` crea una carpeta y `cp` copia un archivo. Abrí `trabajo/registros.py`. Mirá `guardar` y `abrir`: las dos reciben `persona`. ¿Dónde la usan?
2. **La predicción.** Alguien que no tiene la clave cambia de lugar los dos registros enteros. ¿Van a abrir? ¿Qué va a mostrar la libreta?

   ```sh
   .venv/bin/python trabajo/registros.py intercambiar
   ```

3. Explicá en dos o tres frases por qué pasó. ¿Qué comprobó AES-GCM en cada registro? ¿Qué nadie le dijo?
4. **Corregilo** en tu copia, poniendo a quién pertenece cada registro en los datos asociados. Cambiá primero **solo** `guardar`, predecí qué va a pasar con la libreta sin intercambiar nada y corré `.venv/bin/python trabajo/registros.py`. Después cambiá `abrir`.
5. Volvé a correr `intercambiar`. Después corré el verificador y, antes, anotá qué esperás que diga:

   ```sh
   .venv/bin/python comprobar.py
   ```

   Prueba tu copia con otros nombres y otros montos. Si dice «REVISAR», muestra qué prueba no pasó.
6. Otra persona propone que `guardar` agregue el nombre al registro, `{"nonce": …, "cifrado": …, "persona": persona}`, y que `abrir` use como datos asociados `registro["persona"].encode()`. ¿Qué daría `intercambiar` con ese cambio? Razonalo primero. Si querés, probalo en otra copia.

Sin instalar: para los puntos 2 y 3, **salidas C**. Escribí en papel las líneas que cambiarías y contestá el 6. Vas a comparar con la solución después de guardar tu resultado.

**Para retomar:** guardá tu copia, las salidas de antes y de después, y tu explicación.

## 5. El registro de octubre (15 min)

1. **La predicción.** Con tu copia ya corregida, alguien reemplaza el registro de noviembre de Ilda por el de octubre, que también era de ella. ¿Abre?

   ```sh
   .venv/bin/python trabajo/registros.py viejo
   ```

2. ¿Por qué tu corrección no lo frena? El texto dice «octubre»: ¿alcanza con eso?
3. Escribí qué datos asociados usarías para que se rechace y **de dónde los saca** quien abre. No hace falta programarlo.
4. Con ese cambio, ¿qué dos cosas podría hacer todavía alguien que escribe en la carpeta y no tiene la clave?

Sin instalar: **salidas D**, que son de la copia corregida.

**Para terminar con la computadora:** borrá la carpeta `.venv` desde el administrador de archivos. En Linux y en Mac puede estar oculta, porque su nombre empieza con un punto.

## 6. El banco de semillas (25 min)

Las dos vías hacen esta parte igual, en papel. Caso ficticio.

Un banco de semillas tiene tres cámaras frías. En cada una, un equipo manda la temperatura cada diez minutos a un receptor, que la muestra en un tablero. Los mensajes de las tres llegan por el mismo cable, en cualquier orden. Los datos son del caso, escritos para la clase; no son salidas de un programa.

| | Qué se miró | Qué se encontró |
| --- | --- | --- |
| A | Un mensaje en el cable | `camara=2`, `hora=14:00`, un nonce y el texto cifrado |
| B | El programa que manda | Cifra la temperatura con AES-GCM, siempre en cinco caracteres, como `-18.0`. Usa un nonce nuevo cada vez. Los datos asociados son la cámara, `camara=2`, y nada más |
| C | El programa que recibe | Toma la cámara que viene en el mensaje y la usa como datos asociados. Si abre, anota la temperatura en el renglón de esa cámara, con la hora que viene en el mensaje |
| D | El mismo programa, ante `InvalidTag` | Descarta el mensaje. El tablero sigue mostrando la última temperatura que abrió bien, sin ningún aviso |
| E | Las claves | Hay una sola, y la tienen los tres equipos y el receptor |

Este es el informe de Abel, que instaló el sistema:

1. «Si alguien en el cable cambia `camara=2` por `camara=3`, el receptor rechaza el mensaje.»
2. «Está mal que el receptor use la cámara que viene en el mensaje: así se puede hacer pasar una lectura de la 2 por una de la 3.»
3. «La hora está protegida, porque el mensaje va cifrado.»
4. «Si un mensaje abre con `camara=2`, salió del equipo de la cámara 2.»
5. «Si alguien arruina los mensajes en el camino, el tablero lo va a mostrar.»

Entregá:

- un dictamen de cada punto: qué prueba lo sostiene o lo contradice;
- los dos cambios que harías primero y por qué esos;
- para cada cambio, una prueba que hoy falle y después pase;
- qué dice de verdad un número en ese tablero, y qué no.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en macOS, con Python 3.12.8 y cryptography 51.0.1. La clave y el nonce son al azar: si lo corrés, los bytes cifrados son otros y lo demás es igual.

**Salidas A.** `ctr.py` con `6 8` está en la primera lectura. Estas son las cuatro de la tabla, sin las filas de bytes:

```text
7 8    se descifra como:  monto=0900 pesos; octubre
7 1    se descifra como:  monto=0000 pesos; octubre
7 4    se descifra como:  monto=0500 pesos; octubre
6 10   se descifra como:  monto=:100 pesos; octubre
```

**Salidas B.** `gcm.py` sin cambios, con `6 8` y con `40 1`:

```text
texto original:    monto=0100 pesos; octubre
bytes del texto:   25
bytes cifrados:    41
se descifra como:  monto=0100 pesos; octubre

texto original:    monto=0100 pesos; octubre
bytes del texto:   25
bytes cifrados:    41
RECHAZADO: InvalidTag. No hay ningún texto para mostrar.

texto original:    monto=0100 pesos; octubre
bytes del texto:   25
bytes cifrados:    41
RECHAZADO: InvalidTag. No hay ningún texto para mostrar.
```

**Salidas C.** `registros.py intercambiar`, antes de corregirlo:

```text
Libreta de noviembre:
  Ilda: monto=0300 pesos; noviembre
  Tomasa: monto=0700 pesos; noviembre
Después de intercambiar los dos registros, sin usar la clave:
  Ilda: monto=0700 pesos; noviembre
  Tomasa: monto=0300 pesos; noviembre
```

**Salidas D.** `registros.py viejo`, ya corregido:

```text
Libreta de noviembre:
  Ilda: monto=0300 pesos; noviembre
  Tomasa: monto=0700 pesos; noviembre
Con el registro de octubre de Ilda en el lugar del de noviembre:
  Ilda: monto=0900 pesos; octubre
  Tomasa: monto=0700 pesos; noviembre
```

> **Fuente:** las entradas y salidas se leen en los §§2.1 y 2.2 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html). Qué es un entorno virtual y cómo se crea, en la documentación de [venv](https://docs.python.org/es/3/library/venv.html), que en español tiene partes en inglés. `AESGCM` e `InvalidTag`, en [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography. Todos solo se enlazan. El laboratorio y los casos son propios.
