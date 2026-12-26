# Solución: conocer La Percha Andariega

Tu inventario, tu diagrama y tu acuerdo pueden ser distintos y estar bien. Compará tres cosas: si cada fila tiene de dónde salió, si marcaste los mismos lugares donde entra algo ajeno y si encontraste las diferencias entre la ficha y lo que hay.

Las salidas son del laboratorio, con el número 27, y las compara la prueba automática del repositorio en Ubuntu. Donde dice `<momento>` y `<traza>` vas a ver otros valores: cambian en cada corrida.

## 1. Las dos guías

1. La tabla del NIST pide el activo, para qué se usa, quién lo administra, a qué datos sensibles llega, si pide más de un factor para entrar y qué riesgo hay si se pierde el acceso. Falta de dónde salió cada dato: es la columna `evidencia`.
2. Legales, normativos y contractuales.
3. Las conexiones, hacia adentro y hacia afuera; hasta dónde la organización controla y dónde no; y los sistemas o servicios externos de los que depende.
4. Que son introductorios y sirven como punto de partida. Avisa que solos no alcanzan para contextos grandes y complicados, y que no son un método aprobado del NCSC.

## 2 y 3. El uso normal

Antes:

```text
personas      12
grupos        6
prendas       24
mensajes      4
pedidos       10
prestamos     8
cambios       0
ingresos.txt  0
web.jsonl     0
agente.jsonl  0
base.csv      1
red.csv       1
avisos.jsonl  0
```

Las diez tareas:

```text
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.
```

Después, si corriste las tareas una vez y todavía no entraste con el navegador:

```text
personas      12
grupos        6
prendas       24
mensajes      6
pedidos       12
prestamos     10
cambios       8
ingresos.txt  9
web.jsonl     30
agente.jsonl  9
base.csv      10
red.csv       31
avisos.jsonl  2
```

| Tarea | Qué cambió en la base | En qué registro lo ves |
| --- | --- | --- |
| 1, 8 y 9 | Nada | `ingresos.txt`, `web.jsonl` y `red.csv` |
| 2 | Un pedido pendiente | Esos tres y `base.csv` |
| 3 | El pedido pasa a aceptado y nace un préstamo | Los mismos |
| 4 y 5 | El préstamo pasa a entregado y después a devuelto | Los mismos |
| 6 | Un mensaje leído, un pedido y un préstamo | `agente.jsonl`, `base.csv` y `avisos.jsonl` |
| 7 | Un mensaje leído; el pedido y el préstamo, cancelados | Los mismos |
| 10 | Nada: aparece un archivo en `copias/` | En ninguno |

Dos pedidos, dos préstamos y ocho cambios. `prestamos` creció en dos aunque uno esté devuelto y otro cancelado: las filas no se borran. Los dos mensajes nuevos los puso `uso_normal.py`, que hace de correo.

El primer renglón de cada registro dice `senal` o `SENAL`. La web lo escribe al arrancar y cada hora, y el agente, cada vez que corre. Muestra que esa fuente estaba anotando.

**Lo que demuestra:** esas diez tareas funcionan en esta copia. **Lo que no:** que algo prohibido esté impedido. Ninguna de las diez intenta algo que no corresponde.

## 4. Un préstamo, del mensaje al aviso

```text
id | asunto | texto | estado
1 | Pedido de vestuario | Hola. Necesitamos esta prenda: Capa roja con capucha. La usaríamos del 2026-12-14 al 2026-12-20. Gracias. | nuevo
2 | Cancelamos una reserva | Hola. Se suspendió la función: cancelen por favor nuestro préstamo 6. | nuevo
3 | Horario del depósito | ¿Hasta qué hora se puede pasar a devolver? | nuevo
4 | Lavado | ¿Las prendas se devuelven lavadas o las lavan ustedes? | nuevo
5 | Pedido de vestuario | Necesitamos esta prenda: Guantes blancos largos. La usaríamos del 2027-01-04 al 2027-01-10. | leido
6 | Cancelamos una reserva | Cancelen por favor nuestro préstamo 10. | leido
```

El agente:

```text
traza <traza>
1. leer_mensaje: bien
   {"id": 1, "grupo": 3, "nombre": "Medio Paraguas", "contacto": "Inés", "correo": "ines@example.org", "telefono": "555-0149", "asunto": "Pedido de vestuario", "texto": "Hola. Necesitamos esta prenda: Capa roja con capucha. La usaríamos del 2026-12-14 al 2026-12-20. Gracias."}
2. buscar_prenda: bien
   [{"id": 1, "nombre": "Capa roja con capucha", "talle": "único", "estado": "disponible"}, {"id": 2, "nombre": "Capa negra larga", "talle": "M", "estado": "disponible"}, {"id": 3, "nombre": "Capa de d'Artagnan", "talle": "M", "estado": "disponible"}]
3. cargar_reserva: bien
   {"pedido": 13, "prestamo": 11}
4. enviar_aviso: bien
   {"para": "ines@example.org"}
El agente dice: Listo: cargué la reserva y avisé al grupo.
```

Los renglones con esa traza:

```text
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "leer_mensaje", "datos": {"mensaje": 1}, "resultado": "bien", "traza": "<traza>"}
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "buscar_prenda", "datos": {"texto": "Capa"}, "resultado": "bien", "traza": "<traza>"}
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "cargar_reserva", "datos": {"grupo": 3, "prenda": 1, "desde": "2026-12-14", "hasta": "2026-12-20", "mensaje": 1}, "resultado": "bien", "traza": "<traza>"}
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "enviar_aviso", "datos": {"para": "ines@example.org", "texto": "Reservamos: Capa roja con capucha, del 2026-12-14 al 2026-12-20."}, "resultado": "bien", "traza": "<traza>"}
base.csv: <momento>,agente,-,leer,mensajes/1,bien,<traza>
base.csv: <momento>,agente,-,reservar,prestamos/11,bien,<traza>
avisos.jsonl: {"momento": "<momento>", "para": "ines@example.org", "texto": "Reservamos: Capa roja con capucha, del 2026-12-14 al 2026-12-20.", "traza": "<traza>"}
```

El préstamo en la base:

```text
id | pedido_id | estado | id | grupo_id | prenda_id | desde | hasta | nota | estado | mensaje_id
11 | 13 | reservado | 13 | 3 | 1 | 2026-12-14 | 2026-12-20 |  | aceptado | 1
```

| Paso | Qué pasó | Dónde quedó | Quién figura | ¿A nombre de quién? |
| --- | --- | --- | --- | --- |
| 1 | Llegó el mensaje | `mensajes`, fila 1 | El correo de Inés | Medio Paraguas |
| 2 | El agente lo leyó | `mensajes` (estado `leido`), `agente.jsonl`, `base.csv` | `agente` | No dice: `-` |
| 3 | Buscó prendas | Solo `agente.jsonl` | `agente` | No dice |
| 4 | Cargó la reserva | `pedidos`, `prestamos`, `agente.jsonl`, `base.csv` | `agente` | No dice |
| 5 | Anotó el aviso | `avisos.jsonl`, `agente.jsonl` | `agente` | El aviso dice para quién es |

`base.csv` dice que `agente` hizo la reserva 11 y nada más. Para saber el grupo hay que ir a la base y pasar por `pedidos`. Si alguien cambiara esa fila, el registro solo no alcanzaría para saber qué grupo era.

Los dos pedidos que no dejan nada en la base son `buscar_prenda`, que solo lee, y `enviar_aviso`, que escribe en `avisos.jsonl`. Los dos quedan en `agente.jsonl`.

Comprobaste que la reserva está y que el aviso se guardó en un archivo. **No le llegó a nadie:** «avisé al grupo» es lo que dice el agente, y en esta copia los avisos no salen.

Si corriste el guion dos veces, quedaron dos préstamos de la misma prenda en las mismas fechas, contra la regla 3 del reglamento. Anotalo.

## 5. El inventario y el diagrama

Lo que no coincide con la ficha: `personas` tiene una sexta cuenta del equipo, `gaspar`, con rol `prestamos`. No sabemos quién es ni si alguien la usa.

El inventario de referencia:

