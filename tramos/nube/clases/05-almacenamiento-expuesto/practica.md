# Ocho depósitos y un enlace (165 min)

La práctica suma 165 minutos en seis partes. Son dos mitades: los depósitos (partes 1 a 4) y el enlace firmado (5 y 6). **Se puede cortar después de la 4 y seguir otro día.** Todo queda en `trabajo/`.

**Ayuda permitida: documentación** en las partes 1, 3, 4 y 5: las lecturas, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 2 y 6, **sin ayuda**: tus notas, esta consigna y los archivos. Todo es gratis y sin cuenta. Solo la parte 1 y la descarga usan internet.

Necesitás Python 3.9 o posterior. **Si un paso falla, no sigas con el siguiente:** anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos son ficticios.** Los depósitos son archivos en tu computadora: nada se conecta a un proveedor. No busques esos nombres, ni depósitos abiertos de nadie, en internet.

## 1. Tres páginas (25 min)

Están en inglés.

1. En [la página de AWS sobre el bloqueo del acceso público](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html), leé «The meaning of "public"», hasta el final de «Bucket policies».
   - ¿Qué dos grupos hacen pública a una lista de acceso?
   - Para AWS, una política con `"*"` deja de ser pública si se limita a un valor fijo de algún dato de una lista. ¿Está ahí la organización de quien pide, `aws:PrincipalOrgID`? ¿Y la etiqueta del archivo, `s3:ExistingObjectTag`?
