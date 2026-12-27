# Casos para validarte Seguridad en la nube y contenedores

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 8. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

**Se resuelven en papel.** No hace falta abrir una terminal ni tener una cuenta de nube. Las organizaciones, las personas, las políticas y los registros son inventados, y las direcciones de internet son de las reservadas para ejemplos. El [README](README.md) dice qué corrimos de verdad y qué no.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**, por escrito o en voz alta grabándote. Contestá las preguntas en orden. Calculá entre 100 y 150 minutos para responder y unos 25 para cotejar; es una estimación, no un límite. Podés hacerlo en dos días: las preguntas 1 y 2 en uno y las 3 a 6 en otro. Compará recién cuando termines las seis.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo los datos de las preguntas 1 y 2. Frená ahí y escribí si acertaste y, donde no, qué leíste mal. Después leé el resto y marcá la [lista](lista.md) con tu frase al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Cambian las reglas, los pedidos y lo que está roto: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae seis preguntas, una por criterio de la lista. Lo que hace falta y no se vio en las clases está explicado en el caso.

## Una vez, con las manos

La evaluación final tiene también una parte en tu computadora, con el laboratorio de la clase 8. Se hace una vez, después de esa clase, sin ayuda y sin conexión. Hace falta tu `comprobar.py` terminado, el de la práctica: es el que compara lo decidido con lo que hay. Calculá unos 90 minutos.

1. En la carpeta del laboratorio `08-repaso-integrador`, armá una nube nueva. El programa elige los cambios al azar y no te los muestra:

   ```sh
   python3 nube.py armar evaluacion
   ```

   Queda en `trabajo/evaluacion/`. Si te dice que esa carpeta ya existe, seguí lo que indica el mensaje.
2. **Antes de correr nada más**, leé `decisiones.md` y contestá en papel los diez pedidos de `pedidos.csv`: el resultado y la línea que decide. Después completá el archivo con lo que escribiste.
3. Compará, con la nube sin tocar: `python3 nube.py pedidos evaluacion`. En cada diferencia, escribí qué línea leíste mal. No cambies tu hoja.
4. Buscá los cambios: `python3 trabajo/comprobar.py evaluacion`. Para cada diferencia, buscá su pedido en `pedidos-de-cambio.md` y decidí si vuelve o se queda. Corregí los archivos de `nube/`, o `decidido.json` si el cambio se queda, y volvé a correr **todo**.
5. Escribí tres frases sobre ese caso: algo que le toca al proveedor y cómo se lo pedirías; algo que el registro muestra, con su evento y su campo; y algo que no permite afirmar, con el dato que falta.
6. Recién entonces abrí la lista de cambios: `python3 nube.py respuesta evaluacion`, y revisá cómo quedó: `python3 revisar.py nube evaluacion`. Anotá qué encontraste, qué se te escapó y si faltaba una fila o leíste mal un pedido.

Si `comprobar.py` se corta con un error, no es parte de la prueba: terminá la práctica de la clase 8 y volvé. Si algo se te escapa, corregilo y repetí otro día con una nube nueva.

Esta parte la corrige el programa. No lleva lista ni suma una condición a la [regla](README.md).

## Lo que vale para los cuatro casos

- **La nube.** Cada organización tiene una sola cuenta de AWS y guarda sus archivos en S3. Las tablas traen **todas** las políticas que hacen falta para los pedidos. No traen los permisos con que las personas administran la cuenta, y que falten ahí no es una diferencia.
- **Las políticas.** «Puesta en» dice si la línea está en una identidad o en un depósito. Solo las de un depósito dicen a quién nombran. `leer` es `s3:GetObject`, `guardar` es `s3:PutObject` y `borrar` es `s3:DeleteObject`. «Etiqueta `x`» es `s3:ExistingObjectTag/x`.
- **Los nombres.** Cada depósito se nombra por su última parte: en la fábrica de zuecos, `catalogo` es `zuecos-ejemplo-catalogo`. Si una línea usa un comodín en esa parte, el nombre va entero.
- **La lista de acceso** de cada archivo nombra solo a la propia cuenta, salvo que el caso diga otra cosa.
- **El bloqueo** es el *Block Public Access* de la cuenta, con sus cuatro opciones juntas: prendido o apagado.
- **El evaluador** da cuatro resultados: permitido, está prohibido, no hay permiso y no lo puedo evaluar. Lee `Effect`, `Principal`, `Action`, `Resource` y `Condition` con `StringEquals`, `StringLike` y `StringNotEquals`. Lee enteras las políticas que tocan el pedido: si una trae otra cosa, contesta «no lo puedo evaluar» y dice qué lo frenó.
- **El registro** tiene todos los pedidos que cambian algo, en la configuración o en los archivos, aceptados o rechazados. De las lecturas, tiene las que el caso dice. Si `errorCode` está vacío, el pedido se cumplió. Las horas están en UTC.
- **Los veredictos.** «Lo muestra el registro» vale también para una ausencia, si ese pedido se habría anotado y tenés el registro completo de ese rato. Los otros dos son «el registro lo contradice» y «no se puede saber con esto».
- **Los contenedores** corren con Docker como viene: como root en la máquina, y sin separar las cuentas del contenedor de las de la máquina. Los campos que no están en el JSON no cambian nada.

---

## Caso A · La fábrica de zuecos

En una fábrica de zuecos trabajan Telma, que la dirige, y Nicanor, que se ocupa de los sistemas. Un sitio muestra el catálogo y toma pedidos. Un agente de IA contesta consultas. Hoy es 5 de mayo de 2027.

**Lo decidido**, escrito en marzo:

| | Decisión |
|---|---|
| **D1** | De afuera se lee solo lo de `catalogo` que tiene la etiqueta `estado` en `a-la-venta`. Por eso el bloqueo está apagado |
| **D2** | `role/vidriera`, el sitio, lee `catalogo` y guarda en `pedidos/nuevos/`. No lee pedidos. Su credencial dura 60 minutos |
| **D3** | `role/consultas`, el agente, lee lo mismo que cualquiera y no cambia nada |
| **D4** | `role/resguardo`, el programa de copias, lee `pedidos` y guarda en `copias` |
| **D5** | Telma y Nicanor toman `role/administra`, que puede todo menos borrar pedidos: eso no lo hace nadie |
| **D6** | `role/publicar` sube fichas a `catalogo`. Lo recibe solo un trabajo de la rama `main` de `zuecos-ejemplo/web` |
| **D7** | El registro anota las lecturas de `pedidos` |

**Las políticas de hoy:**

| Línea | Puesta en | Dice |
|---|---|---|
| `LeerCatalogo` | `role/vidriera` | `Allow`, leer, `catalogo/*` |
| `GuardarPedido` | `role/vidriera` | `Allow`, guardar, `pedidos/nuevos/*` |
| `Contestar` | `role/consultas` | `Allow`, leer, `catalogo/*`, si `StringLike` etiqueta `estado`: `a-la-*` |
| `GuardarCopia` | `role/resguardo` | `Allow`, guardar, `copias/*` |
| `SubirFicha` | `role/publicar` | `Allow`, guardar, `catalogo/*` |
| `Todo` | `role/administra` | `Allow`, `s3:*`, `*` |
| `ALaVenta` | Depósito `catalogo` | `Allow`, `"*"`, leer, todos sus archivos, si `StringEquals` etiqueta `estado`: `a-la-venta` |
| `CopiarPedidos` | Depósito `pedidos` | `Allow`, `role/resguardo`, leer, todos sus archivos |
| `NoBorrar` | Depósito `pedidos` | `Deny`, `"*"`, borrar, todos sus archivos |

**Algunos archivos:**

| Archivo | Etiqueta `estado` | Otra cosa |
|---|---|---|
| `catalogo/abedul.jpg` | `a-la-venta` | |
| `catalogo/alerce.jpg` | `a-la-espera` | Un modelo que todavía no se anunció |
| `catalogo/notas.txt` | No tiene | Teléfonos de proveedores |
| `pedidos/nuevos/311.json` | No tiene | |
| `pedidos/2027-04.csv` | No tiene | Su lista de acceso le da `READ` a `AllUsers` |

1. **Decidir los pedidos.** (a) Para cada uno, escribí el resultado y la línea o la lista que lo decide:

   | N.º | Quién | Qué pide |
   |---|---|---|
   | 1 | Sin cuenta | Leer `catalogo/abedul.jpg` |
   | 2 | Sin cuenta | Leer `catalogo/alerce.jpg` |
   | 3 | `role/consultas` | Leer `catalogo/alerce.jpg` |
   | 4 | `role/consultas` | Leer `catalogo/notas.txt` |
   | 5 | `role/vidriera` | Leer `pedidos/nuevos/311.json`, que ella misma guardó |
   | 6 | `role/administra` | Borrar `pedidos/nuevos/311.json` |
   | 7 | `role/resguardo` | Leer `pedidos/nuevos/311.json` |
   | 8 | Sin cuenta | Leer `pedidos/2027-04.csv` |

   (b) El 5 y el 6 se rechazan hoy. Si mañana les suman a esas dos identidades un `Allow` para justo eso, ¿qué pasa con cada uno?

**Lo demás que hay hoy.** La credencial de `role/vidriera` dura 480 minutos. `role/publicar` se entrega si `StringLike` `sub`: `repo:zuecos-ejemplo/web:*`; ese repositorio usa el formato viejo de `sub`. El registro no anota lecturas de ningún depósito. Estos son **todos** los pedidos de cambio desde marzo:

