# El taller de rompecabezas

La práctica suma 160 minutos en seis partes. Podés cortar al terminar cualquiera. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: las lecturas de todo el tramo, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el diagnóstico. La parte 6 es **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de correr algo**, escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con la biblioteca instalada:** Linux, Mac o Windows, con Python 3.9.2 o posterior. Hacés todo.
- **Sin instalar:** leés el programa, escribís la tabla y los arreglos en papel y comparás con las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. El taller, las personas y las claves son inventados. `canal.py` tiene fallas a propósito: **no lo uses para proteger nada**.

**Si algo falla de una manera que la consigna no anuncia, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el [README del laboratorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/criptografia/labs/16-repaso-integrador).

## 1. Releer e instalar (30 min)

**La lectura (15 min).** Abrí la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf) del NIST, en inglés, y leé el §4.5, «Symmetric vs. Asymmetric Cryptography». Es una página y media, en las páginas 40 y 41 del documento. *Symmetric-key* es una sola clave secreta; *asymmetric-key* o *public-key*, un par; *key establishment*, que las dos partes terminen con la misma clave.

1. ¿Qué ventaja tiene cada familia?
2. ¿En qué tres situaciones dice que alcanza con la clave secreta sola?
3. El texto es de marzo de 2020. Dice que los algoritmos de clave pública aprobados «actualmente» no van a dar una protección adecuada en un mundo poscuántico. ¿Sigue siendo cierto de **todos** los que hoy tienen norma del NIST? Contestá con lo que viste en las clases 9, 11 y 14.

Para la 3 mirá también la fecha del plazo. El [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), de octubre de 2026, desaconseja la clave pública anterior a la poscuántica después de 2030 y la prohíbe en las normas del NIST después de 2035. El 3 de diciembre de 2026 el NIST [anunció](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) un calendario más exigente. Al escribir esta clase, el 23 de diciembre, no encontramos que lo haya publicado. Si cuando leés esto ya salió, vale el nuevo: anotá la fecha en que lo miraste.

Si una página no abre, contestá con las lecturas de la clase y anotá que no la cotejaste.

**La instalación (15 min).** La **terminal** es el programa donde se escriben comandos: Terminal en Linux y en Mac, PowerShell en Windows. Escribí un comando, apretá Enter y esperá a que termine.

1. Conseguí el laboratorio y entrá en su carpeta. `git clone` descarga el repositorio y `cd` entra en una carpeta:

   ```sh
   git clone --depth 1 https://github.com/pathsto/ciberseguridad
   cd ciberseguridad/tramos/criptografia/labs/16-repaso-integrador
   ```

   Sin `git`, descargá el [ZIP](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), descomprimilo y entrá con `cd` en esa misma carpeta. Si ya tenías el repositorio de otra clase y esta carpeta no aparece, corré `git pull` adentro.
