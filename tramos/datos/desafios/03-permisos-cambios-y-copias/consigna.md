En un aeroclub alguien cambió de golpe la fecha de revisión de todos los planeadores. Revisás los permisos, reconstruís qué decía cada fecha, reparás la tabla sin perder el trabajo posterior y decidís si una copia sirve.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta: hacé las partes 2 y 4,** que son las de los objetivos 2 y 4. La parte 1 usa la clase 13, y la 3, las clases 6 y 9. Son para profundizar: podés saltearlas. Para la 2 necesitás `datos.sql`, y para la 4, `salidas.txt`.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la documentación de [PostgreSQL](https://www.postgresql.org/docs/17/ddl-priv.html) y de [SQLite](https://www.sqlite.org/lang.html), en inglés. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** Las partes 1 y 4, leyendo salidas guardadas de PostgreSQL. Las partes 2 y 3, en SQLite. No hace falta una máquina virtual.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. Un aeroclub guarda en PostgreSQL sus planeadores, los pilotos y las reservas. La columna `revision` dice qué día le toca al planeador la próxima revisión en el taller: desde ese día no vuela hasta que lo revisen. Si está vacía, tampoco vuela.

| Tabla o vista | Columnas |
| --- | --- |
| `planeadores` | `matricula`, `tipo`, `revision` |
| `pilotos` | `numero`, `nombre`, `celular` |
| `pilotos_publicos` | vista de `pilotos` con `numero` y `nombre` |
| `reservas` | `id`, `dia`, `planeador`, `piloto`, `estado`: `pedida`, el valor por defecto, o `confirmada` |
| `cambios` | el registro: `id`, `cuando`, `rol`, `operacion`, `planeador`, `revision_antes`, `revision_despues` |

Cada vez que alguien agrega, cambia o borra una fila de `planeadores`, un trigger anota en `cambios`. Su función es `SECURITY DEFINER` y guarda `session_user`, como en la clase 15. Un **trigger** es una regla de la base que corre una función sola cada vez que cambia una tabla. Una **vista** es una consulta guardada que se lee como si fuera una tabla.

Esto es lo que necesita cada rol:

- **`jefatura`** es la dueña de todo. Nadie la usa en el trabajo de todos los días.
- **`torre`** es el programa de la oficina, y lo usan tres personas con el mismo rol. Lee, agrega y corrige planeadores y pilotos, y lee la vista. Lee y anota reservas, y corrige cualquiera de sus datos, también el estado. No borra nada.
- **`pizarra`** es la pantalla del hangar. Lee planeadores, reservas y los nombres de los pilotos, por la vista. No cambia nada.
- **`asistente`** es un agente que contesta mensajes. Lee lo mismo que la pizarra y anota reservas diciendo solo el día, el planeador y el piloto. No las confirma, ni al anotarlas ni después, y no cambia planeadores.
- **`cambios`** lo escribe solo el trigger y lo lee solo `jefatura`.

Hoy es **viernes 15 de octubre de 2027**. Todas las noches a las 23 se hace una copia. El jueves notaron que casi todos los planeadores tenían la misma fecha de revisión: 2028-09-01. El taller no dio esa fecha para ninguno.

## Los archivos

- [`salidas.txt`](salidas.txt): los permisos de hoy, cinco intentos y la prueba de la copia del jueves. Son salidas de PostgreSQL 17.
- [`datos.sql`](datos.sql): para SQLite. Trae `planeadores` como está hoy, `cambios` desde el lunes a la noche y lo que dio restaurar las copias del lunes, el martes y el miércoles: `copia_lunes`, `copia_martes` y `copia_miercoles`.
- [`postgres.sql`](postgres.sql): **optativo**. Si tenés la máquina virtual de la clase 13, arma la base para probar tus permisos. Al comienzo dice cómo usarlo y cómo borrarlo.

Para las partes 2 y 3, bajá `datos.sql` a una carpeta nueva, desde acá o desde «Archivos de trabajo», y abrí la terminal ahí:

```sh
sqlite3 aeroclub.db < datos.sql
sqlite3 -box -nullvalue NULL aeroclub.db
```

La segunda orden abre la consola. Si no tenés `sqlite3`, con Python 3.12 o más nuevo `python3 -m sqlite3 aeroclub.db` abre otra: pegá ahí el texto de `datos.sql`. En Windows, donde dice `python3` probá con `py`. En PowerShell, donde `<` no funciona, la primera orden es `sqlite3 aeroclub.db ".read datos.sql"`. Para empezar de nuevo, borrá `aeroclub.db`.

## Qué hay que hacer

**1. Permisos justos.** Con la sección A de `salidas.txt`, compará lo que cada rol tiene con lo que necesita. Entregá:

- cada diferencia, diciendo si sobra o falta, y en qué parte de la salida se ve;
- las órdenes `GRANT` y `REVOKE` para que cada rol quede con lo que necesita, ni más ni menos;
- para cada diferencia, un intento que la muestre: el rol, la instrucción, el código que da hoy y el que tiene que dar después;
- dos intentos que hoy andan y tienen que seguir andando.

Si no podés correrlos, los códigos son predicciones: anotalo así.

**2. Qué decía cada fecha.** Con consultas en SQLite:

- para cada uno de los seis planeadores del cambio masivo, qué fecha tenía justo antes. Compará lo que dice el registro con lo que da la última copia anterior, sumándole los cambios anotados entre esa copia y ese momento;
- hay uno donde no coinciden: cuál es, qué queda probado y qué no;
- qué rol figura en el cambio masivo, qué más lo respalda y qué no se puede afirmar sobre quién lo hizo.

**3. Reparar.** `jefatura` decidió tres reglas:

- una fecha vuelve solo si las dos evidencias de la parte 2 coinciden;
- si no coinciden, va vacía (`NULL`), y el planeador no vuela hasta que lo mire el taller;
- lo que `torre` cambió **después** del cambio masivo queda como está.

Escribí `reparar.sql`, que deja `planeadores` así y termina entero o no cambia nada. Mostrá la tabla antes y después. Decí también qué se perdería, y qué volvería, si la copia del martes reemplazara a la tabla entera.

**4. La copia del jueves.** El jueves la copia se hizo con otra orden, y alguien la probó en una base nueva. Es la sección C de `salidas.txt`. Escribió: «Las tres tablas tienen las mismas filas, los permisos de las tablas están y `psql` terminó con código 0. Con esta copia podemos volver a trabajar». Entregá:

- qué es cierto de lo que escribió;
- todo lo que falta en `prueba`, y dónde se ve;
- dos cosas del trabajo de todos los días que dejarían de andar o de quedar registradas;
- cómo harías la copia y qué comprobarías después de restaurarla.

## Qué entregás

Un solo texto con las cuatro partes, las órdenes, las consultas y sus resultados.<!-- con-niveles  En la versión esencial, solo las partes 2 y 4.-->

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las diferencias, las órdenes, la tabla final y cómo decidir si tus explicaciones alcanzan.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna y dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un permiso:** buscá la letra, el rol y la columna en la sección A de `salidas.txt`.
   - **Una fecha:** buscá la anotación por su `id` y la fila de la copia en tu base.
   - **Tu reparación:** corré `reparar.sql` en una base recién cargada y mirá las siete filas.
   - **Algo que falta en la copia del jueves:** compará las listas de las dos bases en la sección C.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuentan solo los objetivos 2 y 4.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje, sin datos personales.<!-- con-niveles  En la esencial, solo las partes 2 y 4.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede leer mal un permiso, decir que probó algo en PostgreSQL sin tenerlo o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si discute un permiso,** pedile la letra, el rol y la columna de la salida donde está. Buscala vos en la sección A.
- **Si discute una fecha,** pedile el `id` de la anotación y la fila de la copia. Buscalas en tu base.
- **Si dice que tu reparación deja algo mal,** corré tu archivo en una base recién cargada y mirá esa matrícula.
- **Si dice «logrado» en la parte 1,** pedile qué orden tuya arregla cada diferencia.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés leer una línea de los permisos.** Las letras están en la [lectura 3 de la clase 13](../../clases/13-roles-y-permisos/lectura-3.md). Mirá las dos columnas de permisos, no solo la primera.
- **No encontrás todas las diferencias.** Armá la tabla de rol por tabla con lo que necesita, antes de volver a mirar la salida. También puede faltar un permiso.
- **No sabés qué código esperar.** Volvé a la [lectura 2 de la clase 13](../../clases/13-roles-y-permisos/lectura-2.md).
- **Una fecha del registro no está en la copia del martes.** Fijate si hay una anotación entre la copia y el cambio masivo. Volvé a la [lectura 1 de la clase 15](../../clases/15-registros-de-auditoria/lectura-1.md).
- **Ninguna anotación explica la diferencia.** Puede que sea eso lo que hay que decir. Volvé a la [lectura 3 de la clase 15](../../clases/15-registros-de-auditoria/lectura-3.md).
- **En la parte 4 parece que está todo bien.** Leé la única línea con `ERROR` y compará qué hay en cada base. Volvé a la [lectura 2 de la clase 14](../../clases/14-copias-que-se-restauran/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte que estás haciendo.

> **Fuente:** el caso, los datos y las tablas son propios. Las letras de los permisos y el uso de `GRANT` y `REVOKE`, del [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html) de la documentación de PostgreSQL 17, en inglés, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
