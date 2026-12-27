# Dos permisos, dos tablas

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. En la parte 7, **sin ayuda**. Es gratis, y no hace falta una cuenta de nube. Internet se usa para descargar el laboratorio y para la parte 2.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Caso ficticio. La **Red de Bibliotecas Populares Calafate** tiene sus archivos en la nube. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. Dos programas entran solos al almacenamiento, cada uno con su identidad: «copias», que guarda las copias de seguridad, y «asistente-consultas», un agente que usa un modelo de IA para contestar preguntas del público. Todo está en archivos inventados, en tu computadora. Ningún programa se conecta con nadie.

## 1. Mirar lo que hay (20 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/nube/labs/03-achicar-un-permiso/inicial` a un lugar tuyo y llamala `permisos`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `permisos`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `copias-anterior.json` y `asistente-anterior.json` | Las dos políticas de hoy. No se tocan |
| `registro.json` | Treinta días de pedidos de «copias» |
| `copias-por-conteo.json` | Una propuesta armada solo con el registro. Se prueba en la parte 5 |
| `tabla-copias.json` y `copias.json` | Tu tabla, con dos filas de ejemplo, y tu política, vacía |
| `tabla-asistente.json` y `asistente.json` | Lo mismo para el agente, vacías |
| `evaluador.py`, `tabla.py` y `resumen.py` | Los programas. No se tocan |

`evaluador.py` decide si una política permite un pedido. Lee una parte del formato de AWS: `Effect`, `Action`, `Resource` con `*` y `?`, y tres condiciones (`StringEquals`, `StringLike` y `StringNotEquals`). Ante cualquier otra cosa contesta «no lo puedo evaluar», que no es ni sí ni no. Es para estudiar: no reemplaza al del proveedor.

El almacenamiento tiene dos depósitos:

| Depósito | Qué hay |
| --- | --- |
| `red-calafate-interno` | `copias/`, las copias de la base de datos. `copias-documentos/`, los documentos de identidad escaneados de quienes se asocian. `prestamos/`, qué se llevó cada persona |
| `red-calafate-catalogo` | `publicado/`, lo que se muestra en la página. `publicado-pruebas/`, fichas sin revisar |

5. Abrí `copias-anterior.json` con un editor de texto. Decí con tus palabras qué permite.
6. Abrí `tabla-copias.json`. Cada fila es un pedido: qué es, la acción, el recurso, qué esperás y por qué. La fila de la lista, que vas a escribir vos, lleva además `datos`.
7. Predecí qué da cada fila con la política de hoy. Después corré `tabla.py`, que recibe una política y una tabla:

   ```sh
   python3 tabla.py copias-anterior.json tabla-copias.json
   ```

   Cada renglón empieza con `bien` o `FALLA`, y termina con la regla que decidió. «No hay permiso» quiere decir que ninguna regla lo permite. «Está prohibido», que una regla `Deny` lo alcanza. En la tabla, los dos cuentan como `rechazado`.

**Para retomar:** la carpeta `permisos` y tu lectura de la política.

## 2. Dos lecturas cortas (15 min)

Están en inglés. Si no leés inglés, podés usar un traductor.

**[Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html).** Leé «Apply least-privilege permissions».

1. ¿Qué tres cosas define una política de este tipo? Buscá la frase con *actions*, *resources* y *conditions*.
2. ¿Dice que está mal empezar con permisos amplios? ¿Qué pide después?

**[Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html).** Leé «Using wildcards in resource ARNs».

3. ¿Qué hace el asterisco cuando encuentra una barra?
4. En la lista de los que **no** coinciden está `1-test/object.jpg`. ¿Qué le falta?

**Si una no abre**, seguí con las lecturas de la clase, que explican lo mismo, y anotá cuál faltó.

**Para retomar:** tus cuatro respuestas.

## 3. La tabla, antes que la política (30 min)

Esta es la ficha de «copias». Describe **toda** su tarea:

> - **C1.** Cada noche guarda la copia de la base: un archivo nuevo en `red-calafate-interno`, llamado `copias/base-AAAA-MM-DD.dump`, con la fecha de esa noche.
> - **C2.** Enseguida pide la lista de lo que empieza con `copias/`, para confirmar que quedó. Siempre usa ese prefijo.
> - **C3.** Si la base se daña, el mismo programa baja la copia que Nahuel elija, de cualquier fecha que haya, y la restaura. Usa la identidad de «copias». La última vez fue en agosto.
> - **C4.** No borra. A los 90 días, una regla del propio almacenamiento borra las copias viejas, sin usar el permiso de «copias».
> - **C5.** No hace nada más en el almacenamiento. Para leer la base usa otro permiso, que no está en esta práctica.
>
> **Cambios.** El 12 de noviembre de 2026, la versión 1.4 borró por error la copia de la noche anterior. El 13 se instaló la 1.5, que no borra.