2. Creá un **entorno virtual**, una carpeta con su propio Python, e instalá ahí la **biblioteca** `cryptography`, código que escribieron otros y que tu programa puede usar:

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
   .venv/bin/python -c "import cryptography; print(cryptography.__version__)"
   ```

   El último muestra la versión: anotala. En Windows, el primero es `py -m venv .venv`, y desde ahí escribí siempre `.venv\Scripts\python` en lugar de `.venv/bin/python`.
3. Prepará tu copia, una sola vez. `cp -r` copia una carpeta con todo lo que tiene adentro:

   ```sh
   cp -r entrega trabajo
   ```

**Para retomar:** guardá tus respuestas y la versión.

## 2. Leer el canal (30 min)

Caso ficticio. Un taller corta rompecabezas de madera. Cada diseño es secreto hasta que sale a la venta: si alguien conoce el tema antes, lo copia. Nélida aprueba los trabajos en la oficina. Un agente, `sierra-1`, maneja la máquina que corta. Entre los dos hay una carpeta compartida donde escribe también gente de afuera: quienes traen la madera y quienes hacen las cajas.

Esto tiene que ser cierto:

- **A.** El molde y el título los leen solo el taller y la sierra.
- **B.** La sierra corta solo lo que aprobó Nélida con su clave vigente. `nelida-1` está retirada: la reemplazó `nelida-2`.
- **C.** Corta **ese** molde, una vez, si la orden es para ella y no venció. Una orden vale hasta el día de `vence`, ese día incluido.

El programa que hace esto es `trabajo/canal.py`. Lo escribió un asistente, y su mensaje decía: «Probé un envío de punta a punta y la sierra recibió el molde correcto». Es cierto.

1. Mirá un envío. Predecí qué campos se van a poder leer:

   ```sh
   .venv/bin/python ensayar.py --ver
   ```

2. Abrí `trabajo/canal.py` con un editor de texto. `preparar` corre en el taller y `recibir`, en la sierra. Esto es lo que quizás no recordás:

   | En el programa | Qué hace |
   | --- | --- |
   | `from comun import …` | Trae funciones de `comun.py`, que ya están bien. No hace falta cambiarlas |
   | `cifrar` y `descifrar` | HPKE, con la clave pública y la privada de la sierra |
   | `firmar` y `firma_pasa` | ML-DSA. `firma_pasa` recibe el texto, la firma y la clave pública |
   | `huella` | El SHA-256 de un texto |
   | `json.dumps` y `json.loads` | Convierten un diccionario en texto, y ese texto en un diccionario |
   | `raise Rechazo("vencida")` | Corta ahí y avisa el motivo |
   | `lista` | Un diccionario: para cada nombre de clave, otro con `"publica"` y `"estado"`, que es `"vigente"` o `"retirada"` |

3. Armá la tabla de la lectura 2 con un renglón por cada uno de los **ocho** campos del envío:

   | Campo | ¿Quién puede cambiarlo? | ¿Contra qué se comprueba? | ¿Quién lo puede leer? |
   | --- | --- | --- | --- |

4. Con esa tabla, buscá las fallas. Hay **más de una**, y no te decimos cuántas. Para cada una escribí qué promesa rompe, A, B o C, y qué haría alguien de afuera para aprovecharla.
5. Anotá dos decisiones del programa que estén **bien** tomadas y qué evita cada una.

Dedicale unos 20 minutos a los puntos 3 a 5. Si te trabás, seguí: la parte 3 te va a mostrar lo que faltó.

**Para retomar:** guardá las dos tablas.

## 3. La tabla, antes de correrla (25 min)

Abrí `trabajo/tabla.txt`. Tiene once filas. Cada una es un caso que recibe la sierra, salvo la última:

| Fila | Qué pasa |
| --- | --- |
| `intacto` | El envío tal como salió del taller |
| `byte` | Alguien cambió un byte del archivo cifrado |
| `destino` | La orden es para `sierra-2` |
| `ajena` | Firmó alguien de afuera, con una clave propia, y puso el nombre `nelida-2` |
| `retirada` | Firmó la clave `nelida-1` |
| `cambiado` | La orden es verdadera. El archivo cifrado es otro, que hizo alguien de afuera con la clave pública de la sierra |
| `vencida` | La orden venció ayer. La firmó `nelida-2` así |
| `fecha` | La misma orden vencida, y alguien le cambió la fecha en el camino |
| `repetida` | El mismo envío, por segunda vez |
| `muestra` | Firmó `nelida-2`, pero para cortar una muestra en cartón, que es otro uso |
| `titulo` | ¿El título se lee en la carpeta, sin ninguna clave? |

En `byte` y en `cambiado`, esa persona también vuelve a calcular el campo `sha256`: para eso no hace falta ninguna clave.

1. Completá la tabla con lo que **tiene que pasar en un canal bien hecho**, no con lo que creés que hace este. En las primeras diez va `acepta` o el motivo del rechazo: `archivo`, `clave`, `firma`, `destino`, `vencida`, `repetida` o `no abre`. En la última, `se lee` o `no se lee`. Los motivos son estos:

   | Motivo | Quiere decir |
   | --- | --- |
   | `clave` | Ese nombre de clave no autoriza órdenes hoy |
   | `firma` | La firma no pasa con la clave que corresponde |
   | `archivo` | El archivo cifrado no es el que dice la orden |
   | `no abre` | El cifrado autenticado lo rechazó |

2. Aparte, en papel, marcá qué filas creés que **este** programa va a hacer mal. Usá tu tabla de campos.
3. Corré la tabla. El programa no te deja empezar si falta una fila:

   ```sh
   .venv/bin/python ensayar.py
   ```

4. Para cada `DISTINTO`: ¿qué línea de `canal.py` lo explica? ¿Estaba en tu lista?
5. Si hay algún `MOTIVO`, la sierra rechazó por otra cosa. Decidí si es una falla o si cambia cuando corrijas otra. No toques la tabla todavía.
6. ¿Alguna falla de tu lista no aparece en ninguna fila? Escribí la fila que la mostraría, con su control.

Sin instalar: escribí la tabla en papel y comparala con las **salidas A**.

**Para retomar:** guardá `tabla.txt`, tu lista y la salida.

## 4. Corregir sin sumar piezas (35 min)

Regla de esta parte: **ninguna clave nueva, ningún algoritmo nuevo**. Todo se corrige usando, moviendo o sacando lo que ya está.

1. Antes de tocar el programa, escribí un plan: para cada falla, si vas a **usar**, **mover** o **sacar**, y qué filas van a cambiar.
2. Corregí de a una. Después de cada una predecí y corré `ensayar.py`. Si una fila que estaba bien cambia, pará y buscá por qué.

   La primera va resuelta a medias. El programa mira que el nombre esté en la lista, y después comprueba con la clave que vino en el mensaje. La que hay que usar está en la lista:

   ```python
   ficha = lista.get(envio["clave"])
   if ficha is None:
       raise Rechazo("clave")
   if not firma_pasa(envio["texto"], envio["firma"], …):
       raise Rechazo("firma")
   ```

   `lista.get(…)` devuelve lo que hay para ese nombre, o `None` si no está.
3. Las otras son tuyas. No cambies los nombres de las funciones, lo que reciben ni los campos `texto`, `firma`, `clave` y `cifrado` del envío. Los demás campos los podés mover o sacar. `recibir` tiene que seguir devolviendo un diccionario con `titulo` y `molde`.
4. Cuando no quede ningún `DISTINTO`, mirá qué campos lleva el envío con `ensayar.py --ver`. ¿Alguno ya no comprueba nada? Sacalo y corré la tabla otra vez.
5. Si queda un `MOTIVO`, decidí: ¿se corrige el programa o la tabla? Escribí por qué.
6. Corré el verificador. Prueba tu canal con envíos nuevos, incluidos casos que no están en la tabla. Antes, anotá qué esperás:

   ```sh
   .venv/bin/python comprobar.py
   ```

   Si dice `REVISAR`, el texto nombra el caso. No te dice cómo corregirlo.

Si aparece `KeyError`, el programa busca un campo que ya no está en ese lugar. Si aparece `NameError`, hay un nombre mal escrito.

Sin instalar: escribí los cambios en papel y seguí las **salidas B**, que muestran qué filas cambian con cada uno.

**Para retomar:** guardá `canal.py` y la salida.

## 5. Lo que sobra y lo que falta (20 min)

El asistente ve tu canal corregido y propone seis agregados. Para cada uno decidí: **hace falta**, **no hace falta** o **depende**, y de qué. Nombrá la fila de la tabla que mejoraría. Si no hay ninguna, preguntate si falta una fila o si sobra la pieza.

1. «Sumemos un HMAC con una clave compartida entre la oficina y la sierra.»
2. «Guardemos en un archivo los números ya cortados.»
3. «Emitamos un certificado para la clave de Nélida.»
4. «Cifremos dos veces, por si falla uno de los algoritmos.»
5. «Hagamos una segunda copia de la clave privada de la sierra, y guardémosla en la oficina.»
6. «Cifremos también la orden, así nadie la lee en la carpeta.»

Para la 2, predecí y corré:

```sh
.venv/bin/python ensayar.py --reiniciar
```

Repite un envío después de reiniciar la sierra. ¿Qué muestra, si tu tabla dice que la fila `repetida` está bien?

Cerrá con una lista de **cuatro cosas que tu canal corregido no protege**. Para cada una, quién tendría que ocuparse.

**Para retomar:** guardá las seis decisiones y la lista.

## 6. Ensayar tu proyecto (20 min)

**Sin ayuda.** El proyecto del tramo va en el otro sentido. Es el agente el que cifra copias que no puede abrir y firma un registro. Para restaurar, la organización abre la copia y le manda los datos con una orden firmada, que trae el hash de esos datos.

1. Escribí la tabla de pruebas de **tu** proyecto. Para cada una de estas seis filas, completá el control, el único cambio, el resultado y el motivo:
   - un byte cambiado en la copia;
   - una copia cifrada para otro destinatario;
   - una orden firmada con una clave retirada;
   - una orden repetida;
   - una orden vencida;
   - una orden firmada para otro uso.
2. Al armar un caso es fácil cambiar dos cosas sin querer, y que lo frene otra comprobación. Elegí dos filas donde te pueda pasar y decí cómo lo evitás.
3. Agregá **dos filas** que no estén en esa lista y que tu proyecto necesite. Decí qué requisito prueban.
4. En el canal del taller, si se pierde la clave privada de la sierra, no se pierde ningún diseño. ¿Pasa lo mismo en tu proyecto con la clave privada de la organización? ¿Qué cambia en tu inventario de claves?

Guardá esta tabla: es la que vas a correr en el proyecto.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS, con Python 3.12.8 y cryptography 51.0.1.

**El envío.** `ensayar.py --ver`, parte 2. Los puntos suspensivos los pone el programa:

```text
texto    {"numero": 31, "para": "sierra-1"}
firma    0006268e896f210551d04e49…
clave    nelida-2
publica  3a103041f2dda49f441dbb58…
vence    2027-03-12
titulo   Medusa de 900 piezas
cifrado  b114d55966dff9528f7a4d95…
sha256   08dd13c55a86f356ce384071dc6436906ba3b336cb8c07ab04b800cb88b5ebdc
```

**Salidas A.** El canal sin corregir contra la tabla de la solución. No la mires antes de escribir la tuya:

```text
igual     intacto   acepta                                     el envío tal como salió del taller
MOTIVO    byte      escribiste: archivo; dio: no abre          cambió un byte del archivo cifrado
igual     destino   destino                                    la orden es para sierra-2
DISTINTO  ajena     escribiste: firma; dio: acepta             firmó alguien de afuera y puso el nombre nelida-2
DISTINTO  retirada  escribiste: clave; dio: acepta             firmó la clave nelida-1, que está retirada
DISTINTO  cambiado  escribiste: archivo; dio: acepta           el archivo es otro, cifrado por alguien de afuera
igual     vencida   vencida                                    la orden venció ayer
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
igual     repetida  repetida                                   el mismo envío, por segunda vez
igual     muestra   firma                                      firmó nelida-2, pero para una muestra en cartón
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 5. Rechaza por otro motivo: 1. Distintas: 5.
```

**Salidas B.** Las filas que no dan igual después de cada arreglo de la solución. No la mires antes de escribir tu plan:

```text
1. La clave sale de la lista:
MOTIVO    byte      escribiste: archivo; dio: no abre          cambió un byte del archivo cifrado
DISTINTO  retirada  escribiste: clave; dio: acepta             firmó la clave nelida-1, que está retirada
DISTINTO  cambiado  escribiste: archivo; dio: acepta           el archivo es otro, cifrado por alguien de afuera
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 6. Rechaza por otro motivo: 1. Distintas: 4.