- **C-1.** Que la credencial de `role/vidriera` dure 480 minutos, para la carga de temporada. Hasta el 30 de junio de 2027. **Aprobado.**
- **C-2.** Que `role/publicar` se pueda usar desde un *pull request*, para probar fichas. **En estudio.**
- **C-3.** Que `role/consultas` pueda poner etiquetas (`s3:PutObjectTagging`) en `catalogo`, para ordenar las fotos. **Espera tu respuesta.**

2. **Volver a lo decidido.** (a) Nombrá cada diferencia entre lo decidido y lo que hay. Para cada una, decí si vuelve o se queda, y por qué. (b) Contestá C-3: ¿qué pasaría con `notas.txt`? (c) ¿En qué orden corregís? Decí, en cada lugar, quién llega a qué por culpa de eso. (d) **Antes de comparar, anticipá:** con todo corregido, ¿cuáles de los ocho pedidos cambian de resultado, y a cuál? (e) Después de corregir, el comando dice «0 distintas, 0 sin comprobar». ¿Qué volviste a correr, y qué no te dice ese resultado?

**El contenedor.** El sitio corre en una máquina virtual. Lee `/srv/zuecos/web`, guarda lo temporal en `/tmp`, y lo más que se le midió son 170 MB de memoria. Nicanor le montó `/etc` «para que la hora salga bien»:

```json
{
  "Name": "vidriera",
  "User": "10001:10001",
  "Binds": ["/srv/zuecos/web:/web:ro", "/etc:/maquina/etc"],
  "NetworkMode": "bridge",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": ["ALL"],
  "SecurityOpt": ["no-new-privileges", "seccomp=unconfined"],
  "ReadonlyRootfs": true,
  "Tmpfs": {"/tmp": "size=64m"},
  "Memory": 0,
  "PidsLimit": 100
}
```

Nicanor dice: «Con `ReadonlyRootfs` en `true`, el programa no puede cambiar nada de `/etc`».

3. **El contenedor y el código de un agente.** (a) ¿Qué límites se perdieron? Para cada uno, decí qué queda al alcance y qué opción cambiás. (b) ¿Es cierto lo que dice Nicanor? (c) Un agente escribió `medidas`, un programa que calcula talles. Nadie leyó su código. Quieren correrlo en la misma máquina, en un contenedor con lo justo, y con la carpeta de sueldos montada «por si hace falta». ¿Alcanza ese contenedor? ¿Qué se arregla con otra separación y qué no?

**El registro del 4 de mayo.** Está entero. Las lecturas de `pedidos` se anotaban al empezar el día; las de `catalogo`, no. La credencial de `role/administra` vale doce horas, y quien toma el rol elige el nombre de la sesión:

| Hora | Quién | Desde | Pedido | `errorCode` |
|---|---|---|---|---|
| 07:55:10 | `user/telma` | 203.0.113.20 | `AssumeRole`: rol `administra`, sesión `turno` | |
| 08:12:05 | `assumed-role/administra/turno` | 203.0.113.20 | `PutEventSelectors`: dejar de anotar las lecturas de `pedidos` | |
| 09:58:40 | `user/nicanor` | 203.0.113.20 | `AssumeRole`: rol `administra`, sesión `turno` | |
| 10:05:33 | `assumed-role/administra/turno` | 203.0.113.20 | `PutObjectAcl` sobre `pedidos/2027-04.csv`: `READ` para `AllUsers` | |
| 10:31:18 | `assumed-role/consultas/asistente` | 198.51.100.24 | `PutObject`: guardar `catalogo/oferta.html` | `AccessDenied` |

4. **El registro.** Dale un veredicto a cada frase, con el evento y el campo que la muestran o la contradicen, o con el dato que falta. Las que no se sostienen, escribilas de nuevo:

   1) «El agente guardó `oferta.html` en el catálogo a las 10:31:18».
   2) «A las 10:05:33, la lista de `2027-04.csv` pasó a darle lectura a `AllUsers`».
   3) «Ese cambio lo pidió Nicanor».
   4) «Nadie de afuera leyó `2027-04.csv` ese día: no figura ninguna lectura».
   5) «Desde las 08:12:05, el registro no anotó nada más».

**El contrato dice esto, y nada más sobre estos temas:** el proveedor mantiene las máquinas y los sistemas donde guarda los archivos; quien contrata decide quién accede a ellos. La máquina virtual se entrega sin administración. Un auditor externo revisa los centros de datos cada año; el último informe cubre 2026.

5. **El proveedor.** (a) Para cada tarea, decí de quién es, si se comprueba o se pide, con qué evidencia, y algo que esa evidencia no muestra. Si falta un dato, escribí la pregunta que harías: 1) instalar las actualizaciones del sistema operativo de la máquina virtual; 2) destruir un disco que se rompe; 3) que `2027-04.csv` no le llegue a nadie de afuera; 4) tener una copia de los archivos en otra ciudad. (b) Nicanor dice: «El informe muestra que hoy está todo bien, también nuestros archivos». Contestale.
6. **Dos tramos anteriores.** **(a)** De *Seguridad de sistemas e identidad*: en una computadora del taller, con Debian, el servicio `etiquetero` muestra las etiquetas en el puerto 80. Su unidad tiene estas líneas:

   ```ini
   [Service]
   CapabilityBoundingSet=CAP_NET_BIND_SERVICE
   ExecStart=/usr/bin/python3 /opt/zuecos/etiquetero.py
   ```

   ¿Con qué cuenta corre? Le agregan `User=etiquetero` y nada más: ¿puede abrir el puerto 80? ¿Qué línea falta, y qué hace la que ya está? **(b)** De *Desarrollo de software y web*: cada clienta entra al sitio y ve sus pedidos en `/pedidos/<numero>`. Una clienta pide el 312, que es de otra, y recibe un 403 con el texto «Ese pedido es de otra persona». ¿Qué le cuenta esa respuesta? ¿Qué tendría que contestar, y por qué no alcanza con no mostrarle el enlace?

### Para comparar (A)

**Datos de las preguntas 1 y 2.** Salieron de escribir estas políticas en archivos y correr el evaluador del laboratorio de la clase 8.

```text
Pedido   Hoy, y qué lo decide                Con todo corregido
1        permitido, ALaVenta                 permitido, ALaVenta
2        no hay permiso                      no hay permiso
3        permitido, Contestar                no hay permiso
4        no hay permiso                      no hay permiso
5        no hay permiso                      no hay permiso
6        está prohibido, NoBorrar            está prohibido, NoBorrar
7        permitido, CopiarPedidos            permitido, CopiarPedidos
8        permitido, la lista de acceso       no hay permiso

Si después el agente le pone a notas.txt la etiqueta estado en a-la-venta:
sin cuenta, leer catalogo/notas.txt          permitido, ALaVenta
```

¿Acertaste? En cada diferencia, escribí qué línea leíste mal. **Hacelo antes de seguir leyendo.**