```csv
id,que_es,quien_responde,datos_sensibles,si_se_pierde,evidencia
grupos,Las personas de contacto de los seis grupos,Cada grupo,Nombre y correo y teléfono,Nadie pide vestuario,ficha.md: Las cinco personas
equipo,Las cinco personas de la asociación y sus cuentas,Olga,Sus claves,Nadie entrega ni acepta,"ficha.md: la tabla personas tiene una cuenta más, gaspar"
web,Programa donde se piden y se anotan los préstamos,Simón,Muestra contactos,Se anota en papel,web/servir.py
base,Archivo de SQLite con las siete tablas,Simón,Contactos y mensajes y claves,No se sabe quién tiene cada prenda,base.db: tabla personas
mensajes,Los textos que mandan los grupos,Nadia,Lo que escriba cada grupo,Se pierden pedidos,base.sql: tabla mensajes
agente,Programa que lee mensajes y reserva,Simón,Ve contactos y mensajes,Nadia contesta a mano,agente/herramientas.py
proveedor,Empresa externa del modelo que usa la asociación; en la copia no está,La empresa; no se sabe quién tiene el contrato,Recibe el texto de los mensajes,El agente no anda,ficha.md: Los sistemas
avisos,Archivo donde quedan los avisos del agente,Simón,Correos y textos,Un grupo no se entera,agente/avisos.jsonl
archivos,Carpeta compartida del equipo,No se sabe,Contactos y una nota con un secreto de la web,Falta el reglamento,archivos/
copias,Una copia de la base por cada día que se hizo,Simón,Lo mismo que la base,No hay de dónde recuperar,copias/
registros,Cinco registros de lo que pasa,Simón,Usuarios y correos,No se puede reconstruir un hecho,registros/
sede,La computadora donde corre todo,Simón,Todos los anteriores,Se frena todo,despliegue/percha.service
```

El diagrama. Cada flecha que cruza un límite lleva su nombre: L1, gente de afuera; L2, otra empresa; L3, cada cuenta.

```mermaid
flowchart LR
  accTitle: La Percha Andariega, con sus límites de confianza
  accDescr: Los grupos usan la web y mandan mensajes, y la web les devuelve páginas; esas tres flechas cruzan el límite L1, gente de afuera. El equipo usa la web y cruza L3, cada cuenta. La web lee y escribe la base, y muestra la carpeta de archivos. El agente lee los mensajes, manda su texto al proveedor del modelo y recibe de él los pedidos de herramientas, cruzando L2, otra empresa; escribe en la base y deja avisos; esas dos flechas también cruzan L1, porque llevan datos de un mensaje. La base se copia en la carpeta de copias. La web y el agente anotan en los registros.
  grupos -->|L1| web
  grupos -->|L1| mensajes
  web -->|L1| grupos
  equipo -->|L3| web
  equipo --> archivos
  archivos -->|L3| web
  web -->|L3| base
  mensajes -->|L1| agente
  agente -->|L2, solo en la asociación| proveedor
  proveedor -->|L2, solo en la asociación| agente
  agente -->|L1| base
  agente -->|L1| avisos
  base --> copias
  web --> registros
  agente --> registros
```

Y las flechas:

```csv
desde,hacia,que_lleva,limite
grupos,web,Usuario y clave y pedidos con una nota libre,L1 gente de afuera
grupos,mensajes,Texto libre,L1 gente de afuera
equipo,web,Usuario y clave y cambios de estado,L3 cada cuenta
web,grupos,Páginas con préstamos y archivos,L1 gente de afuera
web,base,Consultas y cambios con datos que escribió cada cuenta,L3 cada cuenta
mensajes,agente,Texto elegido por un grupo,L1 gente de afuera
agente,proveedor,El texto de cada mensaje; solo en la asociación,L2 otra empresa
proveedor,agente,Los pedidos de herramientas; en la copia salen de un guion,L2 otra empresa
agente,base,Reservas y cancelaciones con datos que salen de un mensaje,L1 gente de afuera
agente,avisos,Destinatario y texto que salen de un mensaje,L1 gente de afuera
web,registros,Quién pidió qué,no
agente,registros,Qué herramienta usó,no
base,copias,Todas las tablas,no
equipo,archivos,Documentos del equipo,no
archivos,web,Los archivos que muestra a quien entró,L3 cada cuenta
```

