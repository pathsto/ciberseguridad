# Leer un aviso sin la clave, y revisar cómo se eligen los nonces

Lo esencial de la práctica son las partes 1, 2, 4 y 5, y suma 117 minutos. La parte 3 y dos secciones, al final de las partes 1 y 2, son **optativas** y agregan 58. Lo demás de la clase se hace entero sin ellas. Podés cortar al terminar cualquiera. Si la hacés en dos sesiones, el mejor corte es al final de la parte 2.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de correr algo**, escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con la biblioteca instalada:** Linux, Mac o Windows, con Python 3.9.2 o posterior. Hacés todo.
- **Solo con Python:** no instalás nada más. Usás las capturas que ya vienen en el laboratorio y salteás los pasos marcados «con la biblioteca».

Los avisos son inventados. **Los dos experimentos son demostraciones inseguras**: AES-CTR solo, un nonce repetido y un nonce de 16 bits al azar no sirven para proteger nada.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el [README del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/06-nonces).

## 1. Preparar el laboratorio (25 min)

La **terminal** es el programa donde se escriben comandos: se llama Terminal en Linux y en Mac, y PowerShell en Windows. Escribí un comando, apretá Enter y esperá a que termine.

1. Conseguí el laboratorio. Con `git`:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/06-nonces
   ```

   `git clone` descarga el repositorio y `cd` entra en una carpeta. Sin `git`, descargá el [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), descomprimilo y entrá con `cd` en esa misma carpeta del laboratorio.
2. Creá un **entorno virtual**: una carpeta con su propio Python, donde se instalan bibliotecas sin tocar el resto del sistema. Una **biblioteca** es código que escribieron otros y que tu programa puede usar.

   ```sh
   python3 -m venv .venv
   ```

   `python3` es el programa que corre Python, `-m venv` usa su módulo para crear entornos y `.venv` es el nombre de la carpeta. En Windows es `py -m venv .venv`.

   En Windows, desde acá y en toda la práctica, escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`.
