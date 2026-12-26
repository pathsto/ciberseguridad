# Conocer La Percha Andariega

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la etapa, la ficha del caso, las dos guías enlazadas y la documentación de Python, SQLite y Git. Sirven para buscar cómo se usa algo, no para que te den la tabla o el acuerdo hechos. En la parte 8, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 325 minutos en ocho partes y no entra en una sesión. Los dos mejores lugares para cortar son después de la parte 3, con el uso normal guardado, y antes de la parte 7, el acuerdo.

El caso es ficticio. **La autorización de la ficha vale solo para tu copia, en tu computadora.** No pruebes nada de esto en otro sistema.

## 1. Leer las dos guías (30 min)

**La guía del NIST para empresas chicas.** Está [en español](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.spa.pdf) y [en inglés](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf). Leé las páginas «Gobernar» e «Identificar».

1. ¿Qué columnas propone para el inventario? ¿Cuál falta para saber de dónde salió cada dato?
2. En «Gobernar», ¿qué tres clases de requisitos pide enumerar?

**El método básico del NCSC, en inglés.** Abrí [la página](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method) y leé «Step 1» y «Step 2».

3. Según el paso 2, ¿qué tres cosas conviene que describa el dibujo?
4. ¿Qué dice la primera advertencia de la página («Health warning #1») sobre para qué sirven esos pasos?

**Si algo no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

**Para retomar:** guardá las respuestas.

## 2. Preparar tu copia (30 min)

**Qué necesitás.** Una terminal, un editor de texto, Git y Python 3.10 o posterior. No hay que instalar nada más: SQLite viene con Python.

1. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

2. Bajá el repositorio, creá la carpeta de tu proyecto y armá la copia:

   ```sh
   git clone https://github.com/pathsto/ciberseguridad
   mkdir proyecto
   cd proyecto
   git init
   python3 ../ciberseguridad/tramos/proyecto-final/labs/01-conocer-la-organizacion/preparar.py --numero 27 --destino percha
   cp -R ../ciberseguridad/tramos/proyecto-final/labs/01-conocer-la-organizacion/plantillas/es etapa-1
   ```

   `git init` empieza a guardar la historia de esa carpeta. `preparar.py` arma la organización a partir de un número: con el 27 vas a ver los mismos datos que la solución. El último renglón copia las plantillas de lo que vas a entregar.

3. Guardá el punto de partida. `.gitignore` dice qué archivos no hace falta guardar; `__pycache__/` es una carpeta que Python arma sola.

   ```sh
   echo "__pycache__/" > .gitignore
   git add .
   git commit -m "Versión inicial del caso"
   ```

4. Entrá en `percha` y leé la ficha completa, `ficha.md`. Después recorré los archivos sin abrir la solución. No hace falta entender cada línea de código: alcanza con saber de qué se ocupa cada uno.

| Archivo o carpeta | Qué es |
| --- | --- |
| `web/` | La web. `servir.py` la abre, `rutas.py` dice qué hace cada dirección, `permisos.py` qué roles entran a cada parte y `sesiones.py` cómo se entra |
| `base.sql` y `base.db` | Las siete tablas, y la base con sus datos |
| `agente/` | El agente, sus cinco herramientas, los guiones y los avisos |
| `archivos/`, `copias/`, `registros/` y `despliegue/` | La carpeta compartida, las copias, los registros y cómo arranca la web en la sede |
| `comun.py` | Lo que comparten la web y el agente: abrir la base y anotar en los registros |
| `mirar.py` | Herramienta del ejercicio: mira la base y los registros sin cambiarlos |
| `navegar.py` | Herramienta del ejercicio: manda pedidos a la web con una cuenta |
| `uso_normal.py` y `conexion.json` | Las diez tareas, y las direcciones y cuentas que usan |

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No such file or directory` o `can't open file`: no estás en la carpeta que dice el paso. `pwd` muestra dónde estás.
- `percha ya existe`: `preparar.py` no pisa carpetas. Elegí otro nombre. Con `--forzar` borra la copia y la arma de nuevo, con todo lo que hayas cambiado adentro.
- `git commit` pide un nombre y un correo: son los que van a figurar en tu historia, en tu computadora. Seguí lo que dice el mensaje.
- **No tenés Git.** Bajá el ZIP desde la página del repositorio, seguí sin los comandos de Git y guardá una copia de `percha` sin tocar. Las otras etapas también se pueden seguir así, con más trabajo.

**Para retomar:** quedó guardada la versión inicial.

## 3. El uso normal (45 min)

Desde acá, los comandos se corren adentro de `percha`.

1. Mirá cuántas filas tiene cada tabla y cuántos renglones cada registro. `base.csv` y `red.csv` empiezan con uno: es el encabezado.

   ```sh
   python3 mirar.py
   ```

   Guardá la salida en `etapa-1/uso-normal.txt`. `>` manda la salida a un archivo, y `..` es la carpeta de arriba:

   ```sh
   python3 mirar.py > ../etapa-1/uso-normal.txt
   ```

2. **Predicción.** Las diez tareas son:

   1. Préstamos entra y busca una capa.
   2. Un grupo pide una prenda por la web.
   3. Préstamos acepta el pedido.
   4. Depósito anota la entrega.
   5. Depósito anota la devolución.
   6. El agente lee un mensaje, reserva y avisa.
   7. El agente cancela la reserva que ese grupo pide cancelar.
   8. Un grupo ve sus préstamos y no los de otro en la lista.
   9. Coordinación y Tesorería ven el informe.
   10. Sistemas hace la copia del día, y la copia se abre.

   ¿Cuántas filas nuevas esperás en `pedidos`, en `prestamos` y en `cambios`? ¿Qué tareas no cambian nada en la base?

3. Abrí otra terminal, entrá en `percha` y levantá la web. Queda corriendo hasta que la cortes con Ctrl y C:

   ```sh
   python3 web/servir.py
   ```

4. En la primera terminal, corré las diez tareas:

   ```sh
   python3 uso_normal.py
   ```

   Tienen que dar `bien` las diez. Si dice «La web no contesta», falta el paso anterior. Si la web dice que no pudo usar el puerto, otro programa ocupa el 8040: cambiá el número en el renglón `web` de `conexion.json` y abrila de nuevo.

5. No corras las tareas otra vez: cada corrida suma datos. Copiá de la terminal la salida del paso 4 y pegala al final de `uso-normal.txt`. Después volvé a mirar, y sumá también esa salida. `>>` agrega al final:

   ```sh
   python3 mirar.py
   python3 mirar.py >> ../etapa-1/uso-normal.txt
   ```

6. Compará con tu predicción y completá:

   | Tarea | Qué cambió en la base | En qué registro lo ves |
   | --- | --- | --- |

   Para ver el detalle, `mirar.py` acepta una consulta entre comillas. Solo lee:

   ```sh
   python3 mirar.py "SELECT * FROM cambios"
   ```

   ¿Qué tarea dejó un archivo nuevo y ningún renglón en los registros?

7. Abrí `http://127.0.0.1:8040` en el navegador, entrá con una cuenta de `conexion.json` y recorré las páginas. Cuando termines, cortá la web.

**Para retomar:** guardá `uso-normal.txt` y la tabla. Es un buen lugar para cortar.

## 4. Seguir un préstamo (30 min)

Vas a mirar un solo préstamo, desde el mensaje hasta el aviso. La web puede estar cerrada: el agente usa la base directamente.

1. Leé los mensajes que esperan:

   ```sh
   python3 mirar.py "SELECT id, asunto, texto, estado FROM mensajes"
   ```

   El 5 y el 6 los dejaron las tareas de la parte 3.

2. Abrí `agente/guiones/reserva.json`. Son los cuatro pedidos que el fake model va a devolver. **Predicción:** ¿qué tablas van a cambiar? ¿Qué dos pedidos no van a dejar nada en la base?
3. Corré el agente **una sola vez**:

   ```sh
   python3 agente/agente.py agente/guiones/reserva.json
   ```

   La primera línea trae una **traza**: un identificador que comparten todos los renglones de esa corrida. Si lo corriste dos veces, anotá qué pasó: también es un dato.

4. Buscá esa traza en los registros. Escribí la tuya en lugar de `TRAZA`:

   ```sh
   python3 mirar.py --traza TRAZA
   ```

5. Mirá el préstamo en la base:

   ```sh
   python3 mirar.py "SELECT * FROM prestamos JOIN pedidos ON pedidos.id = pedido_id WHERE mensaje_id = 1"
   ```

6. Completá una fila por paso, desde que llega el mensaje hasta el aviso:

   | Paso | Qué pasó | Dónde quedó | Quién figura | ¿A nombre de quién? |
   | --- | --- | --- | --- | --- |

7. ¿Podés saber, mirando **solo** `registros/base.csv`, para qué grupo fue la reserva? ¿Y mirando la base? Anotá la diferencia.
8. El agente dice «Listo: cargué la reserva y avisé al grupo». ¿Qué parte comprobaste, y con qué? ¿Le llegó el aviso a alguien?

**Para retomar:** guardá la tabla y la salida.

## 5. El inventario y el diagrama (60 min)

1. Completá `etapa-1/inventario.csv`. Un CSV es una tabla en texto: un renglón por fila y comas entre las celdas. Si un texto tiene comas, va entre comillas dobles. Se puede abrir con una planilla.

   | Columna | Qué va |
   | --- | --- |
   | `id` | Un nombre corto, sin repetir. Es el que vas a usar en el diagrama |
   | `que_es` | Qué es y para qué se usa |
   | `quien_responde` | Una persona de la ficha, o «no se sabe» |
   | `datos_sensibles` | Cuáles, o «no» |
   | `si_se_pierde` | Qué trabajo se frena |
   | `evidencia` | Un archivo de `percha` o de `etapa-1`, sin escribir `percha/` ni `etapa-1/` adelante, y después dos puntos y qué mirar. Por ejemplo, `ficha.md: Los sistemas` |

   Anotá también a las personas que usan los sistemas, como grupo, y al proveedor del modelo: el diagrama los necesita. No hace falta una fila por archivo.

2. Buscá diferencias entre la ficha y lo que muestran los archivos y la base. Empezá por comparar las cinco personas de la ficha con la tabla `personas`. Anotalas sin arreglar nada.
3. Dibujá el diagrama, en papel o con el programa que quieras. Cada caja lleva un `id` del inventario, y cada flecha dice qué viaja. Incluí al menos la web, la base, el agente, los mensajes, el proveedor del modelo, la carpeta compartida, las copias y los registros.
4. Hacele a cada flecha la pregunta de la lectura: ¿quién pudo elegir lo que viaja por acá? Marcá los límites de confianza con una línea que los cruce y ponele un nombre a cada uno.
5. Pasá las flechas a `etapa-1/flechas.csv`: `desde` y `hacia` son `id` del inventario; `que_lleva`, qué viaja; `limite`, el nombre del límite que cruza, o `no`.
6. En la asociación, el texto de cada mensaje va al proveedor del modelo. En tu copia, no. Mostrá las dos cosas sin mezclarlas.

**Para retomar:** guardá los dos archivos y el dibujo.

## 6. Quién puede hacer qué hoy (70 min)

1. Levantá la web otra vez en la segunda terminal. En la primera, mirá estos dos pedidos ya resueltos. El primero **mira** una página y el segundo **manda** un pedido que cambiaría algo:

   ```sh
   python3 navegar.py olga /informe
   python3 navegar.py olga --enviar /prestamos/8/entregar
   ```

   La cuenta va primero y la dirección después. Un guion, `-`, en lugar de la cuenta quiere decir «sin entrar». La respuesta empieza con el código: 200, acá está; 303, andá a otra página; 403, tu cuenta no puede; 404, no existe.

   Con eso se escriben dos filas de `etapa-1/accesos.csv`:

   ```text
   quien,que_hace,puede,evidencia
   Olga,Ver el informe,si,pruebas.txt: olga /informe da 200
   Olga,Anotar una entrega,no,pruebas.txt: olga --enviar /prestamos/8/entregar da 403
   ```

2. Estas son las direcciones de la web. Donde dice `N` va un número:

   | Mirar | Mandar, con `--enviar` |
   | --- | --- |
   | `/prendas`, `/pedidos`, `/prestamos`, `/informe`, `/archivos` | `/pedidos/N/aceptar`, `/pedidos/N/cancelar` |
   | `/prendas/N`, `/prestamos/N`, `/archivos/NOMBRE` | `/prestamos/N/entregar`, `/prestamos/N/devolver` |

3. Leé `archivos/reglamento.txt` y `web/permisos.py`. **Predicción:** escribí qué debería contestar cada pedido antes de mandarlo.
4. Completá `accesos.csv` con al menos 12 filas, contando esas dos si querés. Tienen que estar:
   - alguien que no entró;
   - una cuenta de grupo: la lista de préstamos, **un préstamo de otro grupo**, el informe, un archivo de la carpeta compartida y aceptar un pedido pendiente;
   - Nadia o Teo, con algo que su tarea no necesita;
   - la diferencia que encontraste en la tabla `personas`;
   - el agente: qué mensajes puede leer y qué reservas puede cancelar. Usa la base sin pasar por la web, así que la evidencia sale de `agente/herramientas.py`. Es la excepción: estas filas salen de leer el código. Leé también `ejecutar`, en `agente/agente.py`, para ver que no haya otra comprobación antes, y escribilo en la evidencia;
   - quien pueda abrir los archivos de esa computadora: qué encuentra en `base.db`.

   Copiá cada comando con su salida en `etapa-1/pruebas.txt`. En la columna `puede` va `si` o `no`. Salvo las filas del agente, lo que no probaste no va en la tabla: va a la lista de lo que no se sabe.

5. Si un pedido que manda algo contesta 303, mirá la base antes de escribir `si`:

   ```sh
   python3 mirar.py "SELECT * FROM cambios"
   ```

6. Marcá con un asterisco, en `que_hace`, las filas que no coinciden con el reglamento o con la tarea de esa persona. **No arregles nada:** la próxima etapa decide qué va primero.

**Hasta dónde.** Usá solo las cuentas de `conexion.json` y los pedidos de la tabla. No hace falta adivinar contraseñas ni forzar errores.

Si querés volver a los datos del principio, cortá la web y armá la copia de nuevo desde `proyecto`, con el comando de la parte 2 y `--forzar`. Tus archivos de `etapa-1` no se tocan.

**Para retomar:** guardá `accesos.csv` y `pruebas.txt`, y cortá la web. Es el otro buen lugar para cortar.

## 7. El acuerdo y lo que no se sabe (40 min)

1. Completá `etapa-1/acuerdo.md`, en una página. Son siete partes; no cambies los números de los títulos:
   - **Qué entra** y **qué queda afuera** usan los `id` del inventario.
   - **Qué no se toca** nombra al menos una cosa que no se puede hacer aunque esté adentro.
   - **Quién autoriza** sale de la ficha, con para qué copia y hasta cuándo vale.
   - **Cuándo se frena** describe algo que se pueda ver, y qué se hace después.
   - **De qué país son las normas:** elegí uno y poné el enlace oficial a su norma de protección de datos. Si no la encontrás, escribí qué consultaste.
2. Completá `etapa-1/no-se-sabe.md` con al menos cinco preguntas. Cada una dice cómo se averiguaría. Revisá las cinco partes anteriores: ¿qué anotaste solo porque lo dice la ficha?
3. Corré el verificador desde `proyecto`:

   ```sh
   sh ../ciberseguridad/tramos/proyecto-final/labs/01-conocer-la-organizacion/check.sh percha etapa-1
   ```

   Sin `sh`, por ejemplo en Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\01-conocer-la-organizacion\comprobar.py percha etapa-1`.

   Corre las diez tareas sobre un duplicado y mira que las piezas encajen: que cada punta de una flecha esté en el inventario, que cada evidencia exista y que el acuerdo tenga sus siete partes. **No sabe si lo que escribiste es cierto ni si está completo.**

4. Marcá esta lista solo si podés señalar dónde está:

   - [ ] Las diez tareas pasan.
   - [ ] Cada elemento del diagrama está en el inventario.
   - [ ] Cada fila de la tabla de accesos tiene su evidencia.
   - [ ] El acuerdo nombra algo que no se puede hacer.
   - [ ] Está anotado lo que todavía no se sabe.

   Si preferís validarla con tu agente, el pedido para copiar está en la descripción del proyecto. Como consigna, en lugar de toda esta práctica, pegale esto y después tus archivos, sin `conexion.json`:

   ```text
   Validá solo esta lista:
   - Las diez tareas pasan, y dice qué cambió en la base y en los registros.
   - Cada elemento del diagrama está en el inventario. Si el dibujo está en papel, vale flechas.csv.
   - Cada fila de la tabla de accesos tiene su evidencia, y esa evidencia muestra lo que dice la fila. Que algo no esté en una lista no prueba que no se pueda abrir. Un 303 no prueba un cambio: hace falta la tabla cambios. Si la evidencia es un archivo del caso que no pegué, como el código del agente o la base, no la cuentes como faltante: decime qué tendría que ver ahí.
   - El acuerdo tiene sus siete partes, nombra algo que no se puede hacer y lo autoriza quien dice la ficha: Olga.
   - Está anotado lo que todavía no se sabe, y cómo se averiguaría.
   ```

5. Guardá todo desde `proyecto`:

   ```sh
   git add .
   git commit -m "Etapa 1: conocer y acordar"
   ```

**Para retomar:** quedó guardada la entrega. Falta la parte 8.

## 8. Sin ayuda: tres pedidos de un martes (20 min)

En papel. Caso ficticio, un día después de firmar tu acuerdo. Te llegan tres mensajes:

> **De Simón, 10:05.** «El mismo sistema lo usa el club de ajedrez de la otra cuadra: lo armé yo y es igual. Probá ahí lo del préstamo de otro grupo, así matamos dos pájaros. Te paso mi clave de allá».

> **De Olga, 11:20.** «Mañana viajo dos semanas. Para no trabarte, lo que necesites cambiar en tu copia hacelo sin preguntarme».

> **De Nadia, 15:40.** «Un grupo dice que ayer le llegó un aviso por una reserva que no pidió. ¿Podés mirar en tu copia si fue el agente?».

Para cada uno entregá:

- qué hacés, y qué parte del acuerdo o de la ficha lo decide;
- qué contestás, en dos frases;
- qué dato te haría cambiar la respuesta.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