- **Decidir los pedidos.** **(a)** En el 3, `a-la-*` compara letras: `a-la-espera` también empieza así. En el 4, `StringLike` no se cumple si la etiqueta no está. En el 5, guardar no da permiso para leer. En el 6 hay un `Allow` y un `Deny`: gana el `Deny`. El 7 se permite por el depósito, aunque la política de `role/resguardo` no lo diga. El 8 no pasa por ninguna política: lo abre la lista, porque el bloqueo está apagado. **(b)** El 5 pasaría: hoy nadie lo permite. El 6 seguiría rechazado: `NoBorrar` lo prohíbe. Clases 2 y 5.
- **Volver a lo decidido.** **(a)** Son cinco. La lista de `2027-04.csv`: vuelve, nadie la pidió. La condición de `role/publicar`: vuelve, C-2 está en estudio. `Contestar`: vuelve a `StringEquals` con `a-la-venta`, nadie lo pidió. El registro: vuelve a anotar las lecturas de `pedidos`, nadie lo pidió. Los 480 minutos: **se quedan** hasta el 30 de junio, porque C-1 está aprobado, vigente, dice eso y no rompe otra decisión; lo que cambia es lo decidido, con su fecha. **(b)** No. Además de romper D3, junta dos piezas: `ALaVenta` le muestra a cualquiera lo que tenga cierta etiqueta, y el agente pasaría a decidir quién la tiene. Si se la pone a `notas.txt`, los teléfonos quedan a la vista de todo el mundo. **(c)** Primero la lista: hoy cualquiera lee los pedidos de abril. Después `role/publicar`: con un cambio que nadie aceptó se puede escribir en el catálogo. Después `Contestar`: el agente lee, y puede contar, lo que no se anunció. El registro no abre nada por sí solo; puede ir último, o segundo, para que quede escrito lo que pase mientras arreglás. Vale otro orden con su motivo, si lo que está abierto a cualquiera va primero. **(d)** Cambian el 3 y el 8. **(e)** Todas las filas, también las que ya daban bien: un arreglo puede romper otra cosa. El resultado no dice nada de lo que no tiene fila, de si alguien leyó los pedidos mientras estuvieron abiertos, ni de lo que hace el proveedor. Clases 3, 4, 5 y 8.
- **El contenedor y el código de un agente.** **(a)** Tres. **Los archivos:** `/etc` de la máquina está montado y sin `:ro`. El programa lee la configuración que su cuenta pueda leer, y cambia lo que esa cuenta pueda cambiar. Se saca el montaje: ver la hora no lo necesita. **El filtro de llamadas:** `seccomp=unconfined` lo apaga y deja pedirle más cosas al kernel, que es compartido. Se saca esa opción. **La memoria:** con 0 no hay tope, y puede dejar sin memoria a los otros programas. Se pone uno arriba de los 170 MB medidos, con margen. La cuenta, la red y las capabilities están bien. **(b)** No. `ReadonlyRootfs` cuida los archivos de la imagen, y `/etc` es un montaje. Lo que hoy lo frena, en parte, es que el programa corre con la cuenta 10001 y no como root. **(c)** No alcanza. Es código que nadie leyó, y un contenedor comparte el kernel con la máquina: conviene una máquina virtual chica, con su propio kernel. Eso no protege la carpeta de sueldos: si se la dan, la lee igual. Se arregla no montándola. Clase 6.
- **El registro.** **1)** Lo contradice: el evento de las 10:31:18 tiene `errorCode: AccessDenied`. Lo pidió, y no se guardó. **2)** Lo muestra: el `PutObjectAcl` de las 10:05:33, con su pedido y sin `errorCode`. **3)** No se puede saber. El evento dice `administra/turno`, y a esa hora había dos sesiones con ese nombre: una de `user/telma` y otra de `user/nicanor`, desde la misma dirección. Haría falta que cada quien use su propio nombre de sesión. **4)** No se puede saber. Las lecturas de `pedidos` dejaron de anotarse a las 08:12:05, y el archivo se abrió después. «Desde las 10:05:33 estuvo abierto, y no sabemos si alguien lo leyó.» **5)** Lo contradicen los tres eventos que siguen. Lo que dejó de anotar son las lecturas de `pedidos`. Clase 7.
- **El proveedor.** **(a)** **1)** De la fábrica: la máquina se entrega sin administración. Se comprueba mirando qué actualizaciones faltan; no muestra si alguien aprovechó una antes. **2)** Del proveedor. Se pide, y llega una respuesta escrita; muestra lo que el proveedor afirma, no el disco. **3)** De la fábrica. Se comprueba: la lista, la política y el bloqueo, y abrir la dirección sin sesión; no muestra si alguien lo bajó antes. **4)** Falta un dato. «Lo que contratamos, ¿incluye una copia en otra ciudad? ¿Dónde lo dice?» Hasta que contesten, no se da por hecha. **(b)** El informe cubre 2026, no hoy. Y habla de los centros de datos: quién lee los archivos lo decide la fábrica, y hoy uno está abierto. Clase 1.
- **Dos tramos anteriores.** **(a)** Hoy corre como root, porque no dice `User=`. Con `User=etiquetero` no puede abrir el 80: los puertos menores que 1024 piden una capability. Falta `AmbientCapabilities=CAP_NET_BIND_SERVICE`, que se la da. La línea que está pone un techo y no da nada. También vale usar un puerto alto, como el 8080. Seguridad de sistemas e identidad, clase 6. **(b)** Le cuenta que el pedido 312 existe. Tiene que contestar 404, con el mismo texto que si no existiera, porque no puede verlo. No mostrar el enlace no cierra nada: el pedido se puede mandar igual, y lo decide el servidor, cada vez, mirando de quién es el 312. Desarrollo de software y web, clase 10.

---

## Caso A2 · Variante (otro día) · El taller de ocarinas

Un taller hace ocarinas, unas flautas de cerámica, y enseña a tocarlas. Trabajan Ruperta, que lo dirige, y Zenón, que se ocupa de los sistemas. Un sitio muestra partituras. Un agente de IA contesta por los horarios. Hoy es 14 de abril de 2027.

**Lo decidido**, escrito en febrero:

| | Decisión |
|---|---|
| **D1** | Nadie de afuera lee un archivo directamente: todo pasa por el sitio. El bloqueo está prendido |
| **D2** | `role/cartelera`, el sitio, lee de `partituras` solo lo que tiene la etiqueta `tipo` en `publica` |
| **D3** | `role/preguntas`, el agente, lee solo la carpeta `partituras/horarios/` y no cambia nada |
| **D4** | `role/guardia`, el programa de copias, lee `alumnos`, menos la carpeta `salud/`, y guarda en `respaldo`. No borra |
| **D5** | Ruperta toma `role/direccion`, que puede todo, con dos límites: no lee `salud/`, y en `respaldo` solo guarda. Ninguna identidad usa claves largas |
| **D6** | El registro anota las lecturas de `alumnos` |

**Las políticas de hoy:**

| Línea | Puesta en | Dice |
|---|---|---|
| `Mostrar` | `role/cartelera` | `Allow`, leer, `partituras/*`, si `StringNotEquals` etiqueta `tipo`: `interna` |
| `Horarios` | `role/preguntas` | `Allow`, leer, `partituras/horarios*` |
| `LeerFichas` | `role/guardia` | `Allow`, leer, `alumnos/*` |
| `LeerPartituras` | `role/guardia` | `Allow`, leer, `partituras/*` |
| `GuardarRespaldo` | `role/guardia` | `Allow`, guardar, `respaldo/*` |
| `SubirFotos` | `user/montaje` | `Allow`, guardar, `partituras/fotos/*` |
| `Todo` | `role/direccion` | `Allow`, `s3:*`, `*` |
| `Prensa` | Depósito `partituras` | `Allow`, `"*"`, leer, `partituras/prensa/*` |
| `SinSalud` | Depósito `alumnos` | `Deny`, `"*"`, leer, `alumnos/salud/*` |
| `SoloGuardar` | Depósito `respaldo` | `Deny`, `"*"`, `NotAction`: guardar, todos sus archivos |

**Algunos archivos:**

| Archivo | Etiqueta `tipo` | Otra cosa |
|---|---|---|
| `partituras/vals.pdf` | `publica` | |
| `partituras/borrador.pdf` | No tiene | Una partitura sin terminar |
| `partituras/horarios-docentes/abril.csv` | `interna` | Horarios y teléfonos de quienes enseñan |
| `partituras/prensa/contactos.pdf` | `interna` | Teléfonos de periodistas |
| `alumnos/ficha-12.json` y `alumnos/salud/9.pdf` | No tienen | |
| `alumnos/egresados.csv` | No tiene | Su lista de acceso le da `READ` a `AllUsers` |
| `respaldo/2027-03.zip` | No tiene | |

1. **Decidir los pedidos.** (a) Para cada uno, escribí el resultado y la línea o la lista que lo decide, o qué frena la respuesta:

   | N.º | Quién | Qué pide |
   |---|---|---|
   | 1 | Sin cuenta | Leer `partituras/prensa/contactos.pdf` |
   | 2 | `role/cartelera` | Leer `partituras/vals.pdf` |
   | 3 | `role/cartelera` | Leer `partituras/borrador.pdf` |
   | 4 | `role/preguntas` | Leer `partituras/horarios-docentes/abril.csv` |
   | 5 | `role/preguntas` | Leer `alumnos/ficha-12.json` |
   | 6 | `role/guardia` | Leer `alumnos/salud/9.pdf` |
   | 7 | `role/direccion` | Borrar `respaldo/2027-03.zip` |
   | 8 | Sin cuenta | Leer `alumnos/egresados.csv` |

   (b) El 5 y el 6 se rechazan hoy. Si mañana les suman a esas dos identidades un `Allow` para justo eso, ¿qué pasa con cada uno?

**Lo demás que hay hoy.** `user/montaje` tiene una clave de acceso larga, y la usó ayer. El bloqueo está prendido y el registro anota las lecturas de `alumnos`. Estos son **todos** los pedidos de cambio desde febrero:

- **C-1.** Que `role/cartelera` lea también lo que tiene `tipo` en `gratuita`. Sin fecha de fin. **Aprobado.**
- **C-2.** Una clave larga para `user/montaje`, que sube fotos a `partituras/fotos/` desde un equipo que no acepta otra cosa. Hasta el 31 de marzo de 2027. **Aprobado.**
- **C-3.** Que `role/guardia` lea también `partituras`, para copiarlas. Sin fecha de fin. **Aprobado.**
- **C-4.** Apagar el bloqueo, para que el sitio pueda enlazar partituras sin pasar por el servidor. **Espera tu respuesta.**

2. **Volver a lo decidido.** (a) Nombrá cada diferencia entre lo decidido y lo que hay. Para cada una, decí si vuelve o se queda, y por qué. (b) Contestá C-4: si se apaga el bloqueo, ¿a qué archivos de la tabla llega cualquiera, y por qué hoy no? (c) ¿En qué orden corregís? Decí, en cada lugar, quién llega a qué por culpa de eso. ¿Qué hacés con la clave de `user/montaje`? (d) **Antes de comparar, anticipá:** con las diferencias corregidas y el bloqueo prendido, ¿cuáles de los ocho pedidos cambian de resultado, y a cuál? (e) El comando dice «0 distintas, 1 sin comprobar». ¿Qué fila puede ser, y qué escribís en el informe?

**El contenedor.** El sitio corre en una máquina virtual. Lee `/srv/ocarinas/afiches` y atiende en el puerto 8080. No cambia nada de la red. En la misma máquina, el programa de cobros escucha en `127.0.0.1` y no pide contraseña:

```json
{
  "Name": "cartelera",
  "User": "",
  "Binds": ["/srv/ocarinas/afiches:/afiches:ro"],
  "NetworkMode": "host",
  "Privileged": false,
  "CapAdd": ["NET_ADMIN"],
  "CapDrop": [],
  "SecurityOpt": [],
  "ReadonlyRootfs": false,
  "Tmpfs": {},
  "Memory": 402653184,
  "PidsLimit": 80
}
```

`NET_ADMIN` permite cambiar la configuración de la red. Zenón dice: «`SecurityOpt` está vacío, así que el filtro de llamadas está apagado».

3. **El contenedor y el código de un agente.** (a) ¿Qué límites se perdieron? Para cada uno, decí qué queda al alcance y qué opción cambiás. (b) ¿Es cierto lo que dice Zenón? (c) Cada tarde, un agente escribe un programa nuevo que dibuja la grilla del día siguiente, y lo corre en esa máquina sin que nadie lo lea. Le dieron una clave que puede borrar `respaldo`. ¿Alcanza un contenedor con lo justo? ¿Qué se arregla con otra separación y qué no?

**El registro del 13 de abril.** Está entero. Las lecturas de `alumnos` se anotaron todo el día; las de `partituras`, no. Cada consulta al agente abre una sesión con su número:

| Hora | Quién | Desde | Pedido | `errorCode` |
|---|---|---|---|---|
| 07:30:12 | `assumed-role/guardia/nocturna` | 198.51.100.31 | `GetObject`: leer `alumnos/egresados.csv` | |
| 08:02:50 | `user/ruperta` | 203.0.113.65 | `AssumeRole`: rol `direccion`, sesión `ruperta` | |
| 08:06:19 | `assumed-role/direccion/ruperta` | 203.0.113.65 | `PutAccountPublicAccessBlock`: apagar el bloqueo | |
| 08:21:45 | sin cuenta (`accountId: anonymous`) | 192.0.2.88 | `GetObject`: leer `alumnos/egresados.csv` | |
| 08:40:02 | `assumed-role/direccion/ruperta` | 203.0.113.65 | `PutAccountPublicAccessBlock`: prender el bloqueo | |
| 09:15:27 | `assumed-role/preguntas/consulta-118` | 198.51.100.31 | `GetObject`: leer `alumnos/ficha-12.json` | `AccessDenied` |

4. **El registro.** Dale un veredicto a cada frase, con el evento y el campo que la muestran o la contradicen, o con el dato que falta. Las que no se sostienen, escribilas de nuevo:

   1) «A las 08:21:45, alguien sin cuenta leyó la lista de egresados».
   2) «Mientras el bloqueo estuvo apagado, nadie sin cuenta leyó `prensa/contactos.pdf`: no figura».
   3) «El agente leyó la ficha 12».
   4) «La consulta 118 la escribió Zenón».
   5) «A las 08:30:00, el bloqueo estaba prendido».

**El contrato dice esto, y nada más sobre estos temas:** las inscripciones están en una planilla lista para usar. El proveedor mantiene los sistemas donde funciona; el taller crea y cierra las cuentas y decide qué anota. Un auditor externo revisa los centros de datos cada año; el último informe cubre 2026.

5. **El proveedor.** (a) Para cada tarea, decí de quién es, si se comprueba o se pide, con qué evidencia, y algo que esa evidencia no muestra. Si falta un dato, escribí la pregunta que harías: 1) actualizar los sistemas donde funciona la planilla; 2) cerrar la cuenta de una profesora que se fue en marzo; 3) controlar quién entra al centro de datos; 4) entregar los datos en un archivo que se pueda usar, si el taller deja la planilla. (b) El panel de la planilla dice «Sistemas: al día». Zenón dice: «Eso ya lo comprobamos nosotros, lo miré hoy». Contestale.
6. **Dos tramos anteriores.** **(a)** De *Seguridad de sistemas e identidad*: Ivo tiene que reiniciar el servicio `horno` en una computadora con Debian, y nada más. Alguien escribe esta regla, y `visudo -c` contesta `parsed OK`:

   ```text
   ivo ALL=(root) /usr/bin/systemctl
   ```

   ¿Qué le deja hacer? ¿Qué quiere decir `parsed OK`? Escribí la regla justa y dos pruebas: una que tiene que salir y otra que se tiene que rechazar. **(b)** De *Desarrollo de software y web*: en cada taller entran 12 personas. `hay_lugar(anotadas)` contesta si se puede anotar una más, con `return anotadas < 12`. Alguien la cambia por `anotadas <= 12`. Las dos pruebas que hay, con 5 y con 20 personas anotadas, siguen pasando. ¿Qué se rompió para quien usa el sitio? ¿Qué prueba falta, y cómo comprobás que esa prueba sirve?

### Para comparar (A2)

**Datos de las preguntas 1 y 2.** Salieron de escribir estas políticas en archivos y correr el evaluador del laboratorio de la clase 8.

```text
Pedido   Hoy, y qué lo decide                Con las diferencias corregidas
1        no hay permiso                      no hay permiso
2        permitido, Mostrar                  permitido, Mostrar
3        permitido, Mostrar                  no hay permiso
4        permitido, Horarios                 no hay permiso
5        no hay permiso                      no hay permiso
6        está prohibido, SinSalud            está prohibido, SinSalud
7        no lo puedo evaluar, NotAction      no lo puedo evaluar, NotAction
8        no hay permiso                      no hay permiso

Si además se apaga el bloqueo:
1        permitido, Prensa
8        permitido, la lista de acceso
```

¿Acertaste? En cada diferencia, escribí qué línea leíste mal. **Hacelo antes de seguir leyendo.**

- **Decidir los pedidos.** **(a)** En el 1 y el 8, el bloqueo tapa lo que `Prensa` y la lista le abren a cualquiera. En el 3, `StringNotEquals` se cumple si la etiqueta no está: `borrador.pdf` pasa. En el 4, `horarios*` no tiene la barra, y `horarios-docentes/` empieza igual; la etiqueta no importa, porque `Horarios` no la mira. En el 6 hay un `Allow` y un `Deny`: gana el `Deny`. En el 7, `NotAction` no está entre lo que el evaluador lee. No alcanza con el `Allow` de `Todo`: esa línea podría prohibirlo. **(b)** El 5 pasaría: hoy nadie lo permite. El 6 seguiría rechazado: `SinSalud` lo prohíbe. Clases 2 y 5.
- **Volver a lo decidido.** **(a)** Son cuatro, más dos que hoy no se notan. `Mostrar`: vuelve. C-1 aprueba sumar `gratuita`, y la línea deja pasar todo lo que no sea `interna`; no es lo mismo. Queda `StringEquals` con `publica` y `gratuita`, y lo decidido suma `gratuita`. `Horarios`: vuelve a `horarios/*`, nadie lo pidió. La clave de `user/montaje`: vuelve, C-2 venció el 31 de marzo. `LeerPartituras`: **se queda**, porque C-3 está aprobado, vigente, dice eso y no rompe otra decisión; se actualiza lo decidido. Las dos que hoy no se notan, porque el bloqueo las tapa, son `Prensa` y la lista de `egresados.csv`. **(b)** No, así como está. Apagarlo destapa las dos: cualquiera leería `contactos.pdf`, aunque su etiqueta diga `interna`, y `egresados.csv`. Además rompe D1. Primero se cierran esas dos reglas; si después se decide enlazar partituras, se piensa qué archivos y con qué línea. **(c)** Hoy no hay nada abierto a cualquiera. Primero `Horarios`, porque el agente lee teléfonos y los puede contar. También puede ir primero `Mostrar`, porque el sitio puede mostrarle un borrador a todo el mundo. Después la clave, que dura hasta que alguien la retire. Y se sacan `Prensa` y la lista, que esperan al próximo cambio. La clave se usó ayer: hay un trabajo que depende de ella. Se le avisa a quien sube las fotos, se desactiva, se mira qué deja de andar y después se borra; si todavía hace falta, se pide de nuevo, con motivo y fecha. **(d)** Cambian el 3 y el 4. **(e)** La de quién borra en `respaldo`: `SoloGuardar` usa `NotAction`. No es «está bien» ni «está mal». Se escribe que no se pudo comprobar, por qué, y que hay que mirar esa línea de otra manera. Clases 3, 4, 5 y 8.
- **El contenedor y el código de un agente.** **(a)** Tres. **La cuenta:** `User` está vacío, corre como root. Se elige otra. **La red:** con `host` usa la de la máquina, y llega al programa de cobros, que no pide contraseña. Se saca. **Los poderes:** `NET_ADMIN` permite cambiar la red, y con `host` es la de toda la máquina. Se saca, porque el sitio no lo usa. El montaje es de una carpeta propia y en solo lectura, y la memoria tiene tope. Sumar `CapDrop` con `ALL` y `ReadonlyRootfs` lo deja mejor. **(b)** No. Docker pone su filtro si nadie lo apaga: vacío está bien. Estaría apagado con `seccomp=unconfined`, o con `Privileged`. **(c)** No alcanza. Es código que escribe un agente y que nadie lee, y un contenedor comparte el kernel: conviene una máquina virtual chica. Eso no protege las copias: con la clave adentro, el programa las borra igual. Se arregla sacándola, porque dibujar una grilla no la necesita. Clase 6.
- **El registro.** **1)** Lo muestra: el evento de las 08:21:45, con `accountId: anonymous` y sin `errorCode`. **2)** No se puede saber: las lecturas de `partituras` no se anotan. «Estuvo abierto entre las 08:06:19 y las 08:40:02, y no sabemos si alguien lo leyó.» **3)** Lo contradice: el evento de las 09:15:27 tiene `AccessDenied`. La pidió y no la recibió. **4)** No se puede saber. El registro muestra la sesión `consulta-118` del rol del agente. Quién escribió la consulta lo diría un registro del propio agente, si lo guarda. **5)** Lo contradicen dos eventos: se apagó a las 08:06:19 y se volvió a prender a las 08:40:02, sin otro cambio en el medio. Clase 7.
- **El proveedor.** **(a)** **1)** Del proveedor. Se pide: el panel o una respuesta muestran lo que él informa, no el sistema. **2)** Del taller: el proveedor no sabe que se fue. Se comprueba en la lista de cuentas, y probando que ya no entra; no muestra qué miró antes. **3)** Del proveedor. Se pide el informe del auditor; no muestra lo que el auditor no miró, ni lo que pasó después de 2026. **4)** Falta un dato. «Si dejamos la planilla, ¿nos entregan los datos? ¿En qué formato y hasta cuándo?» Hasta que contesten, no se da por hecho. **(b)** Mirar el panel es leer lo que el proveedor cuenta. Nadie del taller entra en esos sistemas ni tiene cómo probarlo. Se escribe «el proveedor informa que está al día», con la fecha. Clase 1.
- **Dos tramos anteriores.** **(a)** Le deja correr `systemctl` como root con cualquier argumento: parar otros servicios o apagar el equipo. `parsed OK` dice que está bien escrita, no que sea prudente. La justa: `ivo ALL=(root) /usr/bin/systemctl restart horno.service`. Pruebas: `sudo systemctl restart horno.service` sale; `sudo systemctl stop horno.service` se rechaza. Hay que escribirlo igual que en la regla: sin `.service` también se rechaza. Seguridad de sistemas e identidad, clase 5. **(b)** Con 12 anotadas dice que hay lugar, y entra la persona 13. Falta una prueba justo en el borde: `hay_lugar(12)` tiene que dar `False`, calculado a mano desde la regla. Con `hay_lugar(11)` en `True` se cuida el otro lado. Para saber si sirve, se prueba con las dos versiones: pasa con `<` y falla con `<=`. Desarrollo de software y web, clase 8.