2. En [la de Google sobre prevención del acceso público](https://docs.cloud.google.com/storage/docs/public-access-prevention), leé «Behavior when enforced» y «Behavior if disabled».
   - Al prender el bloqueo, ¿qué pasa con los permisos abiertos que ya estaban escritos?
   - ¿Y al apagarlo?
   - Más abajo, en «Considerations», buscá la frase que empieza con «Signed URLs». ¿El bloqueo los frena?
3. En [la de Google sobre enlaces firmados](https://docs.cloud.google.com/storage/docs/access-control/signed-urls), leé «Overview» y el primer párrafo de «When should you use a signed URL?».
   - ¿Quién lo puede usar? ¿Hasta cuándo?

Copiá la frase corta en la que te apoyás. Si una página no abre, seguí con las otras y las lecturas, y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Ocho depósitos, sin cuenta (30 min)

La **Red de Bibliotecas Populares Calafate**, inventada, guarda archivos en la nube. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. En esta clase la Red tiene **dos cuentas** en el proveedor, de la misma organización, `o-ejemplo2027`:

- **interna**, con el bloqueo general **prendido**;
- **pagina**, con el bloqueo general **apagado**, porque ahí está la página del catálogo. Con el tiempo se guardaron otras cosas en ella.

Si hiciste la clase 2, ahí usaban una sola: es la que acá se llama interna.

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/05-almacenamiento-expuesto
   python3 evaluar.py preparar
   ```

   `preparar` crea `trabajo/`, con los programas y las tablas para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. Abrí con un editor de texto los ocho archivos de la carpeta `red/`. Cada uno es un depósito y habla de **un** archivo guardado ahí:

   | Parte | Qué dice |
   | --- | --- |
   | `cuenta` | En cuál de las dos cuentas está |
   | `archivo` | El archivo que se pide |
   | `etiquetas` | Las etiquetas de ese archivo. `{}` es ninguna |
   | `politica` | La política del depósito |
   | `lista` | La lista de acceso del archivo. `Grants` son los permisos. El primero es siempre el de la propia cuenta |

3. **Hacé el papel de alguien de afuera**, que no es de la Red. Para cada depósito, decidí:

   - **`previsto`**: a quién le llega hoy ese archivo. Uno de estos cuatro: **cualquiera** (con cuenta o sin ella), **cualquiera con cuenta** (del proveedor), **nadie de afuera** o **no lo puedo evaluar**.
   - **`regla`**: la que lo decidió, una sola. El `Sid` de una línea, **lista**, **bloqueo** o, si nada lo abre, **ninguna**.
   - **`sin_bloqueo`**: a quién le llegaría si el bloqueo general estuviera apagado. Vale escribir **igual**.

   Escribilo en `trabajo/ocho.csv`. Dejá `explicacion` vacía. Si un texto lleva comas, va entre comillas dobles.

   «No lo puedo evaluar» es para una política con algo que la clase no enseñó a leer. Leemos `Effect`, `Principal`, `Action`, `Resource` con `*`, y las condiciones `StringEquals`, `StringLike` (igual, con comodines) y `StringNotEquals`.
4. **Marcá los dos en los que tenés menos seguridad.** Decidí por lo que está escrito, no por lo que te parece que la Red querría.

**Para retomar:** guardá la tabla. No la corrijas todavía.

## 3. Completar la función (30 min)

Abrí `trabajo/publico.py`. Contesta la misma pregunta que vos, y le faltan tres partes. Cada una dice `raise NotImplementedError`: reemplazá ese renglón por tu código.

| Hueco | Función | Qué devuelve |
| --- | --- | --- |
| 1 | `nombra_a_cualquiera(sentencia)` | `True` si el `Principal` de esa línea incluye el asterisco. Puede ser `"*"`, `{"AWS": "*"}` o `{"AWS": ["…", "*"]}` |
| 2 | `grupo_de_la_lista(deposito)` | `CUALQUIERA`, `CON_CUENTA` o `None`. Si están los dos grupos, el más abierto |
| 3 | El final de `decidir(deposito, bloqueo)` | Dos cosas: a quién le llega y qué regla lo decidió |

Ya vienen hechas, en `piezas.py`:

- `como_lista(valor)`: devuelve siempre una lista, aunque le pases un valor solo;
- `permisos_de_lista(deposito)`: recorre la lista de acceso y da, por cada permiso, el grupo y qué permite. `for grupo, permiso in permisos_de_lista(deposito)` los toma de a dos;
- los nombres de los grupos, `GRUPO_TODOS` y `GRUPO_CON_CUENTA`.

En el hueco 2, solo `READ` y `FULL_CONTROL` dejan leer el archivo. `READ_ACP`, por ejemplo, deja leer la lista de acceso y no el archivo.

En el hueco 3, `prohibe` y `abre` ya tienen el `Sid` de una línea, o `None`. **Antes de escribirlo**, poné en papel el orden de las preguntas. Una pista: si nada lo abre, el bloqueo no está tapando nada.

Con los tres completos, comprobá:

```sh
python3 revisar.py publico
```

Lo prueba con 21 casos chicos. Cada `FALLA` dice qué se esperaba. Corregí de a uno. Si una te frena más de 15 minutos, volvé a la primera lectura, «En qué orden decidir».

**Para retomar:** guardá `trabajo/`.

## 4. Lo previsto, lo obtenido y el arreglo (30 min)

1. **Predecí** cuántas de tus ocho filas van a coincidir, y corré:

   ```sh
   python3 evaluar.py tabla ocho
   ```

   Donde difiera, no cambies lo que habías previsto: volvé al archivo, buscá la regla y escribí en `explicacion` qué no habías mirado.
2. Ahora compará con lo que la Red **quiere**:

   | Depósito | Para qué es | Quién lo tiene que leer |
   | --- | --- | --- |
   | `red-calafate-pagina` | La página del catálogo | Cualquiera, si el archivo tiene la etiqueta `estado` en `publicado` |
   | `red-calafate-fotos` | Fotos de la feria | Cualquiera, y solo las que tienen `estado` en `publicado` |
   | `red-calafate-actas` | Actas de reunión | Solo `role/coordinacion` |
   | `red-calafate-talleres` | Quién se anotó, con teléfonos | Solo `role/coordinacion` |
   | `red-calafate-socios` | Altas de socios | Solo `role/coordinacion` |
   | `red-calafate-boletin` | Borradores del boletín | La gente de la organización |
   | `red-calafate-planillas` | Préstamos y turnos | Solo Celia |
   | `red-calafate-copias` | La copia nocturna | Solo el programa `role/copias` |

   ¿Cuáles tienen una regla de más? Contá también lo que hoy está tapado por el bloqueo, y lo que le llega a gente de la Red que no figura en la tabla.
3. Corregilos en `trabajo/depositos/`, que son tus copias. No toques `red/`. Condiciones:
   - cambiá **reglas**, en `politica` o en `lista`; no la cuenta, el archivo ni las etiquetas;
   - tiene que quedar cerrado **aunque alguien apague el bloqueo general**;
   - quien hoy está nombrado en la política tiene que seguir pudiendo leer;
   - «solo» quiere decir que tampoco lo lee otra persona u otro programa de la Red. Tu función mira nada más a alguien de afuera; `revisar.py arreglo` prueba también esto.
4. **Antes de probar**, escribí qué va a pasar con una foto nueva sin etiqueta. Después:

   ```sh
   python3 evaluar.py mirar trabajo red-calafate-fotos --etiqueta estado=publicado
   python3 evaluar.py mirar trabajo red-calafate-fotos --sin-etiqueta
   python3 evaluar.py mirar trabajo red-calafate-planillas --sin-bloqueo
   python3 revisar.py arreglo
   ```

   `mirar` corre tu función sobre un depósito. `revisar.py arreglo` prueba los dos lados: lo que se tiene que cerrar y lo que tiene que seguir andando.
5. Anotá qué cambiaste en cada uno y por qué ahí. Si pensaste en prender el bloqueo de la cuenta `pagina`, escribí qué dejaría de funcionar.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 5. Un enlace firmado (30 min)

Una tallerista de otra ciudad necesita ver los turnos de marzo. No tiene cuenta en el proveedor. El archivo está en `red-calafate-planillas`, en la cuenta interna. Nahuel le arma un enlace firmado que vence a las 10:15.

1. **Primero predecí.** Para cada caso, escribí en `trabajo/enlaces.csv` si **entra** o **se rechaza** y, si se rechaza, la `regla`: **firma**, **vencido** o **clave**.

   | Caso | Qué pasa |
   | --- | --- |
   | 1 | La tallerista lo abre a las 10:05 |
   | 2 | Se lo reenvía a un amigo, que lo abre a las 10:12 |
   | 3 | Alguien cambia en el enlace `turnos/2027-03.csv` por `turnos/2027-02.csv`, y lo abre a las 10:05 |
   | 4 | Alguien cambia en el enlace la fecha de vencimiento por la del día siguiente, y lo abre a las 10:30 |
   | 5 | La tallerista abre el enlace original a las 10:30 |
   | 6 | Nahuel retira la clave `enlaces-marzo`, con la que lo firmó. La tallerista lo abre a las 10:05 |
   | 7 | Después de eso, alguien abre a las 10:05 otro enlace al mismo archivo, firmado con la clave `enlaces-abril`, que sigue vigente |

2. Completá los dos huecos de `trabajo/enlaces.py`. Usan `hmac`, un módulo que viene con Python:

   - **Hueco 4, `firmar`.** `hmac.new(clave, mensaje, "sha256").hexdigest()` devuelve la firma como texto. Pide `clave` y `mensaje` en bytes: un string se pasa con `.encode()`. El mensaje es `texto_a_firmar(pedido)`.
   - **Hueco 5, `revisar_enlace`.** Las tres preguntas de la tercera lectura. Para comparar dos firmas usá `hmac.compare_digest(una, otra)` y no `==`: la [documentación de Python](https://docs.python.org/es/3/library/hmac.html) lo recomienda, porque `==` puede dar pistas según cuánto tarda.

   ```sh
   python3 revisar.py enlaces
   python3 evaluar.py tabla enlaces
   ```

   Explicá en `enlaces.csv` cada diferencia.
3. Armá uno de verdad y abrilo. La hora se la decís vos:

   ```sh
   python3 evaluar.py armar tallerista red-calafate-planillas/turnos/2027-03.csv 2027-03-15T10:15:00Z
   python3 evaluar.py abrir tallerista 2027-03-15T10:05:00Z
   ```

   Queda en `trabajo/enlaces/tallerista.txt`. ¿En qué parte dice para quién es?
4. Copiá ese archivo con el nombre `alterado.txt`, en la misma carpeta, y cambiale una sola cosa. Escribí qué esperás y corré `python3 evaluar.py abrir alterado 2027-03-15T10:05:00Z`.
5. Retirá la clave y volvé a abrir el primero, a la misma hora:

   ```sh
   python3 evaluar.py retirar enlaces-marzo
   python3 evaluar.py abrir tallerista 2027-03-15T10:05:00Z
   ```

   Escribí a quién más le cortaste el acceso si con esa clave se habían firmado otros veinte enlaces.
6. `abrir` muestra que el bloqueo general está prendido, y el enlace entra igual. Tu programa ni siquiera mira el bloqueo, así que **esto no prueba** qué hace un proveedor. ¿Qué frase de las que copiaste en la parte 1 lo sostiene?

**Para retomar:** guardá `trabajo/`.

## 6. El teatro, y dos propuestas (20 min)

**Sin ayuda.** La tabla va en `trabajo/teatro.csv`; lo demás, en papel. Casos ficticios.

**El teatro.** Un teatro independiente tiene una sola cuenta, con el bloqueo general **prendido**. La semana que viene lo quiere apagar para que cualquiera vea sus afiches. Sus cuatro depósitos están en la carpeta `teatro/`.

1. Completá `trabajo/teatro.csv`, con las mismas columnas que antes.
2. Si apagan el bloqueo, ¿qué hay que arreglar antes, y en qué regla? ¿Los afiches se van a ver? ¿Qué falta averiguar?

**Dos propuestas.** Volvé a `red-calafate-talleres` como estaba al principio, abierto por su lista de acceso. Alguien propone dos arreglos: «cifremos el disco donde está guardado» y «cerremos los puertos del router de la biblioteca». Para cada uno, escribí en dos oraciones de qué protege y por qué acá no alcanza.

Recién entonces compará:

```sh
python3 evaluar.py tabla teatro
python3 revisar.py
```

El segundo comando revisa todo menos tus respuestas en papel y tus explicaciones: eso lo comparás con la solución.

**Para retomar:** guardá todo antes de abrir la solución.
