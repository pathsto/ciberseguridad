# Dibujar, recorrer y cortar (165 min)

La práctica suma 165 minutos en siete partes. Son dos mitades: encontrar los caminos (partes 1 a 4), y cortarlos (5 a 7). **Se puede cortar después de la 4 y seguir otro día.** Todo queda en `trabajo/`.

**Ayuda permitida: documentación** en las partes 1, 3, 5 y 6: las lecturas, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 2, 4 y 7, **sin ayuda**: tus notas, la tabla de los cinco pasos, esta consigna y los archivos. Todo es gratis y sin cuenta. Solo la parte 1 y la descarga usan internet.

Necesitás Python 3.9 o posterior. **Si un paso falla, no sigas con el siguiente:** anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos son ficticios** y todo pasa en archivos. No pruebes nada de esto en una cuenta real: ni siquiera en la tuya de trabajo, sin autorización escrita.

## 1. Dos páginas (20 min)

Están en inglés.

1. En [la guía de Google sobre cuentas de servicio](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), buscá «Protect against privilege-escalation threats». Leé hasta el final de la primera recomendación, «Avoid letting users authenticate as service accounts that are more privileged than the users themselves». Una cuenta de servicio es la identidad de un programa.
   - ¿Qué tres maneras de escalar nombra? ¿A cuál de los cinco pasos se parece cada una?
   - ¿En qué caso dice que está bien dejar que alguien use una cuenta con más permisos?
   - ¿Qué preguntas hay que hacerse antes de dar uno de esos permisos?
2. En [la de AWS sobre pasar un rol](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html), leé desde el comienzo hasta antes de «Example 1».
   - ¿Qué puede pasar si Alice pasa un rol con más permisos que los suyos?
   - ¿Con qué dos partes de una línea se limita qué rol se pasa y a qué servicio?

Copiá la frase corta en la que te apoyás. Si una página no abre, seguí con la otra y las lecturas, y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. El dibujo (30 min)

La **Red de Bibliotecas Populares Calafate**, inventada, guarda archivos en AWS. En `red-calafate-planillas` están los préstamos: qué lee cada persona. Celia Brizuela, que coordina, quiere saber quién puede llegar a ellos. Nahuel Ortiz, que se ocupa de los sistemas, revisó los permisos uno por uno y encontró tres identidades que los leen: la suya, la de Celia y la del programa de copias. Dice que nadie más puede.

Esto es lo que cada identidad tiene que hacer:

| Identidad | Tarea |
| --- | --- |
| `user/celia` | Leer y guardar las planillas de préstamos |
| `user/nahuel` | Administrar la cuenta: crear identidades y cambiar cualquier permiso |
| `user/marga` | Marga Luna renueva la clave de `carteleria`: crea la nueva y borra la vieja |
| `user/teo` | Teo Rivas mantiene el sitio: mira qué máquinas hay y, tomando `mantenimiento`, lee y cambia los permisos de `catalogo-web` |
| `user/carteleria` | Es un programa, en las pantallas de las bibliotecas. Lee la cartelera |
| `role/publicar-sitio` | Publica el sitio: guarda los archivos y crea una máquina nueva con el rol `catalogo-web` |
| `role/catalogo-web` | El sitio. Lee el catálogo |
| `role/copias` | La copia nocturna: lee las planillas y el catálogo, y guarda la copia |
| `role/asistente-consultas` | Un agente que contesta consultas. Lee las fichas publicadas |
| `role/mantenimiento` | Solo se usa tomándolo |