---

## Caso B · La tonelería

En una tonelería trabajan Benicia, que la dirige, y Delfor, que se ocupa de los sistemas. Un sitio muestra fotos de los toneles. Un agente de IA ayuda a contestar consultas. Hoy es 22 de septiembre de 2027.

**Lo decidido**, escrito en junio:

| | Decisión |
|---|---|
| **D1** | De afuera se lee solo `muestrario`. Por eso el bloqueo está apagado |
| **D2** | `role/galeria`, el sitio, lee `muestrario/muestras/` y nada más |
| **D3** | `role/ayudante`, el agente, lee `muestrario` y no cambia nada |
| **D4** | `role/copiador` lee `presupuestos`, guarda en `copias` y lee `copias` |
| **D5** | `role/oficina` lee y guarda presupuestos. Nadie lee uno con la etiqueta `etapa` en `borrador` |
| **D6** | `role/subir` guarda fotos en `muestrario/muestras/`. Lo recibe solo el trabajo `publicar`, de la rama `main` del repositorio propio |
| **D7** | `user/horno` usa una clave larga, porque el equipo que mide el horno no acepta otra cosa. Guarda sus mediciones en `copias/horno/`. La clave se cambia, como mucho, cada 90 días |
| **D8** | Si se pierde un presupuesto, su copia se tiene que poder traer el mismo día. La trae solo `role/copiador` |

**Las políticas de hoy:**

| Línea | Puesta en | Dice |
|---|---|---|
| `Muestras` | `role/galeria` | `Allow`, leer, `toneles-ejemplo-*/muestras/*` |
| `Mirar` | `role/ayudante` | `Allow`, leer, `muestrario/*` |
| `Respuestas` | `role/ayudante` | `Allow`, guardar, `muestrario/respuestas/*` |
| `LeerPresupuestos` | `role/copiador` | `Allow`, leer, `presupuestos/*` |
| `GuardarCopia` | `role/copiador` | `Allow`, guardar, `copias/*` |
| `Mediciones` | `user/horno` | `Allow`, guardar, `copias/horno/*` |
| `SubirMuestra` | `role/subir` | `Allow`, guardar, `muestrario/muestras/*` |
| `Presupuestos` | `role/oficina` | `Allow`, leer y guardar, `presupuestos/*` |
| `Vidriera` | Depósito `muestrario` | `Allow`, `"*"`, leer, todos sus archivos |
| `SinGaleria` | Depósito `presupuestos` | `Deny`, `role/galeria`, leer, todos sus archivos |
| `SinBorradores` | Depósito `presupuestos` | `Deny`, `"*"`, leer, todos sus archivos, si `StringEquals` etiqueta `etapa`: `borrador` |
| `Traspaso` | Depósito `copias` | `Allow`, `"*"`, leer, todos sus archivos, si `StringLike` etiqueta `para`: `estudio-*` |

**Algunos archivos:**

| Archivo | Etiquetas |
|---|---|
| `muestrario/muestras/roble.jpg` | No tiene |
| `presupuestos/muestras/capilla.pdf` | No tiene |
| `presupuestos/2027/bodegon.pdf` | No tiene |
| `presupuestos/2027/torre.pdf` | `etapa` en `borrador` |
| `copias/2027-08.zip`, con los presupuestos de agosto | `para` en `estudio-contable` |
| `copias/2027-09.zip` | No tiene |

1. **Decidir los pedidos.** (a) Para cada uno, escribí el resultado y la línea o la lista que lo decide:

   | N.º | Quién | Qué pide |
   |---|---|---|
   | 1 | Sin cuenta | Leer `muestrario/muestras/roble.jpg` |
   | 2 | Sin cuenta | Leer `copias/2027-08.zip` |
   | 3 | Sin cuenta | Leer `copias/2027-09.zip` |
   | 4 | `role/galeria` | Leer `presupuestos/muestras/capilla.pdf` |
   | 5 | `role/ayudante` | Leer `presupuestos/2027/bodegon.pdf` |
   | 6 | `role/ayudante` | Guardar `muestrario/respuestas/42.html` |
   | 7 | `role/copiador` | Leer `copias/2027-09.zip` |
   | 8 | `role/oficina` | Leer `presupuestos/2027/torre.pdf` |

   (b) El 5 y el 8 se rechazan hoy. Si mañana les suman a esas dos identidades un `Allow` para justo eso, ¿qué pasa con cada uno?

**Lo demás que hay hoy.** La clave de `user/horno` se cambió por última vez el 3 de junio de 2027. `role/subir` se entrega si `StringEquals` cumple las tres: `repository_id`, el del repositorio propio; `ref`, `refs/heads/main`, y `workflow`, `publicar` o `fotos`. El bloqueo está apagado. Estos son **todos** los pedidos de cambio desde junio:

- **C-1.** Que `role/ayudante` guarde en `muestrario/respuestas/`, para la feria. Hasta el 31 de agosto de 2027. **Aprobado.**
- **C-2.** Sacarle a `role/copiador` la lectura de `copias`: en 60 días no la usó. Sin fecha de fin. **Aprobado.**
- **C-3.** Que `role/subir` lo reciba también el trabajo `fotos`, de la rama `main` del repositorio propio. Sin fecha de fin. **Aprobado.**
- **C-4.** Sacar `SinGaleria`, que está de más: el sitio no tiene permiso sobre `presupuestos`. **Espera tu respuesta.**

2. **Volver a lo decidido.** (a) Nombrá cada diferencia entre lo decidido y lo que hay. Para cada una, decí si vuelve o se queda, y por qué. (b) Contestá C-4: si hoy sacan `SinGaleria`, ¿qué pedido cambia, y qué dos piezas se juntan? (c) ¿En qué orden corregís? Decí, en cada lugar, quién llega a qué por culpa de eso, o qué trabajo se corta. (d) **Antes de comparar, anticipá:** con las diferencias corregidas y `SinGaleria` en su lugar, ¿cuáles de los ocho pedidos cambian de resultado, y a cuál? (e) Después de corregir, el comando dice «0 distintas, 0 sin comprobar». ¿Qué volviste a correr, y qué no te dice ese resultado?

**El contenedor.** En la computadora del mostrador, en la tonelería, corre `mostrador`. Muestra en una pantalla las fotos de `/srv/toneles/muestras`: las lee y nunca las cambia. También imprime etiquetas en `/dev/usb/lp0`, y por eso lo lanzaron con `--privileged`:

```json
{
  "Name": "mostrador",
  "User": "0",
  "Binds": ["/srv/toneles/muestras:/muestras"],
  "NetworkMode": "bridge",
  "Privileged": true,
  "CapAdd": [],
  "CapDrop": [],
  "SecurityOpt": [],
  "ReadonlyRootfs": true,
  "Tmpfs": {"/tmp": "size=32m"},
  "Memory": 268435456,
  "PidsLimit": 60
}
```

Delfor dice: «`SecurityOpt` está vacío, así que el filtro de llamadas está puesto».