1. Mirá qué usó «copias» en noviembre. `resumen.py` cuenta los pedidos del registro:

   ```sh
   python3 resumen.py registro.json
   ```

2. Compará el resumen con la ficha. Hay **dos diferencias**, una en cada sentido. Para cada una escribí qué decidís, **qué línea de la ficha la decide** y qué habrías decidido mirando solo el conteo.
3. Completá `tabla-copias.json`. Copiá una fila, pegala y cambiale los valores. Las filas van separadas por comas, sin coma después de la última. Necesitás:
   - una fila `permitido` por cada cosa que la ficha pide hacer;
   - filas `rechazado` que cubran esto: otra acción sobre una copia; leer o guardar en otra carpeta y en otro depósito; el vecino que empieza igual; y la lista pedida sin prefijo o con otro.

   En `espero` va `permitido` o `rechazado`. En `porque` va la línea de la ficha. Un pedido nombra **un** archivo: acá no hay comodines.

   El pedido de la lista va sobre el depósito y lleva el prefijo en `datos`. Esta fila ya está completa:

   ```json
   {
     "pedido": "listar las copias",
     "accion": "s3:ListBucket",
     "recurso": "arn:aws:s3:::red-calafate-interno",
     "datos": { "s3:prefix": "copias/" },
     "espero": "permitido",
     "porque": "C2"
   }
   ```

   Para pedir la lista **sin** prefijo, sacá la línea `datos`.
4. Hay algo que esta tabla no puede separar: guardar una copia nueva y guardar arriba de una que ya existe son la misma acción. Anotalo como algo que queda abierto.

**Todavía no escribas la política.** Si la escribís primero, la tabla va a describir lo que hiciste y no lo que hace falta.

**Para retomar:** la tabla y tus dos decisiones.

## 4. La política nueva (30 min)

1. Escribí `copias.json`. Las reglas van adentro de `Statement`, entre los corchetes, separadas por comas. Requisitos:
   - en cada `Allow`, las acciones van con nombre, sin comodines;
   - los recursos llevan el prefijo que corresponde;
   - la lista se recorta con una condición.

   Una regla puede tener varias acciones: `"Action": ["s3:…", "s3:…"]`. Si una condición sirve para una sola acción, esa acción va en su propia regla. Las reglas no llevan `Principal`, el campo que dice de quién es el permiso: la política ya está puesta sobre la identidad.
2. Antes de correr, escribí qué regla va a decidir cada fila de tu tabla.
3. Corré tu tabla con tu política:

   ```sh
   python3 tabla.py copias.json tabla-copias.json
   ```

   Si una fila falla, decidí primero **cuál está mal, la fila o la política**, con la ficha a la vista. No cambies la fila para que dé bien.
4. **El verificador.** Prueba tu política con pedidos que no están en tu tabla, y tu tabla con políticas mal hechas. Desde tu carpeta `permisos`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/nube/labs/03-achicar-un-permiso/check.sh . copias
   ```

   El punto es la carpeta donde estás. Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\nube\labs\03-achicar-un-permiso\comprobar.py . copias`. Los renglones que empiezan con «se da cuenta de» hablan de tu tabla. Si falla uno, anotá qué fila falta y agregala.

   Si no te sale, el README del laboratorio tiene «Si algo falla». Si seguís sin poder, abrí la solución de esta parte, copiá la política y explicá con tus palabras cada línea. Lo que sigue la necesita andando.

**Para retomar:** `copias.json`, tu tabla y la salida. **Es el mejor lugar para cortar.**

## 5. Romperla a propósito (30 min)

1. Alguien armó `copias-por-conteo.json` solo con lo que figura en el registro. Predecí qué filas de tu tabla van a fallar. Después corré:

   ```sh
   python3 tabla.py copias-por-conteo.json tabla-copias.json
   ```

   ¿Alguna de las fallas se notaría esa misma noche? ¿Y el día que se dañe la base?