2. Se mira el estado de la clave:
MOTIVO    byte      escribiste: archivo; dio: no abre          cambió un byte del archivo cifrado
DISTINTO  cambiado  escribiste: archivo; dio: acepta           el archivo es otro, cifrado por alguien de afuera
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 7. Rechaza por otro motivo: 1. Distintas: 3.

3. La huella del archivo pasa adentro de lo firmado:
DISTINTO  fecha     escribiste: firma; dio: acepta             la orden venció ayer y alguien le cambió la fecha en el camino
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 9. Rechaza por otro motivo: 0. Distintas: 2.

4. La fecha de vencimiento pasa adentro de lo firmado:
DISTINTO  titulo    escribiste: no se lee; dio: se lee         ¿el título se lee en la carpeta, sin ninguna clave?
Iguales: 10. Rechaza por otro motivo: 0. Distintas: 1.

5. El título pasa adentro de lo cifrado:
Iguales: 11. Rechaza por otro motivo: 0. Distintas: 0.

6. Se sacan los campos que no comprueban nada:
Iguales: 11. Rechaza por otro motivo: 0. Distintas: 0.
```

**Salida de la parte 5**, con el canal corregido:

```text
El envío, por primera vez: acepta
El mismo, después de reiniciar la sierra: acepta
```

> **Fuente:** la lectura es el §4.5 de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), de Elaine Barker, NIST. Los plazos, del §4 del [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), de Dustin Moody y colegas, NIST, y del [comunicado del 3 de diciembre de 2026](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security): los tres son de dominio público en Estados Unidos, y los miramos el 23 de diciembre de 2026. HPKE y ML-DSA, en la documentación de cryptography sobre [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/) y [ML-DSA](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/), que solo se enlaza. El caso, el programa y la tabla son propios.