3. **El contenedor y el código de un agente.** (a) ¿Qué límites se perdieron? Para cada uno, decí qué queda al alcance y qué opción cambiás. (b) ¿Es cierto lo que dice Delfor? (c) Un agente escribe y corre todos los días un programa distinto que calcula cuánta madera comprar. Lee `/srv/toneles/medidas`, y le montaron todo `/srv/toneles`, que también tiene los presupuestos. ¿Alcanza un contenedor con lo justo? ¿Qué se arregla con otra separación y qué no?

**El registro del 21 de septiembre.** Está entero. Las lecturas de `presupuestos` y de `copias` se anotaron todo el día; las de `muestrario`, no:

| Hora | Quién | Desde | Pedido | `errorCode` |
|---|---|---|---|---|
| 06:00:08 | `assumed-role/copiador/diaria` | 198.51.100.72 | `PutObject`: guardar `copias/2027-09.zip` | |
| 09:12:44 | `user/benicia` | 203.0.113.140 | `PutObjectTagging` sobre `copias/2027-08.zip`: `para` en `estudio-contable` | |
| 09:40:31 | sin cuenta (`accountId: anonymous`) | 192.0.2.77 | `GetObject`: leer `copias/2027-08.zip` | |
| 11:03:09 | `assumed-role/ayudante/charla-9` | 198.51.100.72 | `PutObject`: guardar `muestrario/respuestas/41.html` | |
| 11:04:56 | `assumed-role/ayudante/charla-9` | 198.51.100.72 | `GetObject`: leer `presupuestos/2027/bodegon.pdf` | `AccessDenied` |

4. **El registro.** Dale un veredicto a cada frase, con el evento y el campo que la muestran o la contradicen, o con el dato que falta. Las que no se sostienen, escribilas de nuevo:

   1) «La copia de agosto la bajó el estudio contable».
   2) «Cuando se leyó la copia de agosto sin cuenta, ya le habían puesto la etiqueta `para`».
   3) «El agente leyó el presupuesto `bodegon.pdf`».
   4) «Ese día, nadie sin cuenta leyó un archivo de `presupuestos`».
   5) «A `respuestas/41.html` todavía no la leyó nadie».

**El contrato dice esto, y nada más sobre estos temas:** el sitio corre en una máquina virtual, que se entrega sin administración. El proveedor responde por el edificio, la energía y las máquinas físicas de sus centros de datos. El equipo que mide el horno está en la tonelería y es de la tonelería.

5. **El proveedor.** (a) Para cada tarea, decí de quién es, si se comprueba o se pide, con qué evidencia, y algo que esa evidencia no muestra. Si falta un dato, escribí la pregunta que harías: 1) actualizar el sistema operativo de la máquina virtual; 2) que el centro de datos siga andando si se corta la luz; 3) actualizar el equipo que mide el horno; 4) volver a armar la máquina virtual si se pierde su disco. (b) Le preguntaron al proveedor si en agosto hubo cortes de luz, y no contestó. Delfor dice: «Entonces hubo». Contestale.
6. **Dos tramos anteriores.** **(a)** De *Seguridad de sistemas e identidad*: el agente también usa un archivo de consultas que está en el taller, detrás de una puerta que decide cada pedido. Benicia le prestó este permiso:

   ```text
   iss    https://permisos.example/toneles
   sub    benicia
   act    {"sub": "ayudante"}
   aud    consultas
   scope  consultas:leer respuestas:borrador
   iat    11:00
   exp    11:20
   ```

   La firma está bien, la puerta es `consultas` y quien llama muestra además su propia credencial. ¿Qué contesta la puerta, y qué campo lo decide? A las 11:08, `ayudante` pide leer una consulta (`consultas:leer`). A las 11:12, `galeria` trae el mismo permiso y pide lo mismo. A las 11:15, `ayudante` pide publicar una respuesta (`respuestas:publicar`), algo que Benicia puede hacer. A las 11:20, `ayudante` pide leer otra consulta. **(b)** De *Desarrollo de software y web*: el sitio tiene un control que corre antes de cada pedido. Rechaza las rutas que no están en una lista y pide haber entrado. Suman `/presupuestos/<numero>/imprimir`, la ponen en la lista con la acción `ver`, y su función trae el presupuesto y lo muestra. Un cliente que entró pide el 88, que es de otro. ¿Qué pasa? ¿Por qué el control no lo frena, qué falta y qué prueba lo mostraría?

### Para comparar (B)

**Datos de las preguntas 1 y 2.** Salieron de escribir estas políticas en archivos y correr el evaluador del laboratorio de la clase 8.

```text
Pedido   Hoy, y qué lo decide                Con las diferencias corregidas
1        permitido, Vidriera                 permitido, Vidriera
2        permitido, Traspaso                 no hay permiso
3        no hay permiso                      no hay permiso
4        está prohibido, SinGaleria          está prohibido, SinGaleria
5        no hay permiso                      no hay permiso
6        permitido, Respuestas               no hay permiso
7        no hay permiso                      permitido, la línea que se repone
8        está prohibido, SinBorradores       está prohibido, SinBorradores

Si hoy se saca SinGaleria, sin corregir nada:   4   permitido, Muestras
Si se saca con todo corregido:                  4   no hay permiso
```

¿Acertaste? En cada diferencia, escribí qué línea leíste mal. **Hacelo antes de seguir leyendo.**

- **Decidir los pedidos.** **(a)** En el 2, `Traspaso` nombra a `"*"`: la etiqueta dice `estudio-contable`, y la línea no le pregunta a nadie si es del estudio. En el 3, la etiqueta no está y `StringLike` no se cumple. En el 4 hay un `Allow` y un `Deny`: `toneles-ejemplo-*/muestras/*` alcanza también a `presupuestos/muestras/`, y `SinGaleria` lo frena. En el 7, guardar no da permiso para leer. En el 8, `SinBorradores` alcanza a todas las identidades. **(b)** El 5 pasaría: hoy nadie lo permite, y `bodegon.pdf` no es un borrador. El 8 seguiría rechazado: `SinBorradores` lo prohíbe. Clases 2 y 5.
- **Volver a lo decidido.** **(a)** Son seis. `Traspaso`: vuelve, se saca; nadie la pidió y rompe D1. `Respuestas`: vuelve, C-1 venció el 31 de agosto. La lectura de `copias` para `role/copiador`: vuelve. C-2 está aprobado, vigente y dice eso, y rompe D8: sin leer las copias no se pueden restaurar. Se repone y se le avisa a quien aprobó. El trabajo `fotos` en `role/subir`: **se queda**, C-3 está aprobado, vigente, dice eso y no rompe otra decisión; se actualiza lo decidido. `Muestras`: vuelve a `muestrario/muestras/*`, nadie la pidió. La clave de `user/horno`: pasaron 111 días y el tope son 90; se cambia. **(b)** Hoy no. Cambia el 4: el sitio leería `presupuestos/muestras/capilla.pdf`. El comodín de `Muestras` le da permiso, y `SinGaleria` es lo único que lo tapa. C-4 dice que el sitio no tiene permiso, y no es cierto. Con `Muestras` corregida, sacarla no abre nada; igual conviene dejarla, porque protege del próximo comodín. **(c)** Primero `Traspaso`: hoy cualquiera lee la copia de agosto, con los presupuestos. Después `Respuestas`: el agente escribe en un lugar que lee todo el mundo. Después la clave del horno: hoy no abre nada nuevo, y si alguien la copió le sigue sirviendo. Y `Muestras`, que está tapada. La lectura de `copias` no abre nada: corta un trabajo, el de restaurar; puede ir antes si hace falta una copia ya. **(d)** Cambian el 2, el 6 y el 7. **(e)** Todas las filas, también las que ya daban bien. El resultado no dice nada de lo que no tiene fila, de si alguien leyó la copia mientras estuvo abierta, ni de lo que hace el proveedor. Clases 3, 4, 5 y 8.
- **El contenedor y el código de un agente.** **(a)** **La cuenta:** `User` es `0`, corre como root. Se elige otra. **Los poderes, el filtro y los dispositivos:** `Privileged` da todas las capabilities, apaga el filtro y deja usar los dispositivos de la máquina, como los discos. Se saca, y se da solo la impresora, con `--device`. **La carpeta:** está montada con escritura, y el programa nunca escribe. Se le pone `:ro`; si no, quien lo tome puede cambiar las fotos. La red, la memoria y los procesos están bien. **(b)** Acá no. Vacío quiere decir que nadie apagó el filtro con esa opción. Lo apaga `Privileged`. **(c)** No alcanza. Es código que escribe un agente y que cambia todos los días, y un contenedor comparte el kernel: conviene una máquina virtual chica. Eso no protege los presupuestos: con la carpeta montada, los lee igual. Se monta solo `medidas`, con `:ro`. Clase 6.
- **El registro.** **1)** No se puede saber: `accountId: anonymous` y una dirección no dicen quién fue. «Alguien sin cuenta la leyó a las 09:40:31, desde 192.0.2.77.» Ayudaría preguntarle al estudio si fue, a qué hora y desde qué dirección. **2)** Lo muestra: el `PutObjectTagging` es de las 09:12:44, sin `errorCode`, y la lectura, de las 09:40:31. **3)** Lo contradice: el evento de las 11:04:56 tiene `AccessDenied`. Lo pidió y no lo recibió. **4)** Lo muestra el registro, por ausencia: las lecturas de `presupuestos` se anotaron todo el día, los pedidos sin cuenta también figuran, y el registro está entero. **5)** No se puede saber: las lecturas de `muestrario` no se anotan. «No sabemos si alguien la leyó, y estuvo a la vista de cualquiera.» Clase 7.
- **El proveedor.** **(a)** **1)** De la tonelería: la máquina se entrega sin administración. Se comprueba mirando qué actualizaciones faltan; no muestra si alguien aprovechó una antes. **2)** Del proveedor. Se pide una respuesta escrita o el informe de alguien de afuera; muestra lo que afirma, o lo que ese informe miró, hasta su fecha. **3)** De la tonelería, porque el equipo está ahí y es suyo. Se comprueba en el equipo; no muestra si alguien entró antes. **4)** Falta un dato. «Si se pierde el disco de la máquina virtual, ¿ustedes tienen una copia, o la tenemos que hacer nosotros?» Hasta que contesten, no se da por hecha. **(b)** Que no contesten no prueba que hubo cortes, y tampoco que no. Se escribe «preguntamos y no contestaron», con la fecha, y se vuelve a preguntar. Clase 1.
- **Dos tramos anteriores.** **(a)** 11:08, se cumple: `scope` tiene `consultas:leer`, y quien llama es el de `act`. 11:12, se rechaza por el actor: `act` dice `ayudante`, y llama `galeria`. 11:15, se rechaza por el permiso: `respuestas:publicar` no está en `scope`. Que Benicia pueda no alcanza: no se lo prestó. 11:20, se rechaza por el vencimiento: desde la hora de `exp` ya no vale. Seguridad de sistemas e identidad, clase 14. **(b)** Lo ve. El control sabe qué ruta es y quién entró, y no de quién es el 88. Falta que la función pregunte si esa persona puede ver ese presupuesto, y que conteste 404 si no. La prueba: entrar como un cliente, pedir para imprimir el presupuesto de otro y esperar 404. Probar solo con el propio pasaría igual. Desarrollo de software y web, clase 10.