2. Ahora abrí tu política. Trabajá en una copia, `abierta.json`, y hacé **un solo cambio** por vez:

   ```sh
   cp copias.json abierta.json
   ```

   `cp` copia el primer archivo con el nombre del segundo. En Windows es `copy`. Antes de cada cambio, anotá qué filas van a fallar. Después corré `tabla.py`, y volvé a copiar `copias.json` para el siguiente:

   ```sh
   python3 tabla.py abierta.json tabla-copias.json
   ```

   | Cambio | Dónde |
   | --- | --- |
   | **a.** La acción pasa a ser `"s3:*"` | En la regla que permite guardar y bajar |
   | **b.** El recurso pasa a ser `"arn:aws:s3:::*"` | En la misma regla |
   | **c.** El recurso termina en `copias*`, sin la barra | En la misma regla |
   | **d.** Se saca `Condition`, con la coma que quede antes | En la regla de la lista |

   Si guardar y bajar te quedaron en dos reglas, hacé el cambio en las dos.
3. Corré tu tabla con `copias-anterior.json`, el comodín de siempre, como en la parte 1. ¿Cuántas filas fallan? ¿De qué lado están todas?
4. ¿Hay una fila que sea la única en notar una abertura? Escribí qué pasaría si alguien la borra porque «es parecida a otra».
5. Escribí qué muestra que tu tabla falle con cada abertura, y qué **no** muestra.

**Para retomar:** la lista de aberturas, con lo previsto y lo obtenido.

## 6. El agente que contesta consultas (25 min)

Ahora con menos ayuda. La ficha de «asistente-consultas»:

> - **A1.** Para contestar, lee los archivos de `publicado/`, en `red-calafate-catalogo`. Hoy son `libros.json` y `horarios.json`. Cuando una biblioteca abra un taller se va a sumar otro.
> - **A2.** El programa le pasa el nombre de cada archivo. No pide listas.
> - **A3.** No hace nada más en el almacenamiento: no escribe, no borra y no lee ninguna otra carpeta. Los préstamos dicen qué lee cada persona, y no son para contestar consultas.

Su política de hoy es `asistente-anterior.json`. Quien la puso dijo: «Es solo lectura, así que no puede hacer daño».

1. Contestá esa frase en dos renglones, con un archivo concreto.
2. Escribí `tabla-asistente.json`, primero, y `asistente.json`, después. La tabla necesita los dos lados. Pensá qué fila nota cada una de las aberturas de la parte 5 que se aplican acá.
3. Anotá si esta política lleva una condición, y por qué.
4. Corré la tabla con la política anterior y con la nueva. Después, el verificador completo:

   ```sh
   sh RUTA/tramos/nube/labs/03-achicar-un-permiso/check.sh .
   ```

   Tiene que terminar en «Todo bien.». No revisa tus explicaciones ni tus predicciones. Tampoco prueba todos los pedidos posibles: como tu tabla, habla de los que tiene.

**Para retomar:** los cuatro archivos y la salida.

## 7. La radio (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una radio comunitaria tiene el depósito `radio-audios`. El programa «archivo-diario» puede hacer cualquier cosa ahí. Su ficha describe toda la tarea:

> - **R1.** Cada noche guarda el programa del día en `programas/`, con la fecha como nombre.
> - **R2.** En la primera semana de enero baja los programas del año que terminó, arma un resumen y lo guarda en `resumenes/`.
> - **R3.** No pide listas, porque arma los nombres con la fecha. No borra.
> - **R4.** Hasta marzo mandaba un boletín, y para eso leía `socios/correos.csv`. El boletín no sale más. La versión que corre hoy todavía lee ese archivo al empezar, y no usa lo que lee. Si no lo puede leer, lo anota y sigue.

El registro de octubre tiene 62 pedidos: 31 veces guardó en `programas/`, y 31 veces leyó `socios/correos.csv`.

Alguien propone: «Dejemos las dos cosas que hace todas las noches. Lo demás no lo tocó en un mes, así que no lo va a extrañar».

Decidí y entregá, en no más de una página:

- qué está bien y qué está mal en la propuesta, con la línea de la ficha que lo muestra;
- la tabla, con al menos tres filas permitidas y cuatro rechazadas;
- la política, en JSON o con cada regla escrita en palabras: acción, recurso y condición si hace falta;
- una abertura que alguien podría hacer apurado, y qué fila la nota;
- cómo comprobarías antes de enero que el cambio no corta nada, y qué no queda probado.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las dos lecturas de la parte 2 son de Amazon Web Services, solo enlace. El formato de las políticas es el de AWS, explicado con palabras propias. El laboratorio, los registros y los casos son propios e inventados.
