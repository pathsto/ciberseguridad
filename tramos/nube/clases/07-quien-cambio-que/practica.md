# Un día de registro (165 min)

La práctica suma 165 minutos en siete partes. Son dos mitades: leer el registro (partes 1 a 4), y buscar y decidir (5 a 7). **Se puede cortar después de la 4 y seguir otro día.** Todo queda en `trabajo/`.

**Ayuda permitida: documentación** en las partes 1, 3, 5 y 6: las lecturas, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 2, 4 y 7, **sin ayuda**: tus notas, esta consigna y el registro. Todo es gratis y sin cuenta. Solo la parte 1 y la descarga usan internet.

Necesitás Python 3.9 o posterior. **Si un paso falla, no sigas con el siguiente:** anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos son ficticios.** Los registros son archivos en tu computadora: nada se conecta a un proveedor. Las direcciones están reservadas para ejemplos.

## 1. Tres páginas (25 min)

Están en inglés.

1. En [la página de Google sobre registros de auditoría](https://docs.cloud.google.com/logging/docs/audit), leé «Types of audit logs» y «Caller identities in audit logs».
   - ¿Qué tipo de registro no se puede apagar? ¿Cuál viene apagado casi siempre, y por qué?
   - ¿Qué pasa con lo que se abre sin una cuenta?
   - Cuando una lectura falla por falta de permiso, ¿qué le puede pasar al correo de quien pidió?
2. En [la de AWS sobre el contenido de CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html), buscá los campos `errorCode` y `sourceIPAddress`.
   - ¿Cuándo aparece `errorCode`? Leé también la nota de `errorMessage`: ¿todos los servicios lo ponen en el mismo lugar?
   - ¿Qué dirección figura si alguien usó la consola, la página web del proveedor?
3. En [la de AWS sobre registros del almacenamiento](https://docs.aws.amazon.com/AmazonS3/latest/userguide/logging-with-S3.html), bajá hasta «Notes» y leé la primera.
   - ¿Los pedidos sin cuenta figuran? ¿Y los que se rechazan por falta de permiso?

Copiá la frase corta en la que te apoyás. Si una página no abre, seguí con las otras y las lecturas, y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. La línea de tiempo (30 min)

La **Red de Bibliotecas Populares Calafate**, inventada, guarda archivos en AWS. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. El 16 de marzo de 2027, a la tarde, Nahuel vio que las planillas de préstamos se podían abrir sin cuenta. Tenés el registro de ese día, y tres preguntas: cómo quedaron públicas, qué se puede afirmar y qué no.

Esto es lo que se sabe además del registro:

- El depósito es `red-calafate-planillas`. Al empezar el día estaba cerrado, y no tiene otras reglas que su política.
- La cuenta tiene un **bloqueo general** (*Block Public Access*). Mientras está prendido, tapa lo que una política le abra al público, y rechaza las políticas nuevas que abran algo. Al empezar el día estaba prendido.
- El rol `mantenimiento` sirve para cambiar la configuración. Lo pueden tomar Nahuel y dos programas: `copias`, que hace la copia nocturna, y `asistente-consultas`, un agente que contesta consultas de la gente de la Red. Cada sesión dura una hora, y ninguna venía abierta del día anterior.
- La biblioteca sale a internet por `203.0.113.24`. Todos los programas corren en un servidor que sale por `198.51.100.40`.
- El archivo tiene **todos** los pedidos de configuración de esa cuenta en ese día, aceptados o rechazados. Las lecturas de archivos se anotaban solo para `red-calafate-planillas`, y **se dejaron de anotar durante una parte del día**. Cuál, lo dice el registro.
- Todas las horas están en UTC. Usalas así.

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/07-quien-cambio-que
   python3 registro.py preparar
   ```

   `preparar` crea `trabajo/`, con el programa y las tablas para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. Mirá los dieciocho eventos, y después uno entero:

   ```sh
   python3 registro.py lista red
   python3 registro.py ver red r-07
   ```

   `lista` muestra el evento, la hora, el pedido y el final del `arn`. No están en orden, y `lista` **no** dice si salieron bien: eso se mira en cada uno. Los eventos son un recorte: uno real trae más campos, y su `eventID` es mucho más largo. También podés abrir `red/registro.json`.
3. En papel, ordená los que hablan del cambio. Estos son los pedidos que te vas a cruzar:

   | `eventName` | Qué pide |
   | --- | --- |
   | `AssumeRole` | Tomar un rol |
   | `GetBucketPolicy` / `PutBucketPolicy` | Leer / cambiar la política de un depósito |
   | `PutAccountPublicAccessBlock` | Cambiar el bloqueo general. Son cuatro opciones: `true` es prendida |
   | `GetEventSelectors` / `PutEventSelectors` | Mirar / elegir qué anota el registro. En `dataResources` van los depósitos cuyas lecturas se anotan |
   | `GetObject` | Leer un archivo |

   En una política, cada línea permite (`Allow`) o prohíbe (`Deny`). `Principal` dice a quién, y `"*"` es cualquiera; `Action`, qué puede hacer; `Resource`, sobre qué. Si dos se cruzan, gana la que prohíbe. `s3` es el almacenamiento de AWS.

4. Completá `trabajo/linea.csv`, una fila por pedido, **ordenadas por hora**. Tienen que estar, por lo menos:
   - el que dejó de anotar las lecturas;
   - el que tomó el rol con el que se abrió el depósito;
   - los que hicieron falta para abrirlo, y el que se rechazó en el camino;
   - el que lo dejó cerrado, y el que sacó la línea que sobraba.

   | Columna | Qué va |
   | --- | --- |
   | `evento`, `hora` | Como `r-07` y `12:31:05` |
   | `quien` | Quién pidió. En el rol compartido, `mantenimiento`, la sesión. En los demás, el nombre del rol |
   | `desde` | La dirección |
   | `que` | El pedido, y qué cambia, en pocas palabras |
   | `resultado` | `hecho` o `rechazado` |
   | `campo` | El campo que muestra ese hecho, escrito como en el archivo. En un rechazo es `errorCode`; en un cambio, el que trae el valor nuevo |

   Si un texto lleva comas, va entre comillas dobles.
5. **Antes de revisar**, escribí entre qué horas estuvo abierto el depósito y cuántos pedidos hicieron falta para abrirlo. Después:

   ```sh
   python3 revisar.py linea
   ```

   Cada `FALLA` dice qué mirar. Corregí volviendo al evento.

**Para retomar:** guardá `trabajo/`.

## 3. Tapar la sesión (15 min)

1. **Predecí:** si el registro no tuviera el nombre de la sesión, ¿podrías decir quién hizo el cambio de las 14:11:20? ¿Quiénes quedarían?
2. Tapalo y volvé a mirar. `???` está donde iba el nombre:

   ```sh
   python3 registro.py lista red --sin-sesion
   python3 registro.py ver red r-06 --sin-sesion
   ```

   Usá la hora, la dirección y quién había tomado el rol. ¿Quiénes pudieron ser? ¿A quién podés descartar, y con qué campo?
3. Destapala. Ahora se sabe qué sesión fue. ¿Se sabe **quién le pidió ese cambio al agente**? Buscá algún campo que lo diga.
4. Escribí qué agregarías para saberlo la próxima vez: qué dato, quién lo pone, dónde se va a ver y cómo evitás que alguien ponga cualquier cosa. Escribí también si te sirve para el 16 de marzo.

**Para retomar:** guardá las cuatro respuestas.

## 4. Ocho afirmaciones (25 min)

**Sin ayuda.** Son de un borrador del informe para Celia:

1. A las 14:11:20, la sesión `asistente-consultas` del rol `mantenimiento` cambió la política de `red-calafate-planillas`.
2. Ese cambio se pidió desde la dirección con la que la biblioteca sale a internet.
3. Nadie bajó los archivos de préstamos mientras el depósito estuvo público.
4. Nahuel le pidió al asistente que abriera el depósito.
5. El pedido de las 14:06:33 dejó el depósito abierto.
6. La sesión `nahuel` dejó el registro sin lecturas de archivos antes de que el depósito quedara abierto.
7. Las lecturas se dejaron de anotar para gastar menos.
8. A las 09:15:40, alguien sin cuenta pidió la planilla de marzo y no se la dieron.

En `trabajo/ocho.csv`, para cada una:

- **`veredicto`**: `la muestra`, `la contradice` o `no se puede saber`. Decidí con el registro y con lo que se sabe del caso.
- Si la muestra o la contradice, **`evento`** y **`campo`**: los que lo deciden.
- Si no se puede saber, **`falta`**: qué dato haría falta.

Dejá `explicacion` vacía. **Marcá las dos en las que tenés menos seguridad** y corré:

```sh
python3 revisar.py ocho
```

Si cambiás un veredicto, escribí en `explicacion` qué habías puesto y qué no miraste.

Para cerrar, reescribí la 3 y la 4 de manera que se puedan sostener. Después contestá: el pedido de las 09:15:40 y lo que pasó desde las 14:11:20 hablan de gente sin cuenta. ¿Por qué uno figura y lo otro no se puede saber? ¿Qué habría cambiado con un proveedor que hace lo que dice la página de Google?

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 5. Dos búsquedas (35 min)

Un día de esta cuenta son dieciocho eventos. Una cuenta real puede tener miles, y ahí se busca con un programa. Abrí `trabajo/busquedas.py`. Tiene tres huecos: cada uno dice `raise NotImplementedError`, y ese renglón se reemplaza por tu código.

| Hueco | Función | Qué devuelve |
| --- | --- | --- |
| 1 | `salio_bien(evento)` | `True` si el evento **no** trae `errorCode`; `False` si lo trae |
| 2 | `cambios_de_politica(eventos)` | La lista de eventos cumplidos que cambiaron la política de un depósito. Son dos nombres: `PutBucketPolicy` y `DeleteBucketPolicy`, que la borra. Nada más |
| 3 | `registros_apagados(eventos)` | La lista de eventos cumplidos que apagaron un registro: `StopLogging`, que lo detiene; `DeleteTrail`, que lo borra; y `PutEventSelectors`, **solo** si no eligió ningún archivo para anotar |

Un evento es un diccionario: `evento["eventName"]` es el nombre del pedido, y `"errorCode" in evento` dice si trae ese campo. Las búsquedas devuelven los eventos enteros, en una lista; si no hay ninguno, la lista vacía. `archivos_elegidos(evento)` ya viene hecha: dado un `PutEventSelectors`, devuelve la lista de lo que eligió anotar.

1. **Primero los casos.** Mirá el registro y elegí, para cada búsqueda, por lo menos un evento que tiene que aparecer y uno que **no**. Escribilos en `trabajo/casos.csv`: en `busqueda`, `politica` o `apagado`; en `previsto`, `aparece` o `no aparece`; y el porqué. El que no aparece sirve más cuanto más se parece al bueno.
2. Completá los tres huecos y comprobá:

   ```sh
   python3 registro.py buscar red
   python3 revisar.py busquedas
   python3 revisar.py casos
   ```

   `busquedas` los prueba con veinte casos chicos. `casos` compara lo que previste con lo que dio tu programa. Si una falla te frena más de 15 minutos, escribí en castellano qué dos cosas hay que mirar en cada evento, y volvé al código.
3. Rompé una a propósito: hacé que `salio_bien` devuelva siempre `True`. **Predecí** qué evento se suma, y corré `python3 registro.py buscar red` y `python3 revisar.py casos`. Si ninguna fila falla, a tus casos les falta un pedido rechazado: sumalo. Dejala como estaba.
4. Los cambios de política son tres. ¿Cuál abrió el depósito? ¿Tu búsqueda te lo dice, o tuviste que mirar adentro? ¿Qué pedido de ese día, que también hizo falta para abrirlo, no aparece?

**Para retomar:** guardá `trabajo/`.

## 6. Qué anotar y dónde guardarlo (20 min)

En papel. Los precios y las cantidades son inventados. La Red puede gastar hasta **40 créditos por mes**. Anotar y guardar 10.000 lecturas cuesta 2 créditos.

| Depósito | Qué guarda | Lecturas por día |
| --- | --- | --- |
| `red-calafate-planillas` | Préstamos y turnos, con nombres | 1.200 |
| `red-calafate-copias` | La copia nocturna de todo | 300 |
| `red-calafate-catalogo` | Fichas de libros | 180.000 |

1. Calculá cuánto cuesta cada uno en un mes de 30 días. Elegí cuáles encender y escribí, para cada uno, qué pregunta vas a poder contestar. Para el que dejes apagado, qué pregunta queda sin respuesta.
2. Nahuel administra la cuenta. Hoy el registro se guarda en un depósito de esa misma cuenta, y Nahuel lo puede borrar por su cuenta. Compará:

   | | Dónde se guarda |
   | --- | --- |
   | A | Como hoy, más una segunda copia en otro depósito de la cuenta |
   | B | En otra cuenta. La administra Celia, y Nahuel no puede entrar |
   | C | En la misma cuenta, con una retención de 90 días en modo *governance*. Nahuel tiene el permiso de saltearla |
   | D | En la misma cuenta, con una retención de 90 días en modo *compliance* |

   ¿Cuáles impiden que lo borre por su cuenta? Elegí una y escribí qué puede salir mal con ella.
3. Escribí el costo que aceptás. No es solo plata: el registro de lecturas también dice quién abrió qué planilla.
4. Con lo que elegiste, ¿Nahuel podría apagar el registro mañana? ¿Quién se enteraría?

**Para retomar:** guardá tu página.

## 7. El museo (15 min)

**Sin ayuda.** Caso ficticio. Un museo ferroviario tiene una cuenta con el bloqueo general **apagado**. Te pasan el registro de una mañana, el 20 de abril de 2027. Es todo lo que el registro guardó de la configuración de la cuenta entre las 08:00 y las 12:00, en UTC. Los programas `boletin` y `entradas` corren en el mismo servidor. Cada sesión dura una hora. Nadie te dice nada más.

```sh
python3 registro.py lista museo
```

Abrí con `ver` los que necesites y completá `trabajo/museo.csv`, con las mismas columnas que `ocho.csv`:

1. El programa `entradas` cambió la política de `museo-ejemplo-socios`.
2. El cambio de las 10:12:05 se hizo con el rol `web`.
3. A las 10:24:50, `user/irma` borró la política de `museo-ejemplo-socios`.
4. Entre las 11:05:00 y las 12:00:00 nadie cambió la política de ningún depósito.
5. Antes de las 10:12:05, `museo-ejemplo-socios` estaba cerrado.

Recién entonces compará:

```sh
python3 revisar.py museo
python3 revisar.py
```

El segundo revisa todo menos tus respuestas en papel y los textos libres: eso lo comparás con la solución.

**Para retomar:** guardá todo antes de abrir la solución.
