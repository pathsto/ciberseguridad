# Una semana con la respuesta guardada

El laboratorio del repaso integrador de Detección y operaciones de seguridad. Un programa arma al azar una semana de registros de la Biblioteca Rodante Amancay, que es ficticia: pone un problema real, una actividad permitida que se le parece, una regla que falla y un hueco en una fuente. Guarda la respuesta aparte y la muestra solo cuando se la pedís.

**Qué hace falta:** Linux o macOS, con Bash y Python 3.9 o posterior, que ya trae SQLite. No pide `sudo`, no instala nada y no usa la red. En Windows sirve WSL, el Linux que se instala dentro de Windows.

```sh
cd ciberseguridad/tramos/deteccion/labs/15-repaso-integrador
bash preparar.sh 15
```

El número decide la semana: con el mismo sale siempre la misma, y con otro, otra. Va de 1 a 999999. Si `trabajo/` ya existe, `preparar.sh` no la toca: cambiale el nombre con `mv trabajo semana-15`.

**No abras `armar.py`, `reglas.py`, `revisar.py`, `probar.py` ni `probar.sh` antes de terminar:** tienen las respuestas.

## Lo que hay en `trabajo/`

| Archivo | Qué es |
| --- | --- |
| `semana.db` | La base de SQLite, con los registros ya normalizados |
| `registros/` | Los cuatro archivos de donde salió. El `id` de un evento es el archivo y la línea |
| `reglas/` | `R1.sql`, `R2.sql` y `R3.sql`. Una falla |
| `pruebas.csv` | Los casos con los que se probaron |
| `antes.md` | Lo que esperás ver antes de cada paso |
| `fuentes.csv`, `unir.sql`, `casos.csv`, `cierres.csv`, `linea.csv`, `preguntas.csv`, `nota.md` | Lo que completás vos |
| `respuesta.guardada` | La respuesta, en un formato que no se lee a simple vista |

## Los comandos

```sh
python3 semana.py consulta "SELECT * FROM permisos"
python3 semana.py consulta trabajo/unir.sql
python3 semana.py alertas
python3 semana.py probar
python3 semana.py preguntas
bash check.sh forma
bash check.sh
python3 semana.py respuesta
bash check.sh regla
```

`consulta` no puede cambiar la base. `alertas` corre las reglas que estén en `trabajo/reglas/`. `check.sh forma` mira que tus archivos se puedan leer, sin decir si están bien; `check.sh` los compara con la respuesta, y `check.sh regla` revisa el arreglo y las pruebas. Un guion en una tabla es un dato vacío (NULL).

## Las tablas

| Tabla | Una fila dice |
| --- | --- |
| `eventos` | Un hecho: `id`, `hora`, `hora_llegada`, `fuente`, `equipo`, `actor`, `en_nombre_de`, `accion`, `objeto`, `resultado`, `origen`, `original`, `repite` |
| `esperadas` | Esta fuente de este equipo tiene que mandar registros |
| `identidades` | En esta fuente, este `nombre` fue de esta `identidad` entre `desde` y `hasta` |
| `permisos` | Esta identidad puede hacer esta acción, en este equipo, sobre este objeto, entre `desde` y `hasta`. `destino`, si está, dice adónde puede mandarlo. `anotado` es cuándo se escribió |
| `destinos` | A este destino se conecta la biblioteca habitualmente, entre `desde` y `hasta` |
| `relojes` | El reloj de este equipo adelanta tantos segundos (si es negativo, atrasa), con este margen de error |
| `periodo` | El comienzo y el fin de la semana |

- Las horas están en UTC, como las marcó el reloj de cada equipo. En todos los períodos, `desde` entra y `hasta` no; un `hasta` vacío quiere decir que sigue vigente.
- **Señal:** cada fuente de cada equipo manda una por hora, con `accion` «señal», aunque no pase nada.
- `origen` es la dirección desde la que se actuó, si la línea la dice. Los flujos no traen cuenta: su nombre es la dirección, y se busca con `COALESCE(actor, origen)`, que usa el segundo si el primero está vacío.
- `en_nombre_de` trae el número de permiso que usó el agente, si la línea lo dice.
- `repite` guarda el `id` de la primera línea igual, sin contar la hora de llegada. Puede ser un lote mandado dos veces.
- `mostrador (compartida)` es una cuenta que usan varias personas.

Direcciones: 10.4.1.21 es `puesto-1`, donde trabajan Irene Paz y la cuenta `mostrador`; 10.4.1.22, `puesto-2`, de Rocío Vera; 10.4.1.23, `puesto-3`, de Tomás Luna; 10.4.1.30, `archivos`, donde corre el servicio `copias`; y 10.4.1.40, `agentes`, donde corre el agente de IA `asistente-catalogo`. La base de datos y los archivos de fichas están en `catalogo`.

## Las reglas de la biblioteca