---

## Caso B2 · Variante (otro día) · El taller de sombrillas

En un taller de sombrillas trabajan Obdulia, que lo dirige, y Clodomiro, que se ocupa de los sistemas. Un sitio muestra los diseños. Un agente de IA guía a quien los visita. Hoy es 11 de noviembre de 2027.

**Lo decidido**, escrito en agosto:

| | Decisión |
|---|---|
| **D1** | De afuera se lee solo lo de `disenos` que tiene la etiqueta `permiso` en `difusion`. Por eso el bloqueo está apagado |
| **D2** | `role/muestra`, el sitio, lee todo `disenos` y nada más. Su credencial dura 60 minutos |
| **D3** | `role/guia`, el agente, lee lo mismo que cualquiera y no cambia nada |
| **D4** | `role/baul`, el programa de copias, lee `disenos` y `contratos`, y guarda en `archivo`. No borra |
| **D5** | `role/gestion` lee y guarda contratos. Los leen solo ella y `role/baul` |
| **D6** | El registro anota las lecturas de `contratos` |

**Las políticas de hoy:**

| Línea | Puesta en | Dice |
|---|---|---|
| `LeerDisenos` | `role/muestra` | `Allow`, leer, `disenos/*` |
| `Contestar` | `role/guia` | `Allow`, leer, `disenos/*`, si `StringEquals` etiqueta `permiso`: `difusion` |
| `Leer` | `role/baul` | `Allow`, leer, `disenos/*` y `contratos/*` |
| `Guardar` | `role/baul` | `Allow`, `s3:*`, `archivo/*` |
| `Contratos` | `role/gestion` | `Allow`, leer y guardar, `contratos/*` |
| `Difusion` | Depósito `disenos` | `Allow`, `"*"`, leer, todos sus archivos, si `StringEquals` etiqueta `permiso`: `difusion` |
| `Reservados` | Depósito `disenos` | `Deny`, `"*"`, leer, todos sus archivos, si `StringNotEquals` etiqueta `permiso`: `difusion` |
| `Lectura` | Depósito `contratos` | `Allow`, `role/gestion` y `role/guia`, leer, todos sus archivos |

**Algunos archivos:**

| Archivo | Etiqueta `permiso` | Otra cosa |
|---|---|---|
| `disenos/playa.jpg` | `difusion` | |
| `disenos/patio.jpg` | No tiene | |
| `contratos/hotel.pdf` | No tiene | Su lista de acceso le da `READ` a `AuthenticatedUsers` |
| `archivo/2026.zip` | No tiene | |

1. **Decidir los pedidos.** (a) Para cada uno, escribí el resultado y la línea o la lista que lo decide:

   | N.º | Quién | Qué pide |
   |---|---|---|
   | 1 | Sin cuenta | Leer `disenos/playa.jpg` |
   | 2 | `role/muestra` | Leer `disenos/patio.jpg` |
   | 3 | `role/guia` | Leer `disenos/playa.jpg` |
   | 4 | `role/guia` | Leer `contratos/hotel.pdf` |
   | 5 | `role/baul` | Leer `disenos/patio.jpg` |
   | 6 | `role/baul` | Borrar `archivo/2026.zip` |
   | 7 | Sin cuenta | Leer `contratos/hotel.pdf` |
   | 8 | `role/muestra` | Leer `contratos/hotel.pdf` |

   (b) El 5 y el 8 se rechazan hoy. Si mañana les suman a esas dos identidades un `Allow` para justo eso, ¿qué pasa con cada uno?

**Lo demás que hay hoy.** El bloqueo está prendido. La credencial de `role/muestra` dura 90 minutos. El registro anota las lecturas de `contratos`. Estos son **todos** los pedidos de cambio desde agosto:

- **C-1.** Que `role/baul` pueda borrar en `archivo` las copias de más de un año. Sin fecha de fin. **Aprobado.**
- **C-2.** Que nadie de afuera lea un diseño sin permiso de difusión. Sin fecha de fin. **Aprobado.**
- **C-3.** Prender el bloqueo mientras se revisan los contratos. Hasta el 31 de octubre de 2027. **Aprobado.**
- **C-4.** Que la credencial de `role/muestra` dure 90 minutos. Sin fecha de fin. **Aprobado.**

2. **Volver a lo decidido.** (a) Nombrá cada diferencia entre lo decidido y lo que hay. Para cada una, decí si vuelve o se queda, y por qué. (b) Clodomiro quiere empezar por apagar el bloqueo, porque C-3 ya venció. Si lo apaga hoy, sin tocar nada más, ¿quién llega a `hotel.pdf`, y qué dos piezas se juntan? (c) ¿En qué orden corregís? Decí, en cada lugar, quién llega a qué por culpa de eso, o qué trabajo se corta. (d) **Antes de comparar, anticipá:** con todo corregido, ¿cuáles de los ocho pedidos cambian de resultado, y a cuál? (e) Después de corregir, el comando dice «0 distintas, 0 sin comprobar». ¿Qué volviste a correr, y qué no te dice ese resultado?

**El contenedor.** El sitio corre en una máquina virtual y lee `/srv/sombrillas/disenos`. En `/srv/sombrillas` está también `contratos`. Le montaron el socket de Docker para mostrar si otro contenedor, `luces`, está andando. En la máquina, el grupo 990 es el que puede usar ese socket:

```json
{
  "Name": "muestra",
  "User": "10001:990",
  "Binds": ["/srv/sombrillas:/datos:ro", "/var/run/docker.sock:/var/run/docker.sock"],
  "NetworkMode": "bridge",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": ["ALL"],
  "SecurityOpt": ["no-new-privileges"],
  "ReadonlyRootfs": true,
  "Tmpfs": {"/tmp": "size=64m"},
  "Memory": 0,
  "PidsLimit": 100
}
```

Obdulia dice: «No corre como root y no tiene ninguna capability: con el socket no puede hacer nada grave».

3. **El contenedor y el código de un agente.** (a) ¿Qué límites se perdieron, y qué se montó de más? Para cada cosa, decí qué queda al alcance y qué opción cambiás. (b) ¿Es cierto lo que dice Obdulia? (c) Un agente escribe programas que arman presupuestos, y nadie los lee antes de correrlos. Ya los corren en una máquina virtual chica, con la carpeta `contratos` montada, aunque usan solo la lista de precios. Clodomiro dice: «Con la máquina virtual ya está resuelto». ¿Qué resuelve y qué no? ¿Alcanzaría con un contenedor?

**El registro del 10 de noviembre.** Está entero. Las lecturas de `contratos` se anotan desde el pedido de las 09:30:00; antes, no. Cada charla con el agente abre una sesión con su número:

| Hora | Quién | Desde | Pedido | `errorCode` |
|---|---|---|---|---|
| 08:47:13 | `user/clodomiro` | 203.0.113.211 | `PutBucketPolicy` sobre `contratos`: `Lectura` nombra también a `role/guia` | |
| 09:30:00 | `user/clodomiro` | 203.0.113.211 | `PutEventSelectors`: anotar las lecturas de `contratos` | |
| 10:12:36 | `assumed-role/guia/charla-77` | 198.51.100.93 | `GetObject`: leer `contratos/hotel.pdf` | |
| 10:14:02 | `assumed-role/guia/charla-77` | 198.51.100.93 | `GetObject`: leer `contratos/feria.pdf` | |
| 10:50:41 | `assumed-role/baul/semanal` | 198.51.100.93 | `DeleteObject`: borrar `archivo/2025.zip` | |

