# Volver a abrir la tienda (205 min)

La práctica suma 205 minutos en siete partes. Podés cortar al terminar cualquiera: todo queda en `trabajo/`. **El mejor lugar es después de la 3:** son dos mitades, y conviene hacerlas en días distintos.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y, salvo la parte 1, sin internet.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior, que ya trae SQLite. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Todo es ficticio.** La Radio Comunitaria Totoral vende remeras y discos. Marta Quiroga dirige, Iván Sosa se ocupa de los sistemas y Lucía Ferreyra atiende al público. Omar ayuda con las ventas.

El 17 de agosto de 2027, Lucía ve una taza a 600 pesos. Vale 6.000. A las 13:05 UTC, Iván aísla `tienda`, el equipo donde corre la venta. Después copia su disco y lo apaga. **Vos seguís desde ahí, el 18.** Marta quiere abrir el 19 a las 12:00 UTC.

- Quien entró usó una clave de SSH que abría `root`. Está en la línea de tiempo.
- Las credenciales expuestas ya se cambiaron, menos una: la de la entrada.
- `archivo`, otro equipo de la radio, busca una copia de la base cada mañana y guarda cada operación en el momento. **Desde `tienda` no se puede cambiar lo que ya está en `archivo`.** Una copia nueva sale de `tienda`: si la base ya estaba alterada, la copia también.

Los archivos de la práctica son carpetas y textos. **Nada se instala ni se ejecuta:** ni los scripts, ni las tareas. Las claves son textos de ejemplo.

## 1. Tres textos (25 min)

1. En [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.dealing-with-compromised-machine.html), en español, leé el §14.7.4. El segundo párrafo está en inglés.
2. En la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, en inglés, leé RS.MI-02 en la página 33, y RC.RP-03 a RC.RP-06 en la 34. El número está al pie de cada página.
3. En la [SP 800-184](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-184.pdf) del NIST, en inglés, leé el §2.3.4, en las páginas 10 y 11.
4. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según el manual, ¿desde qué copias **no** hay que reinstalar?
   - ¿Qué dos cosas nombra RS.MI-02 que puede haber que eliminar?
   - ¿Qué se revisa según RC.RP-03, y qué según RC.RP-05? ¿Cuándo?
   - Según el §2.3.4, ¿qué dos cosas conviene saber antes de empezar a recuperar? ¿Hace falta conocer la causa completa?