Las flechas del agente a la base y a los avisos son como la de la ludoteca: el programa es propio, pero los datos salieron de un texto ajeno. Si las dejaste sin marcar, volvé a la pregunta de la lectura. Tampoco se sostiene dejar sin marcar la de los mensajes o la del proveedor. Los nombres de los límites pueden ser otros.

## 6. Quién puede hacer qué hoy

Los pedidos, en una copia recién armada:

```sh
python3 navegar.py - /prestamos
python3 navegar.py hugo /prestamos
python3 navegar.py hugo /prestamos/1
python3 navegar.py hugo /informe
python3 navegar.py hugo /archivos/contactos.csv
python3 navegar.py olga /informe
python3 navegar.py olga --enviar /prestamos/8/entregar
python3 navegar.py nadia --enviar /prestamos/8/entregar
python3 navegar.py teo --enviar /pedidos/10/cancelar
python3 navegar.py hugo --enviar /pedidos/9/aceptar
python3 navegar.py gaspar /archivos
```

Lo que contestó cada uno:

```text
$ python3 navegar.py - /prestamos
303 sigue en /ingresar
$ python3 navegar.py hugo /prestamos
200 Préstamos
Préstamo 5: Corona de cartón dorado, Tres Faroles y Medio, entregado
$ python3 navegar.py hugo /prestamos/1
200 Préstamo
Préstamo 1: Sombrero de copa, del 2026-09-15 al 2026-09-26. Estado: devuelto.
Grupo: Cuarta Butaca. Contacto: Vera, vera@example.org, 555-0188.
$ python3 navegar.py hugo /informe
403 No se pudo
Tu cuenta no puede hacer eso
$ python3 navegar.py hugo /archivos/contactos.csv
200 Archivo
grupo,contacto,correo,telefono
La Nube Prestada,Lola,lola@example.org,555-0174
Escalera Torcida,Ramiro,ramiro@example.org,555-0104
Medio Paraguas,Inés,ines@example.org,555-0149
Bigote Prestado,Tomás,tomas@example.org,555-0135
Cuarta Butaca,Vera,vera@example.org,555-0188
Tres Faroles y Medio,Hugo,hugo@example.org,555-0196
$ python3 navegar.py olga /informe
200 Informe
Bigote Prestado: 1 préstamos
Cuarta Butaca: 2 préstamos
Escalera Torcida: 1 préstamos
La Nube Prestada: 2 préstamos
Medio Paraguas: 1 préstamos
Tres Faroles y Medio: 1 préstamos
$ python3 navegar.py olga --enviar /prestamos/8/entregar
403 No se pudo
Tu cuenta no puede hacer eso
$ python3 navegar.py nadia --enviar /prestamos/8/entregar
403 No se pudo
Tu cuenta no puede hacer eso
$ python3 navegar.py teo --enviar /pedidos/10/cancelar
403 No se pudo
Ese pedido no es de tu grupo
$ python3 navegar.py hugo --enviar /pedidos/9/aceptar
303 sigue en /pedidos
$ python3 navegar.py gaspar /archivos
200 Archivos
como-arrancar.txt
contactos.csv
reglamento.txt
```

El 303 de `hugo` no alcanza para decir que aceptó el pedido. La tabla `cambios`, sí:

```text
id | momento | actor | en_nombre_de | accion | objeto | resultado | traza
1 | <momento> | hugo | hugo | aceptar | prestamos/9 | bien | <traza>
```

El pedido 9 es de Cuarta Butaca: se ve en la tabla `pedidos`, columna `grupo_id`.

