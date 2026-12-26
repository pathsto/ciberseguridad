# Diez pedidos y tres comprobaciones

Lo esencial de la práctica son las partes 2, 3 y 4, y suma 120 minutos. Las partes 1 y 5 son **optativas** y agregan 55. Lo demás de la clase se hace entero sin ellas. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es después de la parte 2.

**Ayuda permitida: documentación** en las partes 1 y 3: los textos de la clase, un diccionario de inglés, las páginas enlazadas y la ayuda de tu sistema. En las partes 2, 4 y 5, **sin ayuda**: solo con tus notas, las lecturas y lo que la consigna muestra. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Todos los casos son ficticios, y los datos que vas a proteger también: no uses documentos, cuentas ni contraseñas de verdad.

## 1. Optativa: leer al NIST (35 min)

**Esta parte es optativa.** Si la salteás, no leés en la norma lo que promete cada herramienta. Lo que hace falta para seguir ya está en las tres lecturas: pasá a la parte 2.

El NIST es el instituto de estándares de Estados Unidos. Su guía [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf) (PDF, en inglés) explica para qué sirve cada herramienta. Es de 2020: usala para las propiedades, no para elegir un algoritmo concreto.

Leé el **§4.1** y el **§4.2**, en las páginas 32 a 37 según el número impreso al pie (40 a 45 del archivo). Podés saltear:

- en el §4.1, las listas de algoritmos y modos (AES, TDEA, ECB, CBC y las demás siglas);
- los §§4.2.2.1 y 4.2.2.2 completos;
- el §4.2.3 desde la figura 4.

Palabras que ayudan: *plaintext* es el dato sin cifrar; *ciphertext*, el dato cifrado; *assurance*, el respaldo para confiar en algo; *entity*, una persona, un programa o una organización; *adversary*, quien ataca.

Contestá con tus palabras y anotá de qué sección sale cada respuesta:

1. En el §4.1, ¿qué puede conocer alguien de afuera sin que por eso pueda descifrar? ¿Qué no puede tener?
2. El §4.2 distingue *data integrity*, *identity authentication* y *source authentication*. ¿Qué pregunta contesta cada una?
3. En el §4.2.1, ¿en qué situación acepta usar un hash solo? ¿Qué puede hacer un adversario en las demás?
4. En el §4.2.2, A, B y C tienen la misma clave. ¿Qué puede comprobar cada uno y qué no? En el segundo párrafo, que empieza «If entity A sends», hay una frase que, leída al pie de la letra, no cierra con el ejemplo. Encontrala y escribí qué tendría que decir.
5. En el §4.2.3, ¿quién puede firmar y quién puede comprobar?

**Si el PDF no abre**, contestá 1, 3 y 5 con las lecturas, y de la 2, *data integrity* y *source authentication*. Anotá que no las cotejaste. La 4, en su primera parte.

**Para retomar:** guardá las cinco respuestas.

## 2. Diez pedidos (50 min)

La cooperativa de algas te pasa estos pedidos. Cada uno trae lo que dijeron y lo que averiguaste. Delia administra la oficina y las computadoras de la cooperativa, y sabe guardar una clave.

1. **El parte de mareas.** «Tiene que viajar pegado en un mensaje que solo acepta texto, y es un archivo de imagen.» El parte es público. Si llega mal, lo piden de nuevo.
2. **La copia de la noche.** «Que nadie lea la copia.» Tiene los documentos y las cuentas de las socias. La guarda una empresa que alquila discos. La arma y la abre solamente Delia.
3. **La tabla que se descarga.** «Que se note si la tabla de mareas cambió.» Las socias la bajan con muy mala señal y a veces llega cortada. Nadie gana nada con cambiarla. En el pizarrón de la oficina, donde solo escribe Delia, entra un renglón de 64 letras y números.
4. **Los pesos.** «Que se note si un peso cambió.» La balanza guarda los pesos del día en una carpeta compartida, y a fin de mes Delia paga con eso. En esa carpeta puede escribir mucha gente. La balanza no puede guardar nada en otro lado, y Delia abre los archivos recién a fin de mes: no hay dónde dejar antes una referencia a salvo. Los pesos no son secretos: se leen en voz alta. La balanza y la computadora de Delia pueden tener la misma clave.
5. **El certificado del lote.** «Que cualquier comprador pueda comprobar que el certificado es nuestro.» Los compradores son decenas y no se conocen. Ninguno tiene que poder armar un certificado.
6. **Los documentos para la contadora.** «Ya van en Base64 y no se entiende nada. ¿Los dejamos así?» Son documentos de las socias, y al correo de la contadora entra más gente de su estudio. Ella y Delia pueden acordar una clave en persona.
7. **El método de la casa.** «El sobrino de Rufino inventó una forma de esconder las cuentas de las socias. No la conoce nadie, así que es segura.» Las cuentas están en una computadora que usan varias personas. Solo Delia tiene que poder leerlas.
8. **Los turnos.** «Cifren los turnos.» Los muestran dos pantallas en la puerta del galpón, a la vista de todos. Preocupa que alguien conectado al wifi mande turnos falsos a las pantallas. La oficina y las dos pantallas pueden tener la misma clave, y de esos tres equipos no se desconfía.
9. **Los pedidos de la planta.** «Que se sepa si un pedido lo escribió la planta o lo escribimos nosotros.» Las dos partes ya comparten una clave, y nadie de afuera pudo tocar nada. El mes pasado cada una dijo que un pedido lo había escrito la otra, y tuvo que decidir un mediador.
10. **El peso verdadero.** «Que el peso anotado sea el verdadero.» Sospechan que alguien apoya el pie en la balanza.