- Leer o exportar datos de socios necesita un permiso anotado en `permisos`. La lista está completa. Un permiso vale si coincide todo: identidad, equipo, acción, objeto, destino y hora.
- **Se escala** cuando alguien leyó o exportó datos de socios sin un permiso que lo cubra.

## Las fichas de las reglas

Dicen lo que cada regla **tiene que hacer**. Las consultas de `reglas/` deberían cumplirlas.

- **R1, muchos fallos y después entra.** Avisa por un ingreso con éxito si, en los 600 segundos anteriores, la misma cuenta falló cinco veces o más en el mismo equipo. A 600 segundos justos cuenta. No importa desde qué dirección fueron los fallos, ni si la línea no la dice. Las líneas repetidas y los fallos con la misma hora que el ingreso no suman; si solo con ellos se llega a cinco, la salida es `dudoso`.
- **R2, el agente lee muchas fichas de socios.** Avisa cuando la fuente `agente` llega a 30 archivos distintos de `/socios/` leídos con éxito en 3600 segundos. A 3600 segundos justos cuenta. Alcanza con una fila, en la lectura con la que se llega. No importa si las lecturas traen un permiso: eso se investiga después.
- **R3, se leen datos de socios y sale una conexión.** Avisa por una conexión a un destino que no es habitual si, desde la misma dirección y en los 3600 segundos anteriores, se exportó `socios` o se leyó un archivo de `/socios/`, con éxito. De 0 a 3600 segundos, los dos bordes entran. «Habitual» quiere decir que está en `destinos` y que era vigente a esa hora. Una conexión repetida no avisa otra vez. No ve una lectura que no dice desde qué dirección se hizo.

Una regla devuelve dos columnas: `id`, el del evento por el que avisa, y `salida`, con `avisa` o `dudoso`.

## Cómo se completa cada archivo

- **`fuentes.csv`:** un renglón por cada tramo sin señal: `fuente,equipo,desde,hasta`. Horas en punto, como `2027-03-01T14:00:00Z`; `hasta` es la primera hora que ya tiene señal.
- **`unir.sql`:** una consulta que devuelve `id` e `identidad`, con una fila por cada evento que no es señal.
- **`casos.csv`:** `lugar,caso,alertas,motivo`. En `alertas` van los `id`, separados por espacios. Cada alerta, en un solo caso.
- **`cierres.csv`:** `caso,salida,permiso,escalar,citas`. En `salida`: `problema real`, `actividad permitida`, `regla equivocada` o `no se puede determinar`. En `permiso`, el número del que lo cubre entero, o `ninguno`. En `escalar`, sí o no. En `citas`, los `id` en los que te apoyás. `problema real` quiere decir que pasó y ningún permiso lo cubre: no afirma mala intención.
- **`linea.csv`:** `id,hora_corregida,orden,nota`. La hora puede ir como `14:05:00`. En `orden`, `primero` en el primer renglón y después `seguro` o `dudoso`, respecto del renglón de arriba.
- **`preguntas.csv`:** la respuesta es `sí`, `no` o `no se puede saber`. En `evidencia`, un `id` o lo que miraste.
- **`pruebas.csv`:** los renglones con la misma `regla` y el mismo `caso` forman una prueba. `veces` y `cada` repiten el renglón esa cantidad de veces, cada tantos segundos, y `{n}` en `objeto` pone un número distinto en cada una. `equipo` puede ir vacío. En `espera` va `avisa`, `dudoso` o `no`. En las pruebas, `habitual.example` es un destino vigente, `vencido.example` se dio de baja el mes anterior y cualquier otro no está en la lista.

Los programas aceptan comas o punto y coma. Si un texto lleva comas, ponelo entre comillas dobles.

## Si algo falla

- **«No such file or directory»:** no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«no encuentro semana.db»:** falta `bash preparar.sh 15`.
- **«tiene 5 datos y van 4»:** a ese renglón le sobra una coma, o un texto con comas no está entre comillas.
- **«SQLite no pudo correr la consulta»:** el mensaje dice cerca de qué está el problema.
- **«la regla tiene que devolver las columnas id y salida»:** revisá los nombres del último `SELECT`.
- **`check.sh` dice que falta una alerta:** `casos.csv` lleva las que dan las reglas **como vinieron**. Si ya corregiste una, no agregues la nueva ahí.
- **Rompiste una regla y no sabés volver:** cambiale el nombre a `trabajo/`, armá la semana con el mismo número y copiá el archivo.

## Mantenimiento

`bash probar.sh` resuelve la semana de la práctica con lo publicado en la solución, compara las salidas publicadas en los dos idiomas con las reales y arma una semana de cada clase posible: problema por una cuenta o por el agente, con cada manera de romper una regla. En todas comprueba que la regla rota calle solo lo que tiene que callar, que `check.sh` acepte respuestas válidas escritas de distintas maneras y que rechace las equivocadas.