Si una página no abre, seguí con las otras y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Dos árboles (35 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/08-erradicar-y-recuperar
   python3 equipo.py preparar
   ```

   `preparar` crea `trabajo/`. `referencia/` es la configuración de `tienda` que Iván guardó afuera en marzo. `sospechoso/` es la misma parte, sacada de la copia del disco. En `caso/` están los textos.
2. Leé `trabajo/caso/linea-de-tiempo.csv` y `trabajo/caso/credenciales.csv`. Vienen resueltos. Anotá con qué clave entraron y cómo termina.
3. Buscá lo que cambió desde el 1 de agosto, y guardá la lista para después:

   ```sh
   find trabajo/sospechoso -type f -newermt 2027-08-01
   ```

   `-type f` deja solo archivos, y `-newermt`, los que tienen una fecha de contenido posterior a esa.
4. Compará los dos árboles, primero por archivo y después renglón por renglón:

   ```sh
   LC_ALL=C diff -rq trabajo/referencia trabajo/sospechoso
   LC_ALL=C diff -ruN trabajo/referencia trabajo/sospechoso
   ```
5. Abrí `trabajo/caso/trabajos.csv`, la lista de lo que alguien pidió. Completá `trabajo/cambios.csv` con un editor de texto, **un renglón por cambio, no por archivo**:
   - `archivo`: su camino en el equipo, como `/etc/hostname`;
   - `que_cambio`;
   - `trabajo`: su código, como `T-31`, o `nadie`;
   - `por_que`.

   Si un texto lleva una coma, va entre comillas dobles.

   Entre los cambios que anotaste con «nadie», ¿cuál está en un archivo que no salió en la lista del paso 3?
6. **Predecí** cuántos archivos te va a marcar, y comprobá:

   ```sh
   python3 revisar.py cambios
   ```

7. Recién ahora abrí `trabajo/caso/fechas.csv`, con las fechas del disco. Buscá ese archivo, el que no salió en la lista del paso 3, y explicá en papel qué dice cada una de sus dos fechas.

**Para retomar:** guardá `trabajo/`.

## 3. Sacar, cerrar y decidir (40 min)

1. Leé `trabajo/caso/alcance.txt`. En `trabajo/informe.txt`, completá `no_se_miro:` y `radio:`. `radio` empieza con una de estas dos palabras, **limpiar** o **reinstalar**, y sigue con el motivo.
2. Completá `club:` de la misma manera, con este caso.

   **Caso ficticio.** En un club de ajedrez, alguien usó la cuenta `torneos` de la computadora `salon`. Esa cuenta escribe solo en su carpeta y en `/srv/torneos`, y no puede usar `sudo`. Los registros se guardan en otro equipo y no muestran que haya conseguido más permisos. Las dos carpetas y sus tareas programadas se compararon enteras con la copia del día anterior: había una clave agregada, y ya se sacó. Los programas del sistema también se compararon, con hashes guardados afuera (un hash es un resumen corto de un archivo: si el archivo cambia, el hash cambia), y no hay diferencias. La contraseña se cambió, las sesiones se cerraron y el equipo está al día.
3. Iván va a instalar Debian 13 en `tienda`, y encima va a poner lo que dejes en `reparado/`. Antes, probá cada regreso sobre lo que había. **Predecí** cuántos de los cinco van a abrir:

   ```sh
   python3 equipo.py regresos sospechoso
   ```

   El programa lee los archivos y dice qué permitirían. No se conecta a nada.
4. Armá `reparado/` desde la referencia, y pasale con un editor cada cambio que un trabajo explica. **Por ahora no toques la clave de la entrada.**

   ```sh
   cp -Rp trabajo/referencia trabajo/reparado
   ```

   `cp -Rp` copia una carpeta entera con sus fechas. Las carpetas `.ssh` empiezan con punto: `ls -A` las muestra. Un archivo que un trabajo agregó se puede copiar entero de `sospechoso/` solo si ese trabajo lo explica **todo**.
5. **Predecí** qué va a salir ahora, y correlo:

   ```sh
   python3 equipo.py regresos reparado
   ```

   Ninguna de las cuatro cosas que dejaron está ahí. ¿Se puede volver igual?
6. Cerrá la entrada en `reparado/` sin sacarle el acceso a Iván, y probá de nuevo. Completá `entrada:` en el informe: con qué clave entraron, qué abría y cómo quedó cerrada.
7. Comprobá todo lo de la primera mitad:

   ```sh
   python3 revisar.py primera
   ```

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Cuatro copias (25 min)

1. En `trabajo/copias/` hay cuatro, de las 06:00 UTC del 14, el 15, el 16 y el 17 de agosto. Antes de mirar, escribí cuál usarías y por qué.
2. Miralas de a una, desde la más vieja:

   ```sh
   python3 base.py ver copia-14
   ```

   El programa la abre solo para leer. Muestra qué contesta `integrity_check`, el precio de cada producto y cuántas ventas hay.
3. Por cada copia, compará los precios con `trabajo/caso/lista-de-precios.csv`, impresa el 10 de agosto, y con `trabajo/caso/operaciones.csv`, el registro que guardó `archivo`. Empieza el 13. En `tipo`, `precio` es un cambio de precio, y `alta`, un producto nuevo.
4. Completá `trabajo/copias.csv`:
   - `abre` y `sirve`: `si` o `no`;
   - `integridad`: lo que contestó `integrity_check`;
   - `dato_alterado`: qué dato no explica ninguna operación legítima, si lo hay, y su valor. Si no se puede ver, escribí eso.
5. Escribí en papel cuál es el **primer dato alterado** y entre qué dos horas cambió. ¿Se puede saber la hora exacta?
6. **Predecí** y comprobá:

   ```sh
   python3 revisar.py copias
   ```

**Para retomar:** guardá `trabajo/`.

## 5. Una base nueva (35 min)

1. Abrí `trabajo/caso/confirmaciones.csv`: lo que Iván averiguó de cada operación.
2. Completá `trabajo/decisiones.csv`, con las catorce del registro. En `decision` va `cargar`, `no-cargar`, `ya-esta` o `dudosa`, como en la tercera lectura. En `por_que`, el motivo. La dudosa no se carga todavía.
3. **Predecí** cuántas ventas va a tener la base nueva y cuánto van a sumar. Hacé la cuenta en papel: partí del total de la copia que elegiste.
4. Restaurá, con el nombre de tu copia en lugar de `copia-NN`:

   ```sh
   python3 base.py restaurar copia-NN
   ```

   El programa copia la base entera a `trabajo/nueva.db` y carga, en orden, lo que marcaste `cargar`. Podés corregir y volver a correrlo: siempre empieza de la copia.
5. Compará el resultado con tu cuenta. Compará también con `copia-17`: ¿la misma cantidad de ventas quiere decir que son las mismas?
6. Comprobá:

   ```sh
   python3 revisar.py base
   ```

7. Contestá en papel: la 108 se cobró a 600 cada taza. ¿Por qué se carga con ese precio, si el correcto es 6.000? ¿Qué habría que hablar con esa persona?

**Para retomar:** guardá `trabajo/`.

## 6. Antes de abrir (25 min)

1. En `trabajo/informe.txt`, completá:
   - `dudosa:` qué operación, por su número, y qué falta para resolverla;
   - `para_abrir:` al menos tres condiciones que se puedan probar, separadas con punto y coma;
   - `vuelvo_atras_si:` qué señal, quién decide y qué se hace;
   - `se_vigila_hasta:` una fecha con hora, como `2027-08-20T12:00Z`, y qué tiene que haber corrido antes. Fijate cuándo corre cada tarea de `reparado/etc/cron.d/`: los dos primeros números son el minuto y la hora, en UTC, y el quinto, el día de la semana, donde 1 es lunes.
2. En `trabajo/bitacora.csv`, la lista de lo que se supo, se decidió y se hizo, anotá cuatro entradas del 18 de agosto, con las horas en UTC:
   - una `decision` de Marta, que lo autoriza: reinstalar `tienda`, con su motivo;
   - una `accion`: sacar la clave de la entrada, nombrada por cómo termina, con su evidencia;
   - una `decision` o `accion`: la copia elegida, por su nombre, y por qué;
   - una `pregunta`: la operación dudosa, por su número.

   Las columnas son `numero`, `hora_hecho` (cuándo pasó), `hora_anotado` (cuándo se escribió), `quien`, `tipo`, `que`, `motivo`, `evidencia` (dónde se puede comprobar) y `corrige` (el número de la entrada que corrige, si hay). Una hora va así: `2027-08-18T14:00:00Z`.
3. Comprobá todo:

   ```sh
   python3 revisar.py
   ```

   El programa busca caminos, claves, números y fechas. No lee si tus motivos son buenos: eso lo comparás con la solución.

**Para retomar:** guardá `trabajo/`.

## 7. La biblioteca de herramientas (20 min)

En papel y **sin ayuda**. Caso ficticio.

Una biblioteca presta herramientas y cobra un depósito. El 3 de septiembre de 2027, a las 21:15 UTC, alguien entró a la computadora `prestamos` con la contraseña de la cuenta `mostrador`, que puede usar `sudo` para todo. Se dieron cuenta el 6 a las 9:00 y la aislaron. Nadie cambió todavía esa contraseña.

- **La referencia** se guardó afuera el 4 de septiembre a las 8:00. `diff` contra lo que hay ahora muestra una sola diferencia: la tarea `/etc/cron.d/inventario`, nueva.
- **La lista de trabajos** dice: «5 de septiembre: agregar la tarea `inventario`».
- `/root/.ssh/authorized_keys` es igual en los dos lados. Tiene dos claves: la de Carla, que administra, y una que dice `soporte@remoto`. Nadie sabe de quién es.
- **El registro de operaciones y las copias** están en otro equipo, y desde `prestamos` no se pueden cambiar. Las copias son de las 5:00:

| Copia | `integrity_check` | Depósito del taladro |
| --- | --- | --- |
| 3 de septiembre | `ok` | 5.000 |
| 4 | `ok` | 500 |
| 5 | No abre | |
| 6 | `ok` | 500 |

| Operación | Hora | Qué | Qué se sabe |
| --- | --- | --- | --- |
| 200 | 2 de septiembre, 18:00 | Préstamo de una escalera | Ficha firmada |
| 201 | 3 de septiembre, 10:00 | Préstamo de una lijadora | Ficha firmada |
| 202 | 3 de septiembre, 21:40 | Devolución de una amoladora | Sin firma. Nadie miró todavía si está en el estante |
| 203 | 5 de septiembre, 11:00 | Préstamo de una sierra | Ficha firmada |

Ninguna operación cambia el depósito del taladro.

1. Alguien dice: «La única diferencia está explicada: no dejaron nada». ¿Qué le contestás?
2. ¿Limpiar o reinstalar? ¿Qué no se pudo revisar?
3. ¿Desde qué copia restaurás? ¿Qué decís de la del 5 y de la del 6?
4. ¿Qué hacés con cada una de las cuatro operaciones?
5. Si reinstalan, restauran y abren, ¿por dónde se puede volver a entrar igual?
6. Escribí dos condiciones para abrir, una señal para volver atrás y hasta cuándo vigilarías.

**Para retomar:** guardá las seis respuestas antes de abrir la solución.