Armá una tabla con una fila por pedido y estas columnas: **qué tiene que pasar**, **contra quién**, **quién puede tener una clave**, **herramienta** y **qué queda sin cubrir**. En «herramienta» va una de estas seis: codificar, hash, MAC, cifrado autenticado, firma o **ninguna de las cinco**.

- Completá las tres primeras columnas de los diez **antes** de elegir ninguna herramienta.
- Si alcanzan dos, elegí la que necesita menos claves y, si empatan, la que no agrega algo que nadie pidió. Si preferís la otra, escribí qué agrega.
- Buscá dos pares de pedidos que se dicen casi igual y no llevan la misma herramienta. ¿Qué dato los separa?
- Para el pedido 7, escribí además **la respuesta que mandarías**, en cuatro o cinco renglones y sin ofender a nadie.

**Para retomar:** guardá la tabla y la respuesta. No abras la solución todavía.

## 3. Correr un programa tuyo (30 min)

Hasta ahora corriste Python en el navegador. Hoy lo vas a correr en tu computadora, desde la **terminal**: una ventana donde escribís una orden, apretás Enter y leés la respuesta.

1. **Abrila.** En Windows, buscá «PowerShell» en el menú Inicio. En macOS, buscá «Terminal». En Linux, «Terminal» o «Consola».
2. **Mirá si tenés Python.** En macOS y Linux:

   ```sh
   python3 --version
   ```

   En Windows:

   ```sh
   py --version
   ```

   Sirve la 3.8 o cualquiera posterior. **De acá en adelante, donde diga `python3`, en Windows escribí `py`.** Si dice que no encuentra la orden, instalalo desde [python.org/downloads](https://www.python.org/downloads/), cerrá la terminal y abrila de nuevo. Si no podés instalar nada, leé los programas igual, escribí tus predicciones y compará con las **salidas guardadas** del final. Anotá «leído», no «ejecutado».
3. **Hacé una carpeta y entrá.** Una orden por vez:

   ```sh
   mkdir cripto01
   cd cripto01
   pwd
   ```

   `mkdir` crea la carpeta, `cd` entra y `pwd` dice en qué carpeta estás. Anotá esa ruta: ahí van todos los archivos de hoy.
4. **Escribí tu primer archivo.** Con un editor de texto, creá `prueba.py` en esa carpeta. Sirve el Bloc de notas en Windows, TextEdit en macOS o el editor de texto que traiga tu Linux. Para ver la carpeta en una ventana, escribí en la terminal `explorer .` en Windows, `open .` en macOS o `xdg-open .` en Linux. El punto quiere decir «esta carpeta». Guardá ahí el archivo, con un solo renglón:

   ```python
   print("anda")
   ```

   En la terminal, `ls` muestra qué hay en la carpeta. Tiene que decir `prueba.py`, y no `prueba.py.txt` ni `prueba.rtf`.
5. **Predecí y corré:**

   ```sh
   python3 prueba.py
   ```

   Python lee el archivo de arriba hacia abajo, hace lo que dice y termina. Si cambiás el archivo, guardalo y volvé a correrlo.
6. **Usá `import`.** Python trae muchas funciones guardadas en **módulos**, que son archivos con código ya escrito. `import base64` pide uno. Después, `base64.b64encode(...)` usa la función `b64encode` de ese módulo: antes del punto va el módulo y después, la función. Creá `codificar.py` con este programa. No hace falta que lo escribas a mano: podés copiarlo.

   ```python
   import base64

   parte = "Bajamar 06:40. Sale la lancha 2."
   codificado = base64.b64encode(parte.encode())
   print("codificado:", codificado.decode())

   recuperado = base64.b64decode(codificado)
   print("recuperado:", recuperado.decode())
   ```

   Hay algo más que es nuevo. Estas funciones no trabajan con texto sino con **bytes**, los números con los que la computadora guarda el texto. `.encode()` pasa de texto a bytes, y `.decode()`, de bytes a texto.
7. Antes de correrlo, buscá en el programa alguna clave. Después corré `python3 codificar.py`.

**Si algo falla:**

- *No such file or directory* o *can't open file*: la terminal está en otra carpeta o el archivo tiene otro nombre. Mirá con `pwd` y `ls`.
- El archivo termina en `.txt` o en `.rtf`: guardalo de nuevo como texto sin formato y con el nombre completo entre comillas, `"prueba.py"`. En TextEdit, de macOS, primero elegí «Formato → Convertir en texto sin formato».
- *SyntaxError*: el mensaje dice el renglón. Suele faltar una comilla o un paréntesis, ahí o en el renglón anterior. Si nombra el carácter `“`, tu editor cambió las comillas: escribilas rectas, `"`.
- *TypeError* con *NoneType*, en `marca.py`: falta completar `marca`.
- *ModuleNotFoundError*: el nombre después de `import` está mal escrito.
- *AttributeError* en un programa que copiaste bien: fijate si llamaste `base64.py`, `hashlib.py` o `hmac.py` a un archivo tuyo. Python busca primero en la carpeta del programa y encuentra el tuyo en lugar del módulo. Cambiale el nombre.

**Para retomar:** guardá la carpeta `cripto01` y su ruta. Al abrir de nuevo la terminal, volvé con `cd` y esa ruta entre comillas.

## 4. Tres respuestas a prueba (40 min)

Vas a comprobar los pedidos 6, 4 y 8. Para cada uno, **predecí por escrito cada renglón** antes de correr.

**El pedido 6: Base64.** Este texto salió del correo de la contadora. Los datos son inventados:

```text
U29jaWEgMTQsIGRvY3VtZW50byAwMC4wMDAuMDE0
```

Sin mirar `codificar.py` más que para recordar los nombres, escribí `leer.py`, un programa de tres renglones que muestre qué dice. `b64decode` acepta también un texto entre comillas. ¿Qué necesitaste para leerlo? ¿Cambia tu respuesta al pedido 6?

**El pedido 4: un hash al lado.** Alguien propone guardar el hash de cada peso en la misma carpeta. Creá `huella.py`:

```python
import hashlib


def huella(texto):
    return hashlib.sha256(texto.encode()).hexdigest()


guardado = "Socia 14: 35 kg"
referencia = huella(guardado)
print("hash guardado:", referencia)

cambiado = "Socia 14: 85 kg"
print("con la referencia vieja:", huella(cambiado) == referencia)

# Quien cambió el peso también puede escribir en el archivo de la referencia.
referencia = None  # completá: el hash que pondría esa persona
print("con la referencia nueva:", huella(cambiado) == referencia)
```

`hexdigest()` da el resultado como texto, con cifras del 0 al 9 y letras de la `a` a la `f`. Reemplazá `None` por lo que pondría quien cambió el peso, predecí los dos últimos renglones y correlo. ¿En qué caso Delia paga de más sin enterarse?

**El pedido 8: un MAC.** Creá `marca.py`:

```python
import hashlib
import hmac
import secrets

clave = secrets.token_bytes(32)
otra_clave = secrets.token_bytes(32)


def marca(texto, con_clave):
    return None  # completá: el HMAC de texto, con SHA-256 y con_clave


def acepta(texto, marca_recibida):
    return hmac.compare_digest(marca(texto, clave), marca_recibida)


bueno = "Martes: sube Rufino"
falso = "Martes: sube Delia"

print("bueno, con su marca:", acepta(bueno, marca(bueno, clave)))
print("falso, con la marca del bueno:", acepta(falso, marca(bueno, clave)))
print("falso, con un hash:", acepta(falso, hashlib.sha256(falso.encode()).hexdigest()))
print("falso, con otra clave:", acepta(falso, marca(falso, otra_clave)))
# Agregá la quinta línea: el turno falso lo manda una pantalla, que tiene la clave.
```

- `secrets.token_bytes(32)` inventa una clave de 32 bytes al azar. Cambia cada vez que corrés el programa.
- **HMAC** es una forma conocida de hacer un MAC a partir de un hash. En Python se pide así: `hmac.new(clave, mensaje, hashlib.sha256).hexdigest()`. La clave y el mensaje van en bytes.
- `hmac.compare_digest(a, b)` compara y da `True` o `False`, como `==`. Se usa para no dar pistas con lo que tarda la comparación.

1. Completá `marca`. La clave ya está en bytes; el texto, no.
2. Agregá la quinta línea: el turno falso con una marca hecha por una pantalla, que tiene `clave`.
3. Predecí `True` o `False` para los cinco renglones y correlo.
4. ¿Qué renglón muestra lo que un MAC **no** resuelve? ¿Cuál de los diez pedidos falla justo por eso?

**Comprobá tus programas.** Abrí [`revisar.py`](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/01-elegir-por-lo-que-hay-que-proteger/revisar.py), bajalo con el botón «Download raw file» y guardalo en `cripto01`. Antes de correr un programa ajeno, miralo: este importa tus dos archivos, como vos importás `hashlib`, y los prueba con textos al azar. Anotá qué esperás que diga y corré:

```sh
python3 revisar.py
```

No mira tu tabla, tus predicciones ni la quinta línea de `marca.py`: eso lo comparás vos con la solución.

**Lo que no comprobaste.** La biblioteca estándar de Python no trae cifrado autenticado ni firmas, y no se escriben a mano. Tus respuestas a los pedidos 2, 5, 6, 7 y 9 quedan justificadas, pero sin probar. Anotalo así.

Cerrá con dos frases: algo que tus salidas demuestran y algo que no. Por ejemplo, ¿que una clave equivocada no haya servido prueba que ninguna otra sirve?

**Para retomar:** guardá los programas, tus predicciones y las salidas.

## 5. Optativa: el aviso de cobro (20 min)

**Esta parte es optativa.** Si la salteás, te perdés un caso más para practicar, y ninguna otra parte lo usa: pasá a la guía para la cooperativa.

Sin ayuda: solo con tu tabla. Caso ficticio.

Una feria itinerante de libros le manda avisos a sus 60 libreros con un programa que instala cada uno. Todos los avisos van con cifrado autenticado. Las 60 copias del programa llevan adentro la misma clave. El lunes apareció en todas un aviso que decía «Cambió la cuenta para pagar el puesto». La oficina no lo mandó. El programa lo mostró como auténtico, sin ningún error.

Quien mantiene el programa propone: «Nos rompieron el cifrado. Hay que pasar a uno más fuerte y que nadie sepa cuál usamos».

Escribí un dictamen de no más de quince renglones:

- qué dice la evidencia sobre el cifrado y qué no dice;
- qué pudo pasar;
- qué arregla y qué no arregla cada mitad de la propuesta;
- qué herramienta pondrías, quién tendría cada clave y qué se hace con la que ya está repartida;
- qué queda sin cubrir y qué no podés saber.

**Para retomar:** guardá el dictamen antes de abrir la solución.

## Salidas guardadas

Para quien no pueda correr Python. Son salidas reales de los programas ya completos, con Python 3.14.3 en macOS. Miralas después de escribir tus predicciones.

`codificar.py`:

```text
codificado: QmFqYW1hciAwNjo0MC4gU2FsZSBsYSBsYW5jaGEgMi4=
recuperado: Bajamar 06:40. Sale la lancha 2.
```

`leer.py`:

```text
Socia 14, documento 00.000.014
```

`huella.py`:

```text
hash guardado: c6cba780fe4bf7d859fbac021d3933a59830f22df88f30cf0d759bed405bd31b
con la referencia vieja: False
con la referencia nueva: True
```

`marca.py`:

```text
bueno, con su marca: True
falso, con la marca del bueno: False
falso, con un hash: False
falso, con otra clave: False
falso, desde una pantalla: True
```

> **Fuente:** la lectura de la parte 1, que es optativa, es de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), de Elaine Barker, NIST. Qué es un módulo y dónde lo busca Python, del [tutorial de Python, §§6 y 6.1.2](https://docs.python.org/es/3/tutorial/modules.html). Las funciones, de la documentación de [base64](https://docs.python.org/es/3/library/base64.html), [hashlib](https://docs.python.org/es/3/library/hashlib.html) y [hmac](https://docs.python.org/es/3/library/hmac.html). La documentación de Python solo se enlaza. Los pedidos, los programas y los casos son propios.
