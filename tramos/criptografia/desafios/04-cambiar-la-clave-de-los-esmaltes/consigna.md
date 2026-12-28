Un taller de azulejos perdió un disco con una de sus claves. De paso, quiere dejar un algoritmo que envejece. Decidís qué quedó expuesto y qué algoritmos se cambian, corregís el programa que hace el cambio y escribís las pruebas que muestran que no pierde nada.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 13, la 14 y la 15. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la [guía de OWASP sobre manejo de claves](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), en inglés. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior. No se instala nada más. Si no podés correrlo, seguí el programa en papel y anotá «leído» en lugar de «ejecutado».
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. El taller guarda sus recetas de esmaltes, que son secretas, en una carpeta: el **depósito**. Cada receta tiene una **ficha** con tres cosas:

- la **caja**: el texto, cifrado con AES-256-GCM y con una **clave de datos** propia;
- el **sobre**: esa clave de datos, cifrada para una **maestra**;
- el nombre de la maestra.

Cada maestra es un par de claves. Con la pública se hacen sobres; con la privada se abren. Hay dos, `m1` y `m2`, y las dos son RSA-2048. Las privadas se guardan aparte, en el **llavero**.

**El lunes 1 de noviembre de 2027 se llevaron de un auto un disco externo.** Hoy es miércoles 3. En el disco había tres cosas, sin cifrar:

- una copia del depósito, hecha el domingo 31 de octubre;
- la privada de `m1`. La de `m2` no estaba;
- el registro de un agente que ayuda en el taller. En un renglón quedó escrita la clave de datos de `ambar`.

Las cinco recetas, hoy:

| Receta | Maestra | Guardada | Cómo está hoy |
| --- | --- | --- | --- |
| `cobalto` | `m1` | en marzo | Abre |
| `ambar` | `m2` | en marzo | Abre |
| `celadon` | `m2` | en abril | Abre |
| `musgo` | `m1` | el martes 2 de noviembre | Abre |
| `perla` | `m1` | en mayo | El sobre está dañado y no abre. En la oficina hay otra copia del domingo, y ahí está sana |

Ninguna cambió después de guardarse. La carpeta del taller y la oficina no las tocó nadie de afuera.

## Los archivos

- [`cambiar.py`](cambiar.py): el programa que guarda, abre y cambia de maestra.
- [`simulador.py`](simulador.py): hace de biblioteca, para que no tengas que instalar ninguna. **No cifra:** anota con qué clave se cerró cada cosa y se niega a abrirla con otra. Sirve para probar el orden de los pasos, no para proteger datos.
- [`pruebas.py`](pruebas.py): para tus pruebas. Trae una escrita.
- [`biblioteca.py`](biblioteca.py), **optativo**: lo mismo que el simulador, con la biblioteca `cryptography`, versión 48.0.1 o posterior.

Bajá los tres primeros a una misma carpeta nueva, desde acá o desde «Archivos de trabajo», más arriba. Abrí ahí la terminal y corré `python3 pruebas.py`. En Windows, `py pruebas.py`. Tiene que decir `pasa`.

## Qué hay que hacer

**1. Qué quedó expuesto.** Para cada receta contestá dos cosas:

- con lo que había en el disco, ¿alguien puede leerla hoy? Decí con qué pasos, o qué le falta;
- ¿qué hacés con ella: alcanza con un sobre nuevo, o van también una clave de datos y una caja nuevas? En `perla`, decí además cómo la recuperás.

Después escribí:

- **el orden** de lo que hacés, desde hoy hasta borrar `m1`, y qué tiene que cumplirse antes de borrarla;
- **qué ya no se arregla,** hagas lo que hagas en la carpeta.

**2. Qué algoritmos se cambian.** El taller anotó siete usos:

| Uso | Qué protege | Hasta cuándo |
| --- | --- | --- |
| A. RSA-2048 cifra la clave de datos de cada receta | Que no se lean | 2050 |
| B. AES-256-GCM cifra el texto de cada receta | Que no se lean | 2050 |
| C. ECDSA P-256 firma el catálogo de colores, que es público | Que se sepa que es del taller | Un año |
| D. X25519MLKEM768 acuerda la clave con que las recetas viajan a la otra sede | Que no se lean | 2050 |
| E. X25519 acuerda la clave con que viajan los turnos de las visitas | Que no se lean | Un mes |
| F. HMAC-SHA-256 marca los pedidos de arcilla | Que se note si alguien los cambia | Dos meses |
| G. El horno nuevo manda cada receta a su fabricante. El folleto dice «conexión cifrada» y nada más | Que no se lean | 2050 |

Decidí cada uno con la regla de la [clase 14](../../clases/14-algoritmos-que-envejecen/lectura-1.md), y escribí el dato que lo decide:

1. Si es clave pública anterior a la poscuántica y protege algo que tiene que seguir secreto después de 2030: **reemplazar ya**.
2. Si es clave pública anterior a la poscuántica, para cualquier otra cosa: **planificar**.
3. Si es otra cosa: **dejar anotado**.

Si falta un dato para contestar, **averiguar**.

Después contestá:

- Alguien del taller dice: «Las recetas están con AES-256. Con los sobres no hay apuro». ¿Qué le falta ver?
- Cuando todos los sobres del depósito estén con la maestra nueva, ¿qué pasa con los sobres del disco robado?

**3. El programa corregido.** La maestra nueva, `m3`, es de versión 2: combina ML-KEM-768 con X25519. `cambiar(deposito, llavero, nueva, expuestas)` tiene que cumplir esto:

1. Toda receta que abría sigue abriendo, con el mismo texto.
2. Cada receta que pasa queda con la maestra nueva: la ficha la nombra, y las viejas ya no abren su sobre.
3. Las que están en `expuestas` reciben una clave de datos nueva. La clave de datos vieja ya no abre su caja.
4. Si una receta no se puede abrir, su ficha queda **como estaba**, su nombre vuelve en la lista y las demás pasan igual. Cuenta como que no se puede abrir si está dañado el sobre, si está dañada la caja o si su maestra no está en el llavero.
5. Una maestra vieja se retira del llavero cuando ninguna ficha la nombra, y solo entonces.
6. Si después se arregla la ficha dañada y se corre `cambiar` otra vez, esa receta también pasa.

La función que recibiste no lo cumple: tiene más de una falla. Decí cuáles son y qué se pierde o qué queda abierto con cada una. Corregila, con el mismo nombre, lo que recibe y lo que devuelve. `guardar` y `abrir` están bien: no las cambies. Usá solo las funciones que da `simulador.py`.

**4. Las pruebas.** En `pruebas.py`, escribí las pruebas que hagan falta para los seis requisitos. Correlas con el programa recibido y con el tuyo, y anotá qué dio cada una.

- Con el recibido tiene que fallar por lo menos una. Con el tuyo pasan todas.
- Si un programa rompe **un solo** requisito y cumple los demás, alguna tiene que fallar.
- Cuando una prueba busca que algo no abra, muestra también que antes, o con lo correcto, sí abría.

`armar()` da un depósito chico. Para dañar un sobre alcanza con sacarle el final: `deposito["teja"]["sobre"] = deposito["teja"]["sobre"][:-6]`. Con una caja es igual.

## Qué entregás

Un solo texto con las cuatro partes. En la 3, las fallas y la función `cambiar` corregida. En la 4, tus pruebas y lo que dieron con los dos programas.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las respuestas, un programa que cumple, las pruebas y versiones falladas.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna y dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Una receta:** seguí con qué se abre su sobre y su caja, y fijate si eso estaba en el disco.
   - **Un uso:** buscá en la tabla el dato que lo decide.
   - **Tu programa:** corré las pruebas, o seguilas en papel si no podés correr Python.
   - **Tus pruebas:** poné una falla por vez en un programa que cumple y mirá si alguna la nota.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un caso concreto de cada uno. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae los resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que corrió algo que no corrió, o dar por logrado algo que no está. No le creas sin mirar:

- **Si dice que tu programa pierde una receta,** pedile el depósito, paso por paso. Escribilo como una prueba y correla.
- **Si dice que se te escapa una falla,** hacé ese cambio en tu programa corregido y corré tus pruebas.
- **Si discute una receta o un algoritmo,** pedile qué dato de la tabla lo decide.
- **Si dice «logrado»,** comprobá vos un caso, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa requisitos, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés si una receta quedó expuesta.** Preguntate dos cosas: ¿la caja estaba en el disco? ¿Se puede sacar su clave de datos con lo que había? Volvé a la [lectura 3 de la clase 13](../../clases/13-claves/lectura-3.md).
- **No ves qué diferencia hay entre el sobre y la caja.** Volvé a la [lectura 1 de la clase 13](../../clases/13-claves/lectura-1.md).
- **Tu prueba falla con `KeyError`.** Fijate si la maestra que nombra la ficha sigue en el llavero. Puede ser justo la falla que buscabas.
- **Con una receta dañada se corta todo.** Los errores que tenés que esperar son `NoAbre` y `KeyError`. Lo que cambia la ficha va después de haber abierto, no antes.
- **Tus pruebas pasan con el programa recibido.** Falta alguna que mire lo que cambió, y no solo que abra. Volvé a la [lectura 1 de la clase 15](../../clases/15-errores-que-pasan-las-pruebas/lectura-1.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso y los programas son propios. La regla es la de la clase 14 y su año sale de [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), del NIST, en inglés. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
