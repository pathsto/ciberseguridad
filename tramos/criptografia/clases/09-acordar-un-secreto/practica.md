# Acordar un secreto, recuperarlo y descubrir a la repetidora

Lo esencial de la práctica suma 138 minutos en cinco partes. Hay además dos secciones **optativas**, al final de las partes 1 y 2, que agregan 37. Lo demás de la clase se hace entero sin ellas. Podés cortar al terminar cualquiera. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3, antes de volver a los números chicos.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de correr algo**, escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Completa:** Linux, Mac o Windows, con Python 3.9.2 o posterior. En la parte 3 se instala una biblioteca.
- **Con Python y sin instalar nada:** hacés igual las partes 1, 2 y 4. En la 3 leés el programa y usás las salidas guardadas del final.
- **Sin Python:** escribís las mismas predicciones y las comparás con las salidas guardadas. Al lado de cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción.

El barco, la base y la repetidora son inventados, y los tres están adentro de tus programas: no se toca ninguna radio ni la red de nadie. **Diffie-Hellman con números chicos es solo una demostración**: no lo uses para proteger nada.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el [README del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/09-secreto-a-la-vista).

## 1. Hacer la cuenta a mano (25 min)

Con lápiz y papel; una calculadora común sirve. Usá p = 37 y g = 2.

1. La base guarda 7 y el barco guarda 10. Calculá qué manda cada uno.
2. Calculá el secreto dos veces: como la base y como el barco. Para una potencia grande, multiplicá de a poco y tomá el resto en cada paso. Por ejemplo, 25² = 625, y 625 mod 37 = 33.
3. ¿Dan lo mismo? Si no, buscá en qué paso se separan antes de seguir.
4. Ahora **sos quien escucha**. En otro intercambio, también con p = 37 y g = 2, la base mandó 31 y el barco mandó 23. Hacé una lista con los restos de 2¹, 2², 2³… hasta encontrar un número guardado, y con él calculá el secreto.
5. ¿Cuántos valores probaste? ¿Cuántos habrías tenido que probar en el peor caso?

**Para retomar:** guardá los dos secretos y la lista.

### Optativa: leer sobre Diffie-Hellman (15 min)

**Esta parte es optativa.** Si la salteás, no comparás la explicación de la clase con otra. La primera y la tercera lectura ya cubren lo que hace falta: pasá a la parte 2.