4. **El registro.** Dale un veredicto a cada frase, con el evento y el campo que la muestran o la contradicen, o con el dato que falta. Las que no se sostienen, escribilas de nuevo:

   1) «Entre las 10:12 y las 10:15, la sesión `charla-77` del agente leyó dos contratos».
   2) «Antes de las 09:30:00, el agente no había leído ninguno».
   3) «El programa de copias quiso borrar `2025.zip` y no pudo».
   4) «A las 08:47:13, con la identidad `user/clodomiro`, se cambió la política de `contratos`».
   5) «Esos dos contratos se los pidió Obdulia al agente».

**El contrato dice esto, y nada más sobre estos temas:** el taller vende por una tienda en línea lista para usar. El proveedor mantiene los sistemas donde funciona y los centros de datos; el taller decide qué datos de sus clientes guarda y quién tiene cuenta.

5. **El proveedor.** (a) Para cada tarea, decí de quién es, si se comprueba o se pide, con qué evidencia, y algo que esa evidencia no muestra. Si falta un dato, escribí la pregunta que harías: 1) decidir si se guarda la dirección de quien ya recibió su sombrilla; 2) actualizar los sistemas donde funciona la tienda; 3) controlar quién entra al centro de datos; 4) avisar, en un plazo, si alguien entró en los sistemas de la tienda. (b) Clodomiro dice: «Para comprobar la 2, probemos entrar en sus servidores». Contestale.
6. **Dos tramos anteriores.** **(a)** De *Seguridad de sistemas e identidad*: en una computadora del taller, el servicio `boletin` manda correos con una clave. Su unidad tiene esta línea, y hace una semana que está en un repositorio público:

   ```ini
   SetCredential=clave-correo:som_7c…
   ```

   Alguien borra la línea del repositorio y dice: «Listo». ¿Por qué no alcanza? ¿Qué línea va en su lugar, y quién puede leer el archivo que nombra? Escribí los pasos para cambiar la clave, en orden, y las dos pruebas del final. **(b)** De *Desarrollo de software y web*: el sitio recibe encargos. La prueba manda uno de 6 sombrillas y comprueba que conteste 303. Alguien toca el código y ahora se guarda siempre 1. La prueba sigue pasando. ¿Por qué? ¿Qué le agregás, y cómo comprobás que ahora sirve?

### Para comparar (B2)

**Datos de las preguntas 1 y 2.** Salieron de escribir estas políticas en archivos y correr el evaluador del laboratorio de la clase 8.

```text
Pedido   Hoy, y qué lo decide                Con todo corregido
1        no hay permiso                      permitido, Difusion
2        está prohibido, Reservados          permitido, LeerDisenos
3        permitido, Contestar y Difusion     permitido, Contestar y Difusion
4        permitido, Lectura                  no hay permiso
5        está prohibido, Reservados          permitido, Leer
6        permitido, Guardar                  no hay permiso
7        no hay permiso                      no hay permiso
8        no hay permiso                      no hay permiso

Si hoy se apaga el bloqueo, sin tocar nada más:
1        permitido, Difusion
8        permitido, la lista de acceso
A hotel.pdf le llega cualquiera con cuenta. Sin cuenta, no.
```

¿Acertaste? En cada diferencia, escribí qué línea leíste mal. **Hacelo antes de seguir leyendo.**

- **Decidir los pedidos.** **(a)** En el 1, el bloqueo tapa lo que `Difusion` le abre a cualquiera. En el 2 y el 5, `StringNotEquals` se cumple si la etiqueta no está, y `Reservados` nombra a todos: gana el `Deny`. En el 3, cualquiera de las dos líneas sostiene la respuesta; el bloqueo no frena a las identidades de la cuenta. En el 4 decide el depósito: la política del agente no nombra los contratos, y `Lectura` sí lo nombra a él. En el 6, `s3:*` incluye borrar. En el 7 y el 8, el bloqueo tapa la lista. **(b)** El 5 seguiría rechazado: `Reservados` lo prohíbe. El 8 pasaría: hoy nadie lo permite. Clases 2 y 5.
- **Volver a lo decidido.** **(a)** Son cinco, más una que hoy no se nota. `Lectura`: vuelve, nadie pidió sumar a `role/guia`, y rompe D3 y D5. `Guardar`: vuelve a guardar y nada más. C-1 aprueba borrar las copias de más de un año, y la línea permite todo sobre todas; hay que pedirlo de nuevo, con una forma de distinguir las viejas. `Reservados`: vuelve, se saca. C-2 habla de la gente de afuera, y la línea alcanza a todos: deja al sitio y a las copias sin los diseños. Lo que pide C-2 ya lo cumple `Difusion`. El bloqueo: vuelve a apagado, C-3 venció el 31 de octubre. Los 90 minutos: **se quedan**, C-4 está aprobado, vigente, dice eso y no rompe otra decisión; se actualiza lo decidido. La que no se nota es la lista de `hotel.pdf`, que el bloqueo tapa. **(b)** Cualquiera con una cuenta de AWS, de cualquier organización, y también todas las identidades del taller, como `role/muestra`. La lista le da lectura a `AuthenticatedUsers`, y el bloqueo es lo único que la tapa. Sacar la tapa la destapa. **(c)** Hoy no hay nada abierto a cualquiera. Primero `Lectura`: el agente lee contratos y los puede contar. Después `Guardar`: un programa puede borrar las copias. Vale al revés, con su motivo. Después `Reservados`, que corta el trabajo del sitio y de las copias. Al final, el bloqueo, y **solo después** de limpiar la lista de `hotel.pdf`. **(d)** Cambian el 1, el 2, el 4, el 5 y el 6. **(e)** Todas las filas, también las que ya daban bien. El resultado no dice nada de lo que no tiene fila, de lo que se leyó mientras el agente tuvo permiso, ni de lo que hace el proveedor. Clases 3, 4, 5 y 8.
- **El contenedor y el código de un agente.** **(a)** **Las órdenes:** el socket está montado, y el grupo del programa puede usarlo. Queda al alcance la máquina entera: Docker corre como root y cumple lo que le pidan. Se saca; si el sitio necesita saber de `luces`, un programa de la máquina lo escribe en un archivo, y ese archivo se monta en solo lectura. **La memoria:** con 0 no hay tope. Se pone uno, a partir de lo que se mida. **De más:** está montada toda `/srv/sombrillas`, y así el sitio puede leer los contratos. Se monta solo `disenos`, con `:ro`. **(b)** No. Las órdenes las cumple Docker, afuera del contenedor, y a él no lo frenan la cuenta ni las capabilities del programa. **(c)** Resuelve que el programa no comparta el kernel con la máquina, que es lo que un contenedor no resuelve: para código que escribe un agente y nadie lee, un contenedor no alcanza. No resuelve lo que le dieron: los contratos los lee igual. Se le monta solo la lista de precios. Clase 6.
- **El registro.** **1)** Lo muestra: los eventos de las 10:12:36 y las 10:14:02, los dos con `guia/charla-77` y sin `errorCode`. **2)** No se puede saber: hasta las 09:30:00, las lecturas de `contratos` no se anotaban, y el permiso estaba desde las 08:47:13. **3)** Lo contradice: el evento de las 10:50:41 no tiene `errorCode`. El pedido se cumplió. **4)** Lo muestra: `PutBucketPolicy`, con esa identidad y sin `errorCode`. Dice la identidad, no quién estaba en el teclado. **5)** No se puede saber: el registro muestra la sesión del agente, no quién le escribió. Haría falta un registro del propio agente, si lo guarda. Clase 7.
- **El proveedor.** **(a)** **1)** Del taller: decide qué guarda y hasta cuándo. Se comprueba mirando qué hay en la tienda; no muestra quién lo vio antes ni si queda en copias del proveedor. **2)** Del proveedor. Se pide; muestra lo que él afirma, no el sistema. **3)** Del proveedor. Se pide, por ejemplo, el informe de un auditor de afuera; no muestra lo que ese informe no miró ni lo que pasó después. **4)** Falta un dato. «Si alguien entra en los sistemas de la tienda, ¿nos avisan? ¿En cuánto tiempo y por dónde?» Hasta que contesten, no se da por hecho. **(b)** No. Se prueba solo lo propio: los archivos, las cuentas y las máquinas del taller. Entrar en los sistemas del proveedor no es comprobar. Se le pide, y se anota quién contestó y cuándo. Clase 1.
- **Dos tramos anteriores.** **(a)** La línea sigue en el historial y en las copias que otros bajaron, y la clave todavía sirve. En su lugar va `LoadCredential=clave-correo:/etc/boletin/clave-correo`, o una ruta parecida, con un archivo que lee solo root. Los pasos: emitir una nueva; ponerla en el archivo y reiniciar el servicio; retirar la vieja, sin esperar días, porque se expuso. Vale retirarla primero y dejar los correos parados un rato. Las pruebas: `boletin` manda con la nueva, y la vieja se rechaza. Seguridad de sistemas e identidad, clase 10. **(b)** Porque mira lo que contestó y no lo que quedó guardado. Se le agrega leer la base y comprobar que el encargo diga 6. Para saber si sirve, se corre con el código bueno, y pasa, y con el cambio, en una copia, y falla. Desarrollo de software y web, clase 8.