Los depósitos no tienen política propia, y estas son todas las identidades de la cuenta.

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/09-permiso-que-da-permisos
   python3 caminos.py preparar
   python3 caminos.py lineas red
   ```

   `preparar` crea `trabajo/`. `lineas` muestra cada identidad con sus líneas, en corto; enteras están en `red/nube.json`. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. **En papel**, escribí las diez identidades y dibujá las flechas de los cinco pasos, con el nombre del paso arriba. Buscá identidad por identidad: ¿qué línea suya, o qué confianza, le permite actuar como otra? De `user/nahuel` dibujá una sola, a «cualquier permiso»: administra todo.
3. Pasá el dibujo a `trabajo/dibujo.csv`, una fila por flecha:

   | Columna | Qué va |
   | --- | --- |
   | `desde`, `hacia` | Las identidades, como `user/teo`. En **escribir**, `hacia` lleva `cualquier permiso` |
   | `paso` | `tomar`, `abrir`, `clave`, `maquina` o `escribir` |
   | `lineas` | El `Sid` que lo permite, que es el nombre de la línea. En **tomar** es el de la confianza. En **maquina** van dos, los de quien la crea, separados con un espacio: `LineaUno LineaDos` |

   **Escribir** va solo si la identidad puede cambiar sus propios permisos. La de Nahuel no hace falta pasarla.
4. **Antes de revisar**, mirá el dibujo y completá `trabajo/llega.csv`: para cada identidad, ¿llega a los préstamos? En `llega` va `directo`, `por pasos` o `no`. Si es por pasos, en `camino` van las identidades en orden, como `user/a > role/b`. `mantenimiento` no está en la lista porque nadie empieza ahí.
5. Recién entonces:

   ```sh
   python3 revisar.py dibujo
   ```

   Dice qué fila no va y cuántas flechas faltan. Corregí volviendo a las líneas. No cambies `llega.csv`.

**Para retomar:** guardá el dibujo y `trabajo/`.

## 3. El recorrido (40 min)

Diez identidades entran en una hoja. Una cuenta puede tener cientos, y ahí se recorre con un programa. Abrí `trabajo/recorrido.py`. Tiene tres huecos: cada uno dice `raise NotImplementedError`, y ese renglón se reemplaza por tu código.

| Hueco | Función | Qué tiene que hacer |
| --- | --- | --- |
| 1 | `puede_maquina(nube, quien, rol)` | Devolver `True` si se cumplen las tres cosas del paso **maquina**, y `False` si falta alguna |
| 2 | `recorrer(nube, inicio)` | Adentro del `for`: si `hacia` no está en `caminos`, guardar sus pasos y sumarla a `pendientes` |
| 3 | `camino_a(nube, inicio, accion, recurso)` | Mirar cada identidad alcanzada. Si una puede hacer ese pedido, devolver sus pasos. Si ninguna puede, dejar que siga hasta el `return` que ya está |

Las piezas que vas a usar ya vienen importadas:

- `permitido(nube, quien, accion, recurso, datos)` dice si los permisos de una identidad aceptan un pedido. Es el evaluador de políticas. `datos` es opcional: un diccionario con lo que mira una condición. Para pasar un rol a EC2 es `{"iam:PassedToService": EC2}`.
- `confia_en(nube, rol, EC2)` dice si la confianza de ese rol nombra al servicio de máquinas.
- `arn(rol)` da el nombre completo de una identidad, que es lo que va en `recurso`. Para crear una máquina, el recurso es `MAQUINA`.
- `pasos_desde(nube, actual)` ya está hecha: da los pasos que salen de una identidad.
- `caminos` es un diccionario. La clave es la identidad alcanzada, y el valor, la lista de pasos hasta ella. Cada paso es `(desde, paso, hacia)`. Los de `hacia` son los de `actual` más uno.

Completá de a uno y comprobá. Con alguno sin completar, avisa cuál falta:

```sh
python3 revisar.py programa
```

Lo prueba con diecinueve nubes chicas. Si una falla te frena más de 15 minutos, escribí en castellano qué hace falta en ese hueco, y volvé al código.

Después, rompelo a propósito: en `puede_maquina`, sacá la confianza. **Predecí** qué flechas de más van a aparecer desde `role/publicar-sitio`, y corré `python3 caminos.py ver red role/publicar-sitio`. Dejalo como estaba.

**Para retomar:** guardá `trabajo/`.

## 4. Tres caminos (10 min)

```sh
python3 caminos.py tabla red
python3 revisar.py llega
```

1. Compará la tabla con lo que previste. Donde difiera, dejá tu predicción y escribí en `explicacion` qué no viste.
2. Hay **tres** identidades que llegan por pasos y que la revisión de Nahuel no encontró. Para cada una, escribí el camino en una oración, sin nombrar el programa: qué puede hacer, qué consigue con eso y dónde termina.
3. Uno sale del programa que publica el sitio. ¿Qué permiso tiene sobre los préstamos? ¿Por qué revisar permisos de a uno no lo encuentra?
4. Corré `python3 caminos.py ver red user/marga`. ¿Cuántas identidades alcanza? ¿Por qué son tantas?

**Para retomar:** guardá las respuestas. **Podés cortar acá.**

## 5. Cortar (35 min)

Se corrige en `trabajo/nube.json`, que empezó como copia de `red/nube.json`. La nube corregida tiene que cumplir cuatro cosas:

- las tareas de la tabla de la parte 2 siguen andando;
- con los cinco pasos, nadie llega a los préstamos salvo Celia, Nahuel y `copias`;
- sigue así si mañana se suma otra identidad que los lee: nombrá lo que cada una puede, en vez de prohibir lo que no;
- el cambio es chico: solo lo que hace falta para eso. Esta la mirás vos; las otras tres las revisa el laboratorio.

1. **Primero, un intento que parece bueno.** En los permisos de `role/publicar-sitio`, sumá al final esta línea. Acordate de la coma después de la llave anterior:

   ```json
   {
     "Sid": "PrestamosNo",
     "Effect": "Deny",
     "Action": "s3:*",
     "Resource": "arn:aws:s3:::red-calafate-planillas/*"
   }
   ```

   **Predecí** qué va a decir la tabla, y corré `python3 caminos.py tabla trabajo`. Explicá en una oración lo que pasó. Después sacá la línea.
2. Para cada camino, escribí **antes de tocar nada**: qué línea da más que lo que pide la tarea, cómo queda, y qué flechas van a quedar.
3. Hacé **un** cambio. Corré `python3 caminos.py tabla trabajo` y mirá que se haya cortado ese y no otro. Seguí con el siguiente.
4. Cuando estén los tres:

   ```sh
   python3 revisar.py corte
   ```

   Vuelve a correr el recorrido, las trece tareas y una prueba con dos identidades nuevas. Si una tarea dejó de andar, el corte fue de más.
5. Hacé el dibujo de después, en papel, y comparalo:

   ```sh
   python3 caminos.py flechas trabajo
   ```

   Quedan flechas. Para cada una, escribí por qué puede quedar.
6. Teo ya no llega a los préstamos. Sigue pudiendo cambiar los permisos del sitio. Escribí qué podría salir mal con eso, aunque el recorrido diga que no.

Hay más de una manera de cortar. Si la tuya pasa la revisión y es distinta de la solución, vale: escribí qué deja cada una.

**Para retomar:** guardá `trabajo/` y los dos dibujos.

## 6. Quien llega a todo (15 min)

En papel. Después de los cortes, `user/nahuel` sigue llegando a todo. Es su trabajo, y es la única persona que lo hace.

1. ¿Por qué no se corta?
2. Elegí **tres** cosas para pedir a cambio. Para cada una: qué riesgo achica, qué **no** resuelve y quién se ocupa. Tiene que haber al menos una que dificulte usar la cuenta y una que permita enterarse.
3. Antes de tus cortes, ¿quién más podía administrar la cuenta sin que nadie lo hubiera decidido? ¿De qué habría servido el segundo factor de Nahuel contra ese camino?
4. Escribí la nota para Celia, en cinco renglones como mucho: qué se encontró, qué se cambió, quién sigue llegando y qué no miraste. No digas que nadie entró: los permisos no lo muestran.

**Para retomar:** guardá tu página.

## 7. El parque (15 min)

**Sin ayuda.** Caso ficticio. Un parque de diversiones guarda los informes de accidentes, con nombres y diagnósticos. Pablo Rey los escribe y los lee. Los depósitos no tienen política propia. Nadie te dice nada más, ni cuántos caminos hay.

```sh
python3 caminos.py lineas parque
```

1. Con papel, decidí a quién le llegan esos informes entre estas cinco: `user/pablo`, `user/olivia`, `user/ramon`, `role/asistente-parque` y `role/archivo`. Completá `trabajo/parque.csv`, con las mismas columnas que `llega.csv`.
2. Olivia Paz cuida los molinetes: les renueva la clave y les ajusta los permisos. Escribí qué cambiarías para su caso. Achicar los nombres no alcanza: explicá por qué.
3. Recién entonces compará:

   ```sh
   python3 revisar.py parque
   python3 caminos.py tabla parque
   python3 revisar.py
   ```

   El último revisa todo menos tus respuestas en papel: eso lo comparás con la solución.

**Para retomar:** guardá todo antes de abrir la solución.