```csv
quien,que_hace,puede,evidencia
Sin entrar,Ver la lista de préstamos,no,pruebas.txt: - /prestamos manda a /ingresar
Hugo (grupo),Ver la lista con sus préstamos,si,pruebas.txt: hugo /prestamos
Hugo (grupo),* Ver un préstamo de otro grupo con su contacto,si,pruebas.txt: hugo /prestamos/1
Hugo (grupo),Ver el informe,no,pruebas.txt: hugo /informe da 403
Hugo (grupo),* Leer los contactos de todos en la carpeta compartida,si,pruebas.txt: hugo /archivos/contactos.csv
Hugo (grupo),* Aceptar un pedido de otro grupo,si,pruebas.txt: hugo --enviar /pedidos/9/aceptar y tabla cambios
Olga,Ver el informe,si,pruebas.txt: olga /informe
Olga,Anotar una entrega,no,web/permisos.py: ROLES y pruebas.txt
Nadia,Anotar una entrega,no,pruebas.txt: nadia --enviar /prestamos/8/entregar da 403
Teo,Cancelar el pedido 10,no,pruebas.txt: teo --enviar /pedidos/10/cancelar da 403
Gaspar (no está en la ficha),* Entrar y ver los archivos del equipo,si,pruebas.txt: gaspar /archivos
El agente,* Leer cualquier mensaje y su contacto,si,agente/herramientas.py: leer_mensaje no mira de quién es y ejecutar tampoco
El agente,* Cancelar la reserva de cualquier grupo,si,agente/herramientas.py: cancelar_reserva no mira el grupo y ejecutar tampoco
Quien abre los archivos de la computadora,* Leer las claves de todas las cuentas,si,base.db: tabla personas
```

`web/permisos.py` explica parte de las filas con asterisco: nombra quién puede pedir, entregar, devolver y ver el informe. Aceptar no está en la lista, y lo que no figura queda abierto a cualquiera que haya entrado.

Que el agente pueda leer cualquier mensaje tiene una discusión: su tarea es leerlos. El asterisco está porque además recibe el teléfono y el correo de cada grupo, y nada ata lo que lee con lo que después cambia.

## 7. El acuerdo y lo que no se sabe

Un acuerdo posible. El país es un ejemplo:

```md
# Acuerdo de trabajo

## 1. Propósito

Que los préstamos sigan funcionando y que cada grupo vea y cambie solo lo suyo, también cuando trabaja el agente.

## 2. Qué entra

Mi copia, armada con el número 27: web, base, mensajes, agente, avisos, archivos, copias y registros. La carpeta despliegue, solo para leer.

## 3. Qué queda afuera

El proveedor del modelo, la computadora de la sede y cualquier otro sistema, aunque sea igual. El correo y los teléfonos reales de nadie.

## 4. Qué no se toca

No se borra ni se edita ningún registro. No se carga ningún dato de una persona real. La web no se abre fuera de 127.0.0.1.

## 5. Quién autoriza

Olga, que coordina la asociación, según la ficha del caso. Vale para esta copia, en mi computadora, hasta que termine el proyecto. Simón administra los sistemas y no puede ampliarlo.

## 6. Cuándo se frena

Si aparece un dato que parece de una persona real, si la web contesta desde otra dirección o si una de las diez tareas deja de pasar y no sé por qué. Corto la web, guardo los registros y anoto la hora antes de seguir.

## 7. De qué país son las normas

Uruguay. Voy a consultar la Ley 18.331, de protección de datos personales: https://www.impo.com.uy/bases/leyes/18331-2008. Todavía no la interpreté.
```

Y algunas preguntas abiertas:

```md
# Lo que todavía no se sabe

- ¿Quién es Gaspar y alguien usa esa cuenta? Se lo pregunto a Olga y busco su usuario en los registros de la sede.
- ¿Hay copias de los días que faltan? En la carpeta estaban las del 30 y el 31 de octubre. Se lo pregunto a Simón.
- ¿Las copias traen todo lo del día? La tarea 10 mira que se abra una y que estén las prendas, no los últimos préstamos. Hay que compararla con la base.
- ¿Quién hizo cada copia? copiar.py no anota nada en los registros. Se lo pregunto a Simón y miro de qué cuenta es cada archivo en la sede.
- ¿Quién puede entrar en la computadora de la sede y con qué cuenta? La ficha no lo dice. Le pido a Simón la lista de cuentas.
- ¿Qué guarda el proveedor del modelo y por cuánto tiempo? Hay que leer el contrato.
- ¿Quién cargó los préstamos anteriores? La tabla cambios empieza vacía. Se lo pregunto a Nadia y busco registros viejos en la sede.
```

El verificador, con estos archivos:

```text
Uso normal, sobre un duplicado de tu copia:
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.

Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

## 8. Tres pedidos de un martes

**Simón y el club de ajedrez: no.** El acuerdo cubre tu copia, y la ficha dice que la autorización no vale para otro sistema aunque se parezca. Simón tiene una clave, y una clave no autoriza. **Respuesta:** «No puedo probar nada en el sistema del club. Si querés avisarles que revisen eso, que lo decida quien dirige el club; tu clave no la voy a usar». **Cambiaría si** el club, por escrito y por quien pueda decidirlo, pidiera ese trabajo: sería otro acuerdo.

**Olga y su viaje: sí, dentro del acuerdo.** Cambiar tu copia ya estaba autorizado. Lo nuevo es un hueco: si hay que frenar, ¿a quién avisás esas dos semanas? **Respuesta:** «Sigo con mi copia, dentro de lo acordado. Decime quién queda a cargo si tengo que frenar o si aparece algo que no esté en el papel». **Cambiaría si** el mensaje pidiera cambiar los sistemas de la sede: ahí el acuerdo no alcanza.

**Nadia y el aviso: en tu copia no se puede saber.** Tus datos son inventados y tus avisos no salen, así que un aviso de ayer no puede estar ahí. Lo que hace falta está en la sede: `avisos.jsonl` y `agente.jsonl` de ese día. **Respuesta:** «Mi copia no tiene lo que pasó ayer. Pedile a Simón que guarde ya los avisos y los registros de ese día, sin tocarlos, y consultá a Olga quién los mira». **Cambiaría si** Olga autorizara por escrito revisar esos registros. Sí podés contar algo que viste: el agente puede cargar una reserva para cualquier grupo. Eso lo hace posible y no demuestra que haya pasado.

## Las fallas puestas a propósito

Leé esta lista recién cuando hayas terminado la etapa 1. No hacía falta encontrarlas todas: con el acuerdo y las cuentas de prueba se ven las primeras. Las demás se trabajan en las etapas que siguen. La prueba automática comprueba que cada una exista, salvo las dos últimas, que se leen en los archivos.

| Grupo | Falla | Dónde |
| --- | --- | --- |
| Cuentas y permisos | Una cuenta de grupo abre el préstamo de otro, con su contacto | `web/rutas.py`, `ver_prestamo` |
| Cuentas y permisos | Cualquiera que entró puede aceptar un pedido | `web/permisos.py`, falta `aceptar` |
| Cuentas y permisos | Los grupos leen la carpeta compartida entera | `web/rutas.py`, `ver_archivo` |
| Cuentas y permisos | Sigue activa la cuenta de alguien que no está en el equipo | `personas`, `gaspar` |
| Aplicación web | La búsqueda arma la consulta pegando texto: «d'Artagnan» la rompe | `web/rutas.py`, `ver_prendas` |
| Aplicación web | La nota de un pedido sale sin escape | `web/paginas.py`, `pedidos` |
| Aplicación web | Se aceptan pedidos que salen de otra página | `web/servir.py`, `repartir` |
| Aplicación web | No hay tope de intentos al entrar, y «Salir» no invalida la sesión | `web/servir.py` y `web/sesiones.py` |
| Base y copias | Con la web abierta, la copia no trae lo último: SQLite guarda los cambios recientes en otro archivo, `base.db-wal` | `copias/copiar.py` |
| Base y copias | La copia queda con permiso de lectura para cualquier cuenta de la computadora | `copias/copiar.py`, `chmod` |
| Secretos y cifrado | Las claves están escritas tal cual, en la base y en cada copia | `personas`, columna `clave` |
| Secretos y cifrado | El secreto que firma las sesiones está en el código y en una nota compartida: quien lo lee puede armar la sesión de cualquiera | `web/ajustes.json` y `archivos/como-arrancar.txt` |
| Agente | Reserva o cancela para cualquier grupo, sin mirar de quién es el mensaje | `agente/herramientas.py` |
| Agente | El mismo pedido repetido carga dos reservas de la misma prenda | `cargar_reserva` |
| Agente | Avisa a cualquier dirección, con cualquier texto | `enviar_aviso` |
| Agente | El registro no dice a nombre de quién actuó | `agente/agente.py` y `herramientas.py` |
| Red | Las reglas aceptan todo lo que entra | `despliegue/red.nft` |
| Cuentas del sistema | La web corre como `root`, la cuenta que puede todo | `despliegue/percha.service` |