3. **Con la biblioteca.** Instalala adentro de ese entorno:

   ```sh
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   `pip install` descarga e instala. `--only-binary=:all:` acepta solo instaladores ya armados: si no hay uno para tu equipo, falla enseguida. Las comillas evitan que la terminal interprete el `>`. El segundo comando muestra la versión: anotala. `-c` corre el programa que está entre comillas, e `import` carga una biblioteca para poder usarla.

**Para retomar:** guardá la versión. La carpeta `.venv` queda ahí; no hay que instalar de nuevo.

### Optativa: leer las normas (25 min)

**Esta parte es optativa.** Si la salteás, no leés de dónde salen las reglas sobre los nonces. Las tres lecturas ya las dan: pasá a la parte 2.

Son tres secciones cortas, en inglés:

- [RFC 5116, §3.1](https://www.rfc-editor.org/rfc/rfc5116.html#section-3.1), y su [§5.1.1](https://www.rfc-editor.org/rfc/rfc5116.html#section-5.1.1);
- [SP 800-38D del NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), §8.3, en la página 21 del documento.

| En las normas | Quiere decir |
| --- | --- |
| *IV* | El nonce |
| *invocation* | Cada vez que se cifra |
| *RBG-based construction* | Nonces elegidos al azar |
| *deterministic construction* | Nonces con un contador |
| *non-volatile memory* | Lo que no se borra al apagar |
| *inadvertent reuse* | Repetir sin querer |

Contestá con la frase que lo sostiene:

1. RFC, §3.1: ¿los nonces tienen que ser distintos siempre, o en qué caso?
2. RFC, §3.1: si varios equipos cifran con una sola clave, ¿qué manera simple da de no repetir?
3. RFC, §3.1: para que un reinicio no repita, ¿qué se guarda y qué se espera antes de cifrar?
4. RFC, §5.1.1: ¿qué dos protecciones se dañan al repetir, y a qué mensajes alcanza cada daño?
5. RFC, §5.1.1: ¿es un problema descifrar varias veces con el mismo nonce?
6. NIST, §8.3: ¿cuál es el límite con nonces al azar? ¿Se cuenta por equipo o entre todos?

**Para retomar:** guardá tus seis respuestas.

## 2. Leer un aviso sin la clave (37 min)

`capturas/repetido.txt` es lo que grabó alguien que escuchaba la radio: dos avisos cifrados, sus nonces y el texto del primero, que se publicó. El segundo es secreto. La clave no está en ningún archivo.

1. Prepará una copia para trabajar:

   ```sh
   mkdir trabajo
   cp recuperar.py trabajo/
   ```

   `mkdir` crea una carpeta y `cp` copia un archivo.
2. Abrí `trabajo/recuperar.py` con un editor de texto. No hace falta entender cada línea. Esto es lo que quizás no viste antes:

   | En el programa | Qué hace |
   | --- | --- |
   | `import os` | Carga una biblioteca que ya viene con Python |
   | `bytes` y `bytearray` | Una lista de números de 0 a 255. A la segunda se le pueden agregar |
   | `^` | La operación XOR, entre dos números |
   | `bytes.fromhex("1e1b")` | Pasa a bytes un texto en **hexadecimal**, que escribe cada byte con dos caracteres |
   | `.encode()` y `.decode()` | Convierten un texto en bytes, y bytes en un texto |
   | `with open(ruta) as archivo:` | Abre un archivo, y lo cierra al terminar |
   | `sys.argv` | La lista de lo que escribiste después de `python` |
   | `if __name__ == "__main__":` | Lo que sigue se corre solo si ejecutás este archivo |

3. Corré la copia sin completarla:

   ```sh
   .venv/bin/python trabajo/recuperar.py capturas/repetido.txt
   ```

   Mirá el renglón «cifrados combinados». ¿Qué quieren decir los `00` del principio? ¿Qué sabés del aviso secreto antes de recuperarlo?
4. **Una letra a mano.** El primer byte distinto de cero es `1e`, que en bits es `0001 1110`. En ese lugar, el aviso conocido tiene una `p`, `0111 0000`. Hacé la cuenta y buscá la letra:

   | Letra | Bits | Letra | Bits |
   | --- | --- | --- | --- |
   | d | `0110 0100` | n | `0110 1110` |
   | i | `0110 1001` | o | `0110 1111` |
   | l | `0110 1100` | p | `0111 0000` |

5. Completá la función `recuperar`: reemplazá `return None`. Tenés `combinar`, que hace esa cuenta con todos los bytes. Alcanza con una línea. Volvé a correr el programa. ¿Qué dice el aviso?
6. Anotá qué esperás del verificador y correlo:

   ```sh
   .venv/bin/python comprobar.py
   ```

   Prueba tu función con otros avisos. Si dice «REVISAR», muestra qué prueba no pasó.
7. **La predicción.** En cada captura cambia algo. Escribí qué vas a poder leer y recién después correla:

   | Captura | Qué tiene | Predicción | Salió |
   | --- | --- | --- | --- |
   | `capturas/corto.txt` | El aviso conocido es más corto que el secreto | | |
   | `capturas/nuevo.txt` | Cada aviso tiene su nonce | | |
   | `capturas/gcm.txt` | AES-GCM, con el nonce repetido | | |

8. **Con la biblioteca.** Corré `.venv/bin/python avisos.py gcm`. El programa también abre los dos avisos, como haría la oficina. ¿Qué mensaje muestra? ¿Podría la oficina enterarse de que se repitió el nonce? ¿Mirando qué?

   Solo con Python: la respuesta del programa es «Quien tiene la clave abrió los dos avisos sin ningún error».

**Para retomar:** guardá tu copia, la tabla y tus respuestas.

### Optativa: repetirlo con avisos tuyos (8 min)

**Esta parte es optativa.** Si la salteás, no probás la función con textos que elegiste vos. El verificador ya la probó con otros avisos: pasá a la parte 4, o a la 3 si querés hacerla.

**Con la biblioteca.** Hacelo con dos avisos tuyos. Cambiá los textos y usá datos inventados:

```sh
.venv/bin/python avisos.py repetido "hoy sin novedad" "la escalera quedo en el galpon"
.venv/bin/python trabajo/recuperar.py
```

`avisos.py` cifra los dos y deja la captura en `trabajo/captura.txt`. Elegí un aviso conocido que te deje leer el secreto entero, y otro que no.

## 3. Optativa: contar hasta la primera repetición (25 min)

**Esta parte es optativa.** Si la salteás, no ves con tus propios números que un nonce al azar se repite antes de lo que parece. La cuenta está en la segunda lectura, y con eso alcanza para la parte 4.

`contar.py` elige nonces al azar hasta que sale uno repetido. No cifra nada.

1. **La predicción.** Con 16 bits hay 65.536 nonces. Sin volver a la lectura, escribí en qué mensaje esperás la primera repetición. Después hacé la cuenta y anotá las dos.
2. Corré diez veces el experimento:

   ```sh
   .venv/bin/python contar.py
   ```

   ¿Cuál fue la corrida más corta y cuál la más larga? Si hubieras corrido una sola, ¿qué habrías concluido?
3. Corré `.venv/bin/python contar.py 16 1000`, que hace mil corridas y muestra las diez primeras. Compará el promedio con tu cuenta.
4. Predecí el promedio con 24 bits y corré `.venv/bin/python contar.py 24`. ¿Por cuánto se multiplicó? ¿Por qué no por 256, si hay 256 veces más nonces?
5. Ahora sin programa, porque nadie podría esperar el resultado. Tres puestos comparten una clave, usan nonces de 12 bytes al azar y mandan entre todos 500 avisos por día. ¿Cuántos años tardan en llegar al límite del NIST? ¿Ese límite es el momento en que se espera una repetición?

**Para retomar:** guardá tus dos predicciones, las salidas y la cuenta.

## 4. Tres diseños en papel (30 min)

El grupo tiene tres propuestas para los puestos. Todas usan AES-GCM con nonces de 12 bytes, que viajan a la vista.

- **Diseño A. Al azar.** Tres puestos comparten una clave. Para cada aviso, el puesto pide 12 bytes al azar al sistema. Entre los tres mandan 500 avisos por día.
- **Diseño B. Contador en un archivo.** Un solo puesto, con su clave. Para cada aviso: lee el número del archivo, cifra y manda con ese número, y guarda el siguiente.
- **Diseño C. Contador en dos equipos.** Dos puestos con la misma clave. Cada uno tiene su archivo, que empieza en 1. Para cada aviso: lee el número, guarda el siguiente, espera la confirmación, cifra y manda. El nonce es ese número y nada más.

Un **reinicio** es un corte de batería en cualquier momento. Una **copia restaurada** son los archivos de la tarjeta tal como estaban hace una semana, incluida la clave. No es una copia de la memoria de la máquina en marcha.

1. Completá la tabla con «repite» o «no repite», y la razón:

   | Diseño | Funcionando normal | Después de un reinicio | Después de restaurar la copia |
   | --- | --- | --- | --- |
   | A | | | |
   | B | | | |
   | C | | | |

2. En cada «repite», escribí un ejemplo con números: qué avisos salen con cuál. Para B y C podés inventar un contador que vaya por 41 y una copia que diga 30.
3. En B, cambiá solo el orden de los pasos para que guarde antes. ¿Qué casillas cambian y cuáles no?
4. En C, agregá el número de puesto en los primeros 4 bytes. ¿Qué casillas cambian y cuáles no?
5. Escribí qué tiene que hacer una persona después de restaurar una tarjeta y antes de que el puesto mande su primer aviso, en cada diseño.

**Para retomar:** guardá la tabla y los arreglos.

## 5. El teleférico (25 min)

Las dos vías hacen esta parte igual, en papel. Caso ficticio.

Un teleférico tiene cuatro estaciones. Cada una manda por radio a la sala de control cuántas personas suben y el estado del motor. Los datos son del caso, escritos para la clase; no son salidas de un programa.

| | Qué se miró | Qué se encontró |
| --- | --- | --- |
| A | Cómo se cifra | AES-GCM, con un nonce de 12 bytes: 4 con el número de estación y 8 con la fecha y la hora en segundos, según el reloj de la estación |
| B | Cuándo se manda | Un mensaje cada diez segundos. Si se aprieta el botón de alarma, sale otro en ese instante, sin esperar |
| C | El reloj | Al encender la estación empieza en el 1 de enero de 2000, a las 00:00:00. A los pocos minutos recibe la hora correcta por radio |
| D | La clave | Una sola para las cuatro estaciones, desde hace dos años. Cada estación tiene su número |
| E | El registro de la sala | Dos mensajes de la estación 3, del 4 de marzo y del 9 de junio, con el mismo nonce: estación 3, 2000-01-01 00:00:20. Los textos cifrados son distintos. Los dos abrieron |

Este es el informe de Nora, que mantiene el sistema:

1. «Las estaciones 2 y 3 pueden mandar en el mismo segundo sin repetir el nonce.»
2. «La hora siempre avanza, así que una estación no puede repetir el suyo.»
3. «Las dos filas del registro no son un problema: si lo fueran, AES-GCM las habría rechazado.»
4. «El nonce va a la vista, y verlo no le permite a nadie leer un mensaje.»
5. «Corregimos la forma de armar el nonce, seguimos con la misma clave y queda resuelto.»

Entregá:

- un dictamen de cada punto: qué prueba lo sostiene o lo contradice;
- los dos cambios que harías primero y por qué esos;
- para cada cambio, una prueba que hoy falle y después pase;
- qué se puede afirmar de los dos mensajes de la fila E, y qué no.

**Para terminar:** guardá tu dictamen antes de abrir la solución. Después podés borrar la carpeta `.venv` desde el administrador de archivos. En Linux y en Mac puede estar oculta, porque su nombre empieza con un punto.

> **Fuente:** las lecturas optativas de la parte 1 son los §§3.1 y 5.1.1 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html) y el §8.3 de la [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf). Los modos y `AESGCM` se usan como en la documentación de [cryptography](https://cryptography.io/en/stable/hazmat/primitives/aead/). Todo se enlaza, sin copiarlo. Los casos, los diseños y los programas son propios.