En [Intercambio de claves de Diffie-Hellman](https://es.wikipedia.org/wiki/Diffie-Hellman), de Wikipedia, leé «Versión básica» y «Ataques». Las fórmulas de «Descripción detallada» son la misma cuenta de la primera lectura: podés saltear la demostración. Contestá:

1. ¿Qué números viajan a la vista y cuáles no se mandan nunca?
2. ¿Qué tendría que averiguar alguien que solo escucha para calcular el secreto?
3. ¿Qué puede hacer quien se mete en el medio, y qué le falta al intercambio para impedirlo?
4. La página en español dice que p tiene que tener «200 o más dígitos». La página en inglés pide al menos 600, o 2048 bits, que es más o menos lo mismo. Otra página, [Discrete logarithm records](https://en.wikipedia.org/wiki/Discrete_logarithm_records), en inglés, cuenta en «Integers modulo p» que en diciembre de 2019 se resolvió un caso con un primo de 240 dígitos. ¿Cuál de los dos tamaños no usarías, y con qué dato lo justificás? Las páginas pueden cambiar: si alguna ya dice otra cosa, contestá con los tamaños de esta consigna, que son los del 23 de diciembre de 2026.

**Para retomar:** guardá tus cuatro respuestas.

## 2. Conseguir el laboratorio (8 min)

**Conseguí el laboratorio.** La **terminal** es el programa donde se escriben comandos: se llama Terminal en Linux y en Mac, y PowerShell en Windows. Escribí un comando, apretá Enter y esperá a que termine. Con `git`:

```sh
git clone --depth 1 https://github.com/pathsto/ciberseguridad
cd ciberseguridad/tramos/criptografia/labs/09-secreto-a-la-vista
```

`git clone` descarga el repositorio y `cd` entra en una carpeta. Sin `git`, descargá el [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), descomprimilo y entrá con `cd` en esa misma carpeta del laboratorio.

En la práctica, `python3` es el programa que corre Python. En Windows, escribí `py` en su lugar.

**Para retomar:** anotá la ruta de esa carpeta.

### Optativa: que pruebe la computadora (22 min)

**Esta parte es optativa.** Si la salteás, no medís cuánto tarda tu máquina en probar todos los valores. En la parte 1 ya los probaste a mano, y la primera lectura dice qué demuestra esa prueba y qué no: pasá a la parte 3.

1. **Comprobá tu cuenta.** Después de `python3` van el archivo y cuatro números: p, g, el que guarda la base y el que guarda el barco.

   ```sh
   python3 numeros.py 37 2 7 10
   ```

   Repetilo con los dos números de tu intercambio escuchado: el que encontraste y el que falta. ¿Cómo conseguís el que falta? Está en tu lista, si la seguís un poco más.
2. Abrí `numeros.py` con un editor de texto. `pow(g, numero, p)` eleva g a ese número y toma el resto al dividir por p. `sys.argv` es la lista de lo que escribiste después de `python3`, e `import` carga un módulo, que es código ya escrito que tu programa puede usar.
3. **La predicción.** `adivinar.py` arma un intercambio al azar y hace lo mismo que vos con la lista. Mirá la función `buscar`: ¿qué datos recibe? ¿Está ahí alguno de los números guardados? Antes de correr, escribí cuántos valores habrá que probar, como mucho, si p tiene 4, 6 y 8 cifras.

   ```sh
   python3 adivinar.py 4
   python3 adivinar.py 6
   python3 adivinar.py 8
   ```

   Corré el último tres veces. ¿Por qué cambia tanto el intento en el que aparece?
4. Dividí intentos por segundos en la corrida de 8 cifras: es tu velocidad. Con ella, ¿cuánto llevaría recorrer todos los valores si p tuviera 30 cifras? Un 1 seguido de 30 ceros es buena aproximación.
5. Alguien lee tu cuenta y dice: «Listo, usamos 30 cifras». ¿Qué le contestás?

Sin Python: **salidas A**.

**Para retomar:** guardá tus predicciones, tu velocidad y la cuenta de 30 cifras.

## 3. Un secreto con ML-KEM-768 (40 min)

**La instalación (15 min).** Si a los 15 minutos no anda, seguí con las **salidas B** y anotalo: el resto de la clase no necesita la biblioteca.

1. Creá un **entorno virtual**: una carpeta con su propio Python, donde se instalan bibliotecas sin tocar el resto del sistema. Una **biblioteca** es código que escribieron otras personas y que tu programa puede usar.

   ```sh
   python3 -m venv .venv
   ```

   `-m venv` usa el módulo que crea entornos y `.venv` es el nombre de la carpeta. En Windows es `py -m venv .venv`.
2. Instalá la biblioteca adentro:

   ```sh
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   ```

   | Parte | Qué hace |
   | --- | --- |
   | `.venv/bin/python` | Usa el Python del entorno, no el del sistema |
   | `-m pip install` | `pip` descarga e instala bibliotecas |
   | `--only-binary=:all:` | Acepta solo instaladores ya armados. Si no hay uno para tu equipo, falla enseguida en lugar de intentar compilar |
   | `"cryptography>=48.0.1"` | Esa versión o una posterior. Las comillas evitan que la terminal interprete el `>` |

   En Windows, en esta parte, escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`.

**El intercambio (25 min).**

1. Abrí `encapsular.py`. Esto es lo que quizás no viste antes:

   | En el programa | Qué hace |
   | --- | --- |
   | `from … import …` | Trae una parte de una biblioteca |
   | `secreto.hex()` | Escribe los bytes con dos signos cada uno, para poder compararlos a simple vista |
   | `bytearray(encapsulado)` | Hace una copia de los bytes que se puede modificar |
   | `copia[lugar] ^= 1` | Cambia un bit del byte que está en ese lugar |
   | `try:` y `except ValueError:` | Intenta lo primero; si aparece ese error, corre lo segundo en lugar de cortarse |
   | `nonce = os.urandom(12)` | Elige 12 bytes al azar. El cifrado autenticado pide un valor distinto para cada mensaje con la misma clave; puede ir a la vista |

   Buscá qué hace la base, qué hace el barco y qué recibe `alterar`. ¿Quién crea el secreto? ¿Cuántas claves públicas hay?
2. Corré el intercambio sin tocar nada:

   ```sh
   .venv/bin/python encapsular.py
   ```

   Correlo otra vez. ¿Qué cambia y qué queda igual?
3. **La predicción.** Ahora alguien cambia un byte del encapsulado. Escribí si esperás un error, qué secreto va a tener cada parte y qué va a pasar con el primer mensaje.

   ```sh
   .venv/bin/python encapsular.py 0
   .venv/bin/python encapsular.py 1087
   ```

   ¿Cambió el secreto del barco, el de la base o los dos? Fijate en qué paso obtiene cada uno el suyo.
4. Predecí y corré `.venv/bin/python encapsular.py cortado`. ¿Por qué acá sí hay un error?
5. Un programa llama a `decapsulate`, no recibe ningún error y anota «secreto acordado». ¿Qué tendría que hacer antes de anotarlo?

Sin instalar: **salidas B**.

**Para retomar:** guardá las tres salidas y tus respuestas. Este es el mejor punto para cortar la clase en dos.

## 4. La repetidora en el medio (40 min)

Volvés a los números chicos, porque así se ve la cuenta de cada parte. Esta parte no necesita la biblioteca.

1. Hacé una copia para trabajar:

   ```sh
   mkdir trabajo
   cp camino.py trabajo/
   ```

   `mkdir` crea una carpeta y `cp` copia un archivo. Abrí `trabajo/camino.py` con un editor de texto. Vas a tocar solo las tres funciones marcadas. Lo que está adentro de una función empieza con cuatro espacios.
2. **`acordar`.** Reemplazá `return None` por la cuenta que hiciste a mano: el secreto, a partir del número propio y de la clave que llegó. `P` es el primo. En Python, `pow(a, b, P)` eleva a a la potencia b y toma el resto al dividir por P. Predecí qué dirán las tres preguntas del segundo bloque y corré:

   ```sh
   python3 trabajo/camino.py
   ```

3. **`camino`.** Hoy entrega la clave tal como salió. Cambiala para que, en los dos sentidos, llegue la clave pública de la repetidora, la que corresponde a `NUMERO_REPETIDORA`. Antes de correr, predecí las mismas tres respuestas. Después explicá con quién acordó cada parte y si alguna podría notarlo mirando su propio secreto.
4. **`misma_clave`.** Mirá el último bloque. Las huellas se ven distintas y el programa contesta `True`. ¿Por qué? Reemplazá ese `return True` por una comparación: `dictada` es la huella que se escuchó por teléfono y `recibida`, la clave pública que llegó. La función `huella` ya está escrita.
5. **Probalo en los dos casos.** Con la sustitución puesta, ¿qué contesta? Volvé a poner `return clave` en `camino`, predecí y corré otra vez. Una comprobación que siempre dice lo mismo no comprueba nada. Al final dejá puesta la sustitución.
6. Anotá qué esperás del verificador y correlo:

   ```sh
   python3 comprobar.py
   ```

   Prueba tus tres funciones con otros números. Si dice «REVISAR», muestra qué prueba no pasó.
7. Supongamos que la huella no se dicta por teléfono sino por la misma radio. ¿Qué haría la repetidora y qué contestaría `misma_clave`?
8. En `encapsular.py` hay una sola clave pública. Si agregaras huellas, ¿quién compara la de quién, y qué queda sin saber la base?

Sin Python: **salidas C**. Escribí en papel las tres líneas y contestá todo igual.

**Para retomar:** guardá tu copia, la salida con y sin sustitución y tus respuestas.

**Para terminar con la computadora:** borrá la carpeta `.venv` desde el administrador de archivos. En Linux y en Mac puede estar oculta, porque su nombre empieza con un punto.

## 5. La granja de ostras (25 min)

Las tres vías hacen esta parte igual, en papel. Caso ficticio.

Una granja de ostras puso boyas que miden la temperatura del agua. Al encenderse, cada boya pide la clave pública de la central, de ML-KEM-768, encapsula un secreto y manda las mediciones con cifrado autenticado. La señal pasa por una antena que administra otra empresa. Los datos son del caso, escritos para la clase; no son salidas de un programa.

| | Qué se miró | Qué se encontró |
| --- | --- | --- |
| A | Cómo llega la clave a la boya 6 | Por la antena, sin firma ni certificado. La boya usa la primera que le llega |
| B | La huella de la clave que usó la boya 6 y la de la clave de la central. Amparo miró las dos pantallas, el mismo día y sin que ninguna clave hubiera cambiado | En la boya empieza con `7c1e 90ab` y termina con `42d5 f003`. En la central empieza con `7c1e 90ab` y termina con `42d5 f0e3` |
| C | El registro de la boya 6 | Mandó 40 mediciones. Ninguna dio error |
| D | El registro de la central | Recibió 40 mediciones de la boya 6. Las 40 abrieron. Amparo comparó 4 con la memoria de la boya: coinciden la hora y la temperatura, con dos decimales |
| E | La planilla de instalación | «Boya 6: huella verificada, coincide el comienzo» |

Este es el informe de la instalación:

1. «La boya 6 encapsuló para la clave de la central: la huella está verificada.»
2. «Las 40 mediciones abrieron en la central, así que nadie las leyó en el camino.»
3. «Quien se metió en el medio fue la empresa que administra la antena.»
4. «Con ML-KEM-1024, que es más grande, esto no habría pasado.»
5. «Si la boya hubiera exigido la huella completa de la central, cargada antes de salir al agua, no habría usado esta clave.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- qué harías con las 40 mediciones que ya se mandaron;
- los dos cambios que harías primero y, para cada uno, una prueba que hoy falle y después pase;
- qué seguiría sin saber la central aunque la boya compruebe bien la huella.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en macOS 26.4, con Python 3.12.16 y cryptography 51.0.1. `adivinar.py` y `encapsular.py` eligen números al azar: si los corrés, los valores y los tiempos son otros, y lo que hay que comparar es igual.

**Salidas A.** `numeros.py 37 2 7 10`:

```text
A la vista de todos:
  p = 37, g = 2
  la base manda  17
  el barco manda 25
Cada parte, con su número guardado:
  la base calcula  28
  el barco calcula 28
```

`adivinar.py` con 4, 6 y 8:

```text
A la vista: p = 9011, g = 2, la base manda 757, el barco manda 6141
Valores por probar, como mucho: 9010
El número de la base apareció en el intento 548, en 0.0000 segundos
Secreto que calcula quien miraba: 1205
Secreto que calcula el barco:     1205

A la vista: p = 700067, g = 2, la base manda 251479, el barco manda 445024
Valores por probar, como mucho: 700066
El número de la base apareció en el intento 119837, en 0.0033 segundos
Secreto que calcula quien miraba: 526202
Secreto que calcula el barco:     526202

A la vista: p = 70000037, g = 2, la base manda 20693540, el barco manda 65716266
Valores por probar, como mucho: 70000036
El número de la base apareció en el intento 26482805, en 0.7384 segundos
Secreto que calcula quien miraba: 46373124
Secreto que calcula el barco:     46373124
```

Las otras dos corridas de 8 cifras dieron el intento 28865644, en 0.8054 segundos, y el 63376933, en 1.7901 segundos.

**Salidas B.** `encapsular.py`, sin tocar nada:

```text
La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
Secreto del barco:   3f5a6470041660da558f9f458a28a678d8a2775f5398c3cb8ba5c65d20161f1b
Secreto de la base:  3f5a6470041660da558f9f458a28a678d8a2775f5398c3cb8ba5c65d20161f1b
¿Son iguales?        True
La base abre el primer mensaje: dos ballenas al norte
```

Con `0` y con `1087`:

```text
La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
En el camino lo alteran. Llegan 1088 bytes
Secreto del barco:   ba8c87fe10f4db011c6c9dc2d8e03971f5535118b502b6c8e8f30ecfa23fba7f
Secreto de la base:  3bd4e99d0cfd3de538221ff51391d6066d96f31d5fbe46f46f056612e31e5733
¿Son iguales?        False
La base no puede abrir el primer mensaje: InvalidTag

La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
En el camino lo alteran. Llegan 1088 bytes
Secreto del barco:   7feadf6b718168df070828201522edacc912220964e72a8b6651e5e93695a1cf
Secreto de la base:  ab2a9f95de6d0bdb6753ab177070f9e0a53025c3f01ba87950dbcd7d4bd66fee
¿Son iguales?        False
La base no puede abrir el primer mensaje: InvalidTag
```

Con `cortado`:

```text
La base publica su clave:    1184 bytes a la vista
El barco manda encapsulado:  1088 bytes a la vista
En el camino lo alteran. Llegan 1087 bytes
ERROR: el encapsulado no mide lo que tiene que medir. No hay secreto.
```

**Salidas C.** `camino.py` con `acordar` completo y sin sustitución:

```text
La base manda  368612  y al barco le llega  368612
El barco manda 101834  y a la base le llega 101834

Secreto de la base:  445067
Secreto del barco:   445067
¿La base y el barco tienen el mismo secreto? True
¿La repetidora puede calcular el de la base?  False
¿La repetidora puede calcular el del barco?   False

Por teléfono, la base dicta la huella de su clave:  b6a0 cb4f 76c7 5fea
  huella de la clave que le llegó al barco:         b6a0 cb4f 76c7 5fea
  ¿misma clave? True
Por teléfono, el barco dicta la huella de su clave: 3d45 8bec e7f7 e861
  huella de la clave que le llegó a la base:        3d45 8bec e7f7 e861
  ¿misma clave? True
```

Con la sustitución y `misma_clave` sin completar:

```text
La base manda  368612  y al barco le llega  289190
El barco manda 101834  y a la base le llega 289190

Secreto de la base:  86537
Secreto del barco:   421462
¿La base y el barco tienen el mismo secreto? False
¿La repetidora puede calcular el de la base?  True
¿La repetidora puede calcular el del barco?   True

Por teléfono, la base dicta la huella de su clave:  b6a0 cb4f 76c7 5fea
  huella de la clave que le llegó al barco:         93e4 98b9 1aae 6193
  ¿misma clave? True
Por teléfono, el barco dicta la huella de su clave: 3d45 8bec e7f7 e861
  huella de la clave que le llegó a la base:        93e4 98b9 1aae 6193
  ¿misma clave? True
```

Con las tres funciones completas:

```text
La base manda  368612  y al barco le llega  289190
El barco manda 101834  y a la base le llega 289190

Secreto de la base:  86537
Secreto del barco:   421462
¿La base y el barco tienen el mismo secreto? False
¿La repetidora puede calcular el de la base?  True
¿La repetidora puede calcular el del barco?   True

Por teléfono, la base dicta la huella de su clave:  b6a0 cb4f 76c7 5fea
  huella de la clave que le llegó al barco:         93e4 98b9 1aae 6193
  ¿misma clave? False
Por teléfono, el barco dicta la huella de su clave: 3d45 8bec e7f7 e861
  huella de la clave que le llegó a la base:        93e4 98b9 1aae 6193
  ¿misma clave? False
```

> **Fuente:** las preguntas de la lectura optativa de la parte 1 se contestan con [Intercambio de claves de Diffie-Hellman](https://es.wikipedia.org/wiki/Diffie-Hellman), [Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) y [Discrete logarithm records](https://en.wikipedia.org/wiki/Discrete_logarithm_records), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El uso de ML-KEM en Python, de [ML-KEM key encapsulation](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/), de la biblioteca cryptography, que solo se enlaza. El laboratorio y los casos son propios.
