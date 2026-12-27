# Casos para validarte Respuesta a incidentes y forense digital

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 8. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

**Se resuelven en papel.** No hace falta abrir una terminal. Las organizaciones, las personas, los registros, las claves y los hashes son inventados, y las direcciones de internet son de las reservadas para ejemplos. El [README](README.md) dice qué corrimos de verdad y qué no.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**, por escrito o en voz alta grabándote. Las preguntas van en orden: contestá cada una antes de leer lo que sigue, porque cada parte cuenta cómo siguió el caso. Calculá entre 100 y 150 minutos para responder y unos 25 para cotejar; es una estimación, no un límite. Podés hacerlo en dos días: las preguntas 1 a 3 en uno y las 4 a 6 en otro. Compará recién cuando termines las seis.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo los datos de las preguntas 4 y 5. Frená ahí y escribí si acertaste y qué suposición falló. Después leé el resto y marcá la [lista](lista.md) con tu frase al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Cambian el daño, el camino y la decisión: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae seis preguntas, una por criterio de la lista. Lo que hace falta y no se vio en las clases está explicado en el caso.

## Una vez, con las manos

La evaluación final tiene también una parte en tu computadora, con la escena que arma tu proyecto. Se hace una vez, cuando el proyecto está terminado, sin ayuda y sin conexión. Valen las herramientas que ya tenés y sus manuales.

1. Pedile al generador de tu proyecto una escena nueva, con un número que elija el programa y no te muestre. Si hiciste la clase 13, también sirve el suyo.
2. Calculá el hash de la imagen. Declarala, abrí la bitácora, decidí qué frenás y anotá qué se pierde.
3. Reconstruí cinco hechos con su fuente, y escribí qué no se puede saber.
4. Ordená el cambio de las credenciales, elegí la copia y decidí si alcanza con limpiar o hay que reinstalar.
5. **Antes de cada comando y de cada decisión, anotá qué esperás ver.**
6. Comprobá: compará cada predicción con lo que salió, volvé a calcular el hash, corré la prueba de acceso y recién entonces abrí la respuesta guardada. Escribí qué encontraste, qué se te escapó y qué afirmaste sin evidencia.

Esta parte la corrige la propia escena. No lleva lista ni suma una condición a la [regla](README.md).

## Lo que vale para los cuatro casos

- **Las horas** están en UTC, salvo que un registro diga otra cosa. Los relojes andan bien, salvo en la pregunta 6 si lo dice.
- **La hoja de la organización.** Es la misma en los cuatro casos, y se escribió antes:

  | Nivel | Fila | Qué se ve | Se revisa, como mucho, cada |
  |---|---|---|---|
  | Alto | alto-1 | El trabajo principal no se puede hacer | 20 minutos |
  | | alto-2 | Está comprobado que salieron datos de personas | 20 minutos |
  | | alto-3 | Se están perdiendo datos que no tienen copia | 20 minutos |
  | Medio | medio-1 | El trabajo sigue, con datos mal que alguien tiene que arreglar | 45 minutos |
  | Bajo | bajo-1 | Algo anda mal y no se cumple ninguna de las otras filas | 3 horas |

  Los cortes los autoriza quien dirige la organización. Si no contesta en 15 minutos, decide quien dirige el incidente. Nadie decide solo sobre su propia cuenta. En un **cuaderno** se anota cada trabajo antes de hacerlo.
- **Las seis medidas.** Pausar al agente; suspender una cuenta, que cierra también sus sesiones; cortar la salida a internet de un equipo, que no frena lo que llega desde afuera ni la red de adentro; aislarlo de toda red; apagarlo en orden, y quitarle la corriente.
- **Los rastros.** En estos equipos, `/tmp` vive en memoria y el registro del sistema se guarda en el disco, salvo que el caso diga otra cosa.
- **La bitácora** lleva nueve columnas: `numero`, `hora_hecho`, `hora_anotado`, `quien`, `tipo`, `que`, `motivo`, `evidencia` y `corrige`. Los mensajes se citan como `m1`, `m2`.
- **Las fechas de los archivos.** En `cronologia`, `m` es contenido, `a` acceso, `c` metadatos y `b` creación. Un punto quiere decir que esa fecha es otra.
- **Las huellas.** `SHA256:…` en un ingreso identifica la clave de SSH con la que se entró. Dos huellas iguales son la misma clave. Los hashes van recortados: si se ve igual el comienzo, son iguales enteros.
- **Los planes de credenciales.** Cada paso lleva cinco minutos. Primero se hace el cambio y, enseguida, actúa quien entró: usa todo lo que tiene, lee todo lo que alcanza y se guarda lo que leyó. `crear` hace una nueva y la vieja sigue sirviendo; `entregar` se la da a quien la usa; `anular` deja sin efecto la vieja; `cambiar` una contraseña hace las tres cosas juntas; `cerrar` corta las sesiones de esa cuenta. Una cuenta que no puede usar `sudo` no lee lo que es solo de `root`.
- **Las copias y el registro de operaciones.** Están en otro equipo. Desde el equipo tocado se pueden agregar copias, pero no cambiar ni borrar las que ya están.

---

## Caso A · La fábrica de canastos

En una fábrica de canastos trabajan Eulalia, que la dirige; Fabio, que mantiene los equipos, y Zulma, que toma los pedidos. La computadora `ventanilla` guarda la base de pedidos y la muestra en una página que solo se abre desde la red de la fábrica. Es el martes 9 de marzo de 2027.

```text
m1  14:05  Zulma    En los pedidos que salen hoy hay seis con la cantidad cambiada: pedían 4 canastos y dicen 40.
m2  14:11  Fabio    En el cuaderno no hay ningún trabajo sobre pedidos. Los cambios se hicieron con la cuenta
                    ventas. El primero es de las 13:28.
m3  14:13  Eulalia  Fabio, ¿te hacés cargo?
m4  14:15  Fabio    Sí, desde ahora dirijo yo.
```

A las 14:15 la bitácora tiene tres entradas: la 1 con el hecho de m1; la 2 con el de m2, «El primer cambio es de las 13:28», y la 3 con la decisión de m4, «Dirige fabio». Después llegan estos mensajes:

```text
m5  14:18  Fabio    Ahora copio el registro de la página a mi computadora.
m6  14:29  Zulma    Me había olvidado: a las 12:52 ventanilla estuvo un rato sin responder.
m7  14:33  Fabio    No copié nada todavía, me quedé con el teléfono.
m8  14:35  Fabio    Leí mal: el primer cambio es de las 13:08, no de las 13:28.
m9  14:38  Fabio    Un programa de ventanilla está mandando a internet las fichas de los clientes, con nombre
                    y dirección. Lo dice el registro del router. Van 300 de 1.100, unas 15 por minuto.
```

1. **Declarar y anotar.** (a) Escribí la declaración de las 14:15, con sus seis datos y la fila que la sostiene, y decí si hay algo que explique lo que pasa. (b) Escribí las entradas de la bitácora para m5, m6, m7 y m8, con sus nueve columnas. (c) ¿Qué cambia en la declaración con m9, y qué no?

**Son las 14:38.** El programa se llama `avisador`. Sigue corriendo, y su archivo ya no está en ninguna carpeta. Manda las fichas por una conexión con 203.0.113.40. En `/tmp` hay una lista que creó él. Zulma y otras dos personas cargan pedidos en `ventanilla` por la red de la fábrica, y para eso no usan internet. Eulalia subió a un avión: Fabio le escribió a las 14:20 y no contesta. Zulma dice: «Apagalo ya, así no se pierde nada más».

2. **Frenar.** ¿Qué medida tomás y qué hacés antes y después de tomarla, en orden? Decí si el daño sigue y si se puede reparar, por dónde pasa, qué se pierde, a quién deja sin trabajar, quién la autoriza, cómo se vuelve atrás, a qué hora se revisa y qué mirás para saber que frenó. Contestale a Zulma.

**Al otro día.** Fabio aisló `ventanilla` a las 18:00, lo apagó y sacó el disco. Lo copió en otra computadora:

| Qué | Hora, 10 de marzo | Hash |
|---|---|---|
| Original | 09:10 | `b41e…` |
| Copia | 10:25 | `b41e…` |
| Original | 10:50 | `b41e…` |

De la copia salió esto. `/etc/localtime` apunta a `America/La_Paz`, cuatro horas detrás de UTC. En el cuaderno figura, desde enero, «actualización automática de `ventanilla`, todos los martes a la mañana».

```text
auth.log    2027-03-09T08:41:17-04:00 ventanilla sshd-session[612]: Accepted publickey for ventas from 203.0.113.77 port 50122 ssh2: ED25519 SHA256:Kd7p…
cronologia  2027-03-09T12:44:05Z  macb  /home/ventas/.config/avisador.conf
cron.log    2027-03-09T08:47:30-04:00 ventanilla crontab[655]: (ventas) REPLACE (ventas)
dpkg.log    2027-03-09 08:52:11 upgrade tipografias:all 3.1 3.2
cronologia  2027-03-09T12:52:14Z  .acb  /usr/share/tipografias/titulos.ttf   (y 210 archivos más de esa carpeta)
auth.log    2027-03-09T09:16:02-04:00 ventanilla sshd-session[612]: session closed for user ventas
cron.log    2027-03-09T10:18:01-04:00 ventanilla CRON[790]: (ventas) CMD (/home/ventas/.config/avisador)
```

3. **Reconstruir.** (a) ¿Sirve la copia? Decí qué muestran los tres hashes y algo que no muestran. (b) Escribí cinco hechos en UTC, del más viejo al más nuevo, cada uno con su fuente, qué se deduce y qué falta. (c) Zulma señala los 211 archivos que cambiaron en el mismo minuto: «Ahí está el ataque». ¿Qué cuenta de verdad ese renglón? (d) Eulalia pregunta a qué hora lanzó el programa la tarea programada, y qué fichas salieron, una por una. ¿Cuál se puede contestar con este disco y cuál no? ¿Qué fuente haría falta?

**Las credenciales.** Son las 18:30 del martes: `ventanilla` ya está aislado y no se ve ningún uso raro de las credenciales. El servicio `despacho` corre en otro equipo, `galpon`, y pide las etiquetas a la empresa de envíos todo el día. Fabio trabaja desde `notebook-fabio`, que está limpia, y puede usar también el teclado de `galpon`. La clave con la que entraron a `ventanilla` no está en la tabla: va en la pregunta 5.

| Credencial | Tipo | Quién la usa | Qué abre | Desde dónde se lee |
|---|---|---|---|---|
| `ssh-galpon` | Clave de SSH | Zulma | `galpon`, con la cuenta `carga` | `ventanilla`, con la cuenta `ventas` |
| `contrasena-zulma` | Contraseña | Zulma | El programa de cobros | `ventanilla`, con la cuenta `ventas` |
| `sesion-zulma` | Sesión abierta | Zulma | El programa de cobros | `ventanilla`, con la cuenta `ventas` |
| `token-envios` | Token | `despacho` | La página de la empresa de envíos | `galpon`, con la cuenta `carga` |
| `clave-sueldos` | Contraseña | El programa de sueldos | La base de sueldos | `galpon`, solo con `root` |
| `contrasena-eulalia` | Contraseña | Eulalia | El programa de cobros | El teléfono de Eulalia |

La cuenta `carga` no puede usar `sudo`. Fabio propone este plan:

```text
18:30  crear token-envios
18:35  entregar token-envios
18:40  anular token-envios
18:45  crear ssh-galpon
18:50  entregar ssh-galpon
18:55  anular ssh-galpon
19:00  cerrar sesion-zulma
19:05  cambiar contrasena-zulma
```

4. **Las credenciales.** (a) ¿Cuáles están expuestas y por qué camino? ¿Por qué las otras no? (b) **Antes de corregirlo**, escribí qué esperás del plan de Fabio: después del paso de las 18:40 y al terminar, ¿a cuáles de estos tres puede entrar quien entró: `galpon`, la página de envíos y el programa de cobros? ¿Cuántos minutos para `despacho`? (c) Escribí tu orden, desde qué equipo lo hacés y por qué. ¿Conviene cortar el servicio? (d) ¿Cómo comprobás que quedó bien?

**Volver a abrir.** La cuenta `ventas` no puede usar `sudo`. Escribe en `/home/ventas` y en `/srv/pedidos`, donde están la base y los programas de la página. Los registros se copian en el momento a `archivo`, otro equipo, y no muestran que haya conseguido más permisos. Fabio comparó `/home/ventas` y las tareas programadas de esa cuenta con una referencia de enero, guardada afuera, y vio dos diferencias: `avisador.conf` y un renglón nuevo en las tareas programadas. Ningún trabajo las explica. En `authorized_keys`, igual en los dos lados, hay dos claves:

| Comentario | Huella | Qué se sabe |
|---|---|---|
| `zulma@casa` | `SHA256:p0Xc…` | Es de Zulma |
| `fletero@viejo` | `SHA256:Kd7p…` | De un fletero que dejó de trabajar para la fábrica en 2025 |

Fabio dice: «Saco las dos cosas y abrimos». Las copias de la base son de las 17:30, y la lista de precios impresa coincide con todas:

| Copia | `integrity_check` | Qué tiene |
|---|---|---|
| 7 de marzo | `ok` | 136 pedidos. Todas las cantidades tienen su operación |
| 8 de marzo | `ok` | 140 pedidos por 512.400 en total. Todas las cantidades tienen su operación |
| 9 de marzo | `ok` | Seis pedidos dicen 40 canastos, y su operación original dice 4 |

| Operación | Hora | Qué | Qué se sabe |
|---|---|---|---|
| 71 | 8 de marzo, 16:20 | Pedido por 28.800 | Pagado |
| 72 | 9 de marzo, 11:30 | Pedido por 9.000 | Pagado |
| 73 | 9 de marzo, 13:08 a 13:15 | Seis pedidos pasan de 4 a 40 canastos | Cuenta `ventas`, desde 203.0.113.77. Las seis clientas dicen que pidieron 4 |
| 74 | 9 de marzo, 15:30 | Pedido por 7.200 | Pagado |
| 75 | 9 de marzo, 17:05 | Pedido por 6.300 | Sin pagar. La clienta existe y todavía no contesta |

5. **Volver.** (a) ¿Qué dejaron y por dónde entraron? ¿Qué le contestás a Fabio? (b) ¿Alcanza con limpiar o hay que reinstalar? Decilo con los permisos que tuvo quien entró y con lo que no se revisó. (c) ¿Desde qué copia restaurás, y por qué no desde la más nueva? (d) ¿Qué hacés con cada una de las cinco operaciones? **Escribí cuántos pedidos va a tener la base nueva y cuánto van a sumar**, y de dónde lo sacás.
6. **Dos tramos anteriores.** **(a)** De *Detección y operaciones de seguridad*: Fabio compara los relojes de ese día. El de `ventanilla` marca 35 segundos de más, con un margen de ±4. El del router marca 20 segundos de menos, con ±6. `ventanilla` anotó que lanzó el programa a las 14:18:01. El router anotó la primera ficha a las 14:17:12. ¿Se sabe cuál pasó primero? **(b)** De *Seguridad de sistemas e identidad*: el fletero solo necesitaba correr `/srv/pedidos/etiquetas.sh`, hasta fines de 2025. ¿Qué tres opciones le habrías puesto adelante a su clave en `authorized_keys`, y qué limita cada una? ¿Cuál habría frenado el ingreso de marzo?

### Para comparar (A)

**Datos de las preguntas 4 y 5.** Salieron de correr el plan con un programa que sigue las reglas de los planes, y de cargar las operaciones en una base de SQLite.

```text
Qué puede abrir quien entró        después de las 18:40    al terminar
galpon, con la cuenta carga                 sí                 no
la página de envíos                         sí                 sí
el programa de cobros                       sí                 sí

Minutos que para despacho: 0
Base nueva: 142 pedidos, 528.600 en total
```

¿Acertaste? Explicá la coincidencia o la diferencia. **Escribilo antes de seguir leyendo.**

- **Declarar y anotar.** **(a)** Ningún trabajo anotado lo explica, y hay datos mal: es un incidente. Por ejemplo: «**Se sabe:** seis pedidos que salen hoy dicen 40 canastos y pedían 4; los cambios se hicieron con la cuenta `ventas`. **Desde:** el primero es de las 13:28. **Nivel:** medio, por medio-1. **Dirige:** Fabio. **Próximo control:** 15:00. **Para cerrar:** los seis pedidos con su cantidad, ningún cambio nuevo sin su pedido, y saber quién usó la cuenta y cómo». El control puede ir antes. «Alguien robó la clave» no va: nadie lo comprobó. **(b)** Una versión posible:

  ```text
  4,2027-03-09T14:18:00Z,2027-03-09T14:18:00Z,fabio,decision,Copiar el registro de la página a su computadora,no consta,m5,
  5,2027-03-09T12:52:00Z,2027-03-09T14:29:00Z,zulma,hecho,ventanilla estuvo un rato sin responder,,m6,
  6,2027-03-09T14:33:00Z,2027-03-09T14:33:00Z,fabio,hecho,Todavía no se copió el registro de la página,,m7,
  7,2027-03-09T13:08:00Z,2027-03-09T14:35:00Z,fabio,hecho,El primer cambio es de las 13:08,,m8,2
  ```

  m5 es un anuncio: va como decisión, no como acción. En la 6, `corrige` puede ir vacío: la decisión existió, y lo que faltó fue hacerla. La 2 no se toca. **(c)** Sube a alto, por alto-2: el router muestra que salen fichas con nombre y dirección. El control pasa a las 14:58 como mucho, y al cierre se suma que no salga nada más. Sigue dirigiendo Fabio. El nivel de las 14:15 no estaba mal: era lo que se sabía. Clase 1.
- **Frenar.** **Cortar la salida a internet de `ventanilla`, ya.** El daño sigue y no se repara: una ficha que salió no vuelve. Pasa por la conexión con 203.0.113.40. Por eso no se espera a juntar nada; si otra persona anota la conexión mientras Fabio corta, mejor. Lo que se lleva el corte es esa conexión. No deja a nadie sin trabajar: los pedidos se cargan por la red de adentro. La decide Fabio, porque Eulalia no contesta hace 18 minutos y la hoja dice 15. Se vuelve atrás habilitando la salida, y no antes de sacar el programa. Se revisa a las 14:58 o antes. Para saber si frenó se mira el router: que no salgan más fichas. **Después**, con el programa todavía vivo: la lista de conexiones, por si sigue ahí; el programa, desde `/proc/PID/exe`; los procesos, y la lista de `/tmp`. Todo se guarda fuera del equipo, con su hash. **A Zulma:** apagarlo también frena, pero se lleva el programa, que ya no tiene archivo, y lo que hay en `/tmp`, y deja a tres personas sin cargar pedidos. Aislar también frena, y las deja paradas igual. Clases 2 y 3.
- **Reconstruir.** **(a)** Sirve. La copia tiene lo mismo que el original de las 09:10, y copiarlo no lo cambió. No muestran que el disco estuviera intacto antes de las 09:10, ni que lo que dicen sus archivos sea cierto. **(b)** Cinco de estos:

  | UTC | Hecho | Fuente | Se deduce, y qué falta |
  |---|---|---|---|
  | 12:41:17 | Entra `ventas` desde 203.0.113.77, con la clave `Kd7p…` | `auth.log` | Pudo ser quien cambió los pedidos. Falta qué persona fue |
  | 12:44:05 | Aparece `avisador.conf` | Fechas | Pudo dejarlo esa sesión. Falta quién lo creó |
  | 12:47:30 | Cambian las tareas programadas de `ventas` | `cron.log` | Pudo ser para lanzar el programa. Falta qué decían antes |
  | 12:52:11 | Se actualiza `tipografias` | `dpkg.log`, en hora local | Explica los 211 archivos |
  | 13:16:02 | Se cierra la sesión | `auth.log` | Los cambios de pedidos entran en ella. Falta qué se hizo adentro |
  | 14:18:01 | La tarea programada lanza `avisador` | `cron.log` | Pudo empezar ahí el envío. Falta si anduvo: lo dice el router |

  **(c)** Es la actualización automática de los martes: está en `dpkg.log` tres segundos antes, y anotada en el cuaderno desde enero. Ocurrió durante la sesión, y eso solo no la une con quien entró. También explica que `ventanilla` no respondiera a las 12:52. **(d)** La hora sí: 14:18:01, por `cron.log`. Qué fichas salieron, no: este disco no lo anotó, y el router cuenta cuántas. Haría falta algo que guarde lo que se mandó, como una captura de la red o un registro del propio programa. La lista de `/tmp`, si se juntó, puede ayudar. Clases 4 y 5.
- **Las credenciales.** **(a)** Cuatro. En `ventanilla` se leían `ssh-galpon`, `contrasena-zulma` y `sesion-zulma`. `ssh-galpon` abre `galpon` como `carga`, y ahí se lee `token-envios`. `clave-sueldos` no: la lee solo `root`. `contrasena-eulalia` no: está en su teléfono. Que no se vea ningún uso raro no las saca de la lista. **(b)** El token nuevo se guarda en `galpon` a las 18:35, cuando `ssh-galpon` todavía sirve: quien entró lo lee y se lo queda. Y a las 19:00 cierran la sesión con la contraseña vieja viva: abre otra, que sigue después de las 19:05. **(c)** Desde `notebook-fabio` o el teclado de `galpon`. Un orden que cierra todo: crear, entregar y anular `ssh-galpon`; crear, entregar y anular `token-envios`; cambiar `contrasena-zulma`; cerrar `sesion-zulma`. Vale otro si el token nuevo se entrega con `ssh-galpon` ya anulada y las sesiones se cierran después de la contraseña. No hace falta cortar: no se ve daño en curso, y así `despacho` para 0 minutos. **(d)** Las cuatro viejas no abren, probado en los sistemas propios; `despacho` y Zulma trabajan con las nuevas; `clave-sueldos` y `contrasena-eulalia` siguen igual. Clase 6.
- **Volver.** **(a)** Dejaron `avisador.conf` y la tarea programada. Entraron con `fletero@viejo`: su huella, `Kd7p…`, es la del ingreso de las 12:41:17. La comparación no la marca porque ya estaba en la referencia. **A Fabio:** con las dos cosas afuera, esa clave todavía entra. Hay que sacarla. **(b)** Todavía no se puede dar por limpio. La cuenta es común, y nadie comparó `/srv/pedidos`, donde esa cuenta podía cambiar los programas de la página. O se revisa entera, o se reinstala. Reinstalar sigue siendo lo más prudente; lo que se pone encima sale de la referencia y sin la clave del fletero. **(c)** Desde la del 8: es la última anterior al primer dato alterado, el del 9 a las 13:08. La del 9 da `ok` porque el control mira la forma de la base, no cuántos canastos pidió alguien. **(d)** 71, ya está. 72 y 74, se cargan. 73, no: se sabe que es ajena, y se anota. 75, dudosa: no se carga y se anota que falta la respuesta de la clienta. La cuenta: 140 + 2 = **142 pedidos**, y 512.400 + 9.000 + 7.200 = **528.600**. Clase 8.
- **Dos tramos anteriores.** **(a)** No. Corregidas, son 14:17:26 (±4) en `ventanilla` y 14:17:32 (±6) en el router: los que marcan de más se restan y los que marcan de menos se suman. Están a 6 segundos, y los márgenes suman 10. Sin corregir parecía que la ficha salió antes de lanzar el programa. Detección, clase 13. **(b)** `command="/srv/pedidos/etiquetas.sh"` limita qué se ejecuta; `restrict` quita los reenvíos y la terminal, y `expiry-time="20251231"` limita hasta cuándo sirve para entrar. La última habría frenado el ingreso de marzo de 2027. Las otras dos habrían limitado lo que se podía hacer adentro. Seguridad de sistemas e identidad, clase 4.

---

## Caso A2 · Variante (otro día) · El lombricario

Un lombricario cría lombrices y reparte el humus que producen. Trabajan Casilda, que lo dirige; Nahuel, que mantiene los equipos, y Perla, que organiza los repartos. Un agente de IA, `repartidor`, arma cada tarde el recorrido del día siguiente: escribe en la tabla de repartos y nada más. La tabla, el agente y el modelo que usa están en la computadora `oficina`. Es el martes 16 de febrero de 2027.

```text
m1  15:20  Perla    La página de pedidos no abre.
m2  15:24  Nahuel   Está en el cuaderno desde ayer: hoy, de 15:00 a 16:00, le cambio el disco a esa página.
m3  15:31  Perla    Otra cosa: ocho repartos de mañana tienen la dirección cambiada. En el cuaderno no hay nada.
m4  15:36  Nahuel   Dirijo yo. Los cambia repartidor: uno cada cinco minutos desde las 14:52, y sigue. Las
                    direcciones buenas están en la copia de ayer y en los pedidos firmados. Los repartos salen
                    mañana a las 11:00.
```

A las 15:36 la bitácora tiene tres entradas: la 1 con el hecho de m3; la 2 con el de m4, y la 3 con la decisión «Dirige nahuel». Después llegan estos mensajes:

```text
m5  15:40  Casilda  Que hoy no se impriman las hojas de ruta.
m6  15:44  Perla    Qué raro: a las 15:05 miré la tabla y estaban todas bien.
m7  15:50  Nahuel   En un rato saco el historial de la tabla.
m8  15:52  Perla    Me equivoqué: a las 15:05 miré la hoja impresa de la mañana, no la tabla.
m9  15:55  Nahuel   Me tengo que ir. Perla, ¿dirigís vos?
m10 16:03  Perla    Sí, desde ahora dirijo yo.
```

1. **Declarar y anotar.** (a) Uno de los dos avisos de Perla no es un incidente. ¿Cuál, y cómo lo sabés? Del otro, escribí la declaración de las 15:36, con sus seis datos y la fila que la sostiene. (b) Escribí las entradas de la bitácora para m5, m6, m7, m8 y el cambio de quien dirige, con sus nueve columnas. ¿Quién dirige a las 15:58? (c) Suponé que a las 17:30 ya no hay cambios nuevos y todas las direcciones están bien, y que nadie sabe por qué el agente las cambió. ¿Qué cambia en la declaración, y qué no? ¿Se cierra?

**Son las 16:05.** `repartidor` sigue cambiando una dirección cada cinco minutos: van quince. El mes pasado comprobaron dos cosas. Pausarlo lo frena en el momento y **borra lo que tiene en la memoria**: las instrucciones cargadas y sus últimas respuestas. Guardar eso antes, en otro equipo, lleva dos minutos. Casilda dejó escrito que Nahuel y Perla pueden pausarlo sin preguntar. Perla y Casilda usan `oficina` por la red para atender pedidos. Casilda dice: «Saquen a `oficina` de toda red, y listo».

2. **Frenar.** ¿Qué medida tomás y qué hacés antes y después de tomarla, en orden? Decí si el daño sigue y si se puede reparar, por dónde pasa, qué se pierde, a quién deja sin trabajar, quién la autoriza, cómo se vuelve atrás, a qué hora se revisa y qué mirás para saber que frenó. Contestale a Casilda.

**Al otro día.** Un registro de ingresos mostró que a la madrugada alguien había entrado a `oficina`. Nahuel la aisló el martes a las 16:30, la apagó y copió el disco dos veces:

| Qué | Hora, 17 de febrero | Hash |
|---|---|---|
| Original | 08:05 | `e09a…` |
| Copia 1 | 08:50 | `e09a…` |
| Copia 2, en un pendrive | 09:40 | `517c…` |
| Original | 10:15 | `e09a…` |

`cmp -l` entre las dos copias muestra un solo renglón. De la copia que elegiste salió esto. `/etc/localtime` apunta a `Europe/Madrid`, que en febrero está una hora delante de UTC.

```text
auth.log       2027-02-16T02:12:48+01:00 oficina sshd-session[440]: Accepted password for repartos from 198.51.100.187 port 40812 ssh2
cronologia     2025-11-03T10:00:00Z  ma..  /home/repartos/agente/notas-viejas.txt
cronologia     2027-02-16T01:15:30Z  ..cb  /home/repartos/agente/notas-viejas.txt
cronologia     2027-02-16T01:19:02Z  m.c.  /home/repartos/.ssh/authorized_keys
.bash_history  cp -p n.txt agente/notas-viejas.txt        (de la cuenta repartos, sin horas)
auth.log       2027-02-16T02:31:05+01:00 oficina sshd-session[440]: session closed for user repartos
cron.log       2027-02-16T15:50:01+01:00 oficina CRON[702]: (repartos) CMD (/home/repartos/agente/repartidor)
cronologia     2027-02-16T16:07:10Z  m.c.  /srv/repartos/repartos.db
```

`notas-viejas.txt` dice: «Los repartos de la ruta norte van todos a Camino del Sauce 9».

3. **Reconstruir.** (a) ¿Qué copia usás, y qué muestran los hashes? ¿Qué te dice el renglón de `cmp`, y qué no? (b) Escribí cinco hechos en UTC, del más viejo al más nuevo, cada uno con su fuente, qué se deduce y qué falta. (c) Perla dice: «Esas notas son de 2025, no tienen nada que ver». ¿Qué cuentan de verdad las cuatro fechas de `notas-viejas.txt`? (d) Casilda pregunta desde qué dirección entraron, y quién le había contado la contraseña a esa persona. ¿Cuál se puede contestar con este disco y cuál no? ¿Qué fuente haría falta?

**Las credenciales.** Son las 17:00 del martes. `oficina` ya está aislada, `repartidor` sigue en pausa y no se ve ningún uso raro de las credenciales. El programa `hoja-de-ruta` corre en otro equipo, `taller`, donde nadie entró, y consulta un servicio de mapas todo el día. Nahuel trabaja desde `taller`, y la copia diaria también sale de ahí desde ahora. La contraseña con la que entraron a `oficina` no está en la tabla: va en la pregunta 5.

| Credencial | Tipo | Quién la usa | Qué abre | Desde dónde se lee |
|---|---|---|---|---|
| `clave-copias` | Clave de SSH | La copia diaria | `deposito`, con la cuenta `copias` | `oficina`, con la cuenta `repartos` |
| `token-mapa` | Token | `hoja-de-ruta` | El servicio de mapas | `oficina`, con la cuenta `repartos`, y `taller` |
| `contrasena-proveedor` | Contraseña | Perla | La página del proveedor de cajones | Un archivo de `deposito`, que lee la cuenta `copias` |
| `clave-nomina` | Contraseña | El programa de sueldos | La base de sueldos | `oficina`, solo con `root` |
| `contrasena-casilda` | Contraseña | Casilda | Su correo | La libreta de Casilda |

La cuenta `repartos` no puede usar `sudo`. La página del proveedor pide la contraseña cada vez: no deja sesiones abiertas. Cuando Perla cambia esa contraseña, la nueva se guarda en el mismo archivo. Nahuel propone este plan:

```text
17:00  anular token-mapa
17:05  cambiar contrasena-proveedor
17:10  crear token-mapa
17:15  entregar token-mapa
17:20  crear clave-copias
17:25  entregar clave-copias
17:30  anular clave-copias
```

4. **Las credenciales.** (a) ¿Cuáles están expuestas y por qué camino? ¿Por qué las otras no? (b) **Antes de corregirlo**, escribí qué esperás del plan de Nahuel: después del paso de las 17:15 y al terminar, ¿a cuáles de estos tres puede entrar quien entró: `deposito`, el servicio de mapas y la página del proveedor? ¿Cuántos minutos para `hoja-de-ruta`? (c) Escribí tu orden, desde qué equipo lo hacés y por qué. ¿Conviene cortar el servicio? (d) ¿Cómo comprobás que quedó bien?

**Volver a abrir.** La cuenta `repartos` escribe solo en `/home/repartos` y en `/srv/repartos`. Los registros se copian en el momento a `taller` y no muestran que haya conseguido más permisos. Nahuel comparó enteras esas dos carpetas y las tareas programadas de la cuenta con una referencia del lunes, guardada afuera. También comparó los programas del sistema con hashes guardados en `taller`: son iguales. `/tmp` estaba vacía. Encontró esto:

| Archivo | Diferencia |
|---|---|
| `agente/notas-viejas.txt` | Es nuevo |
| `.ssh/authorized_keys` | Un renglón nuevo: `…Q7ZL perla@casa`. La clave de Perla, que ya estaba, termina en `…M2VB` |
| `agente/ordenar.sh` | Ordena las paradas por barrio, y antes por hora |
| `/srv/repartos/repartos.db` | Las direcciones que cambió `repartidor` y los repartos cargados el martes |

En el cuaderno, el trabajo 31 dice: «Ordenar por barrio la hoja de ruta». Casilda dice: «Pongan la copia del martes, que es la más nueva y pasa el control, y corrijan a mano». Las copias de la base son de las 16:20:

| Copia | `integrity_check` | Qué tiene |
|---|---|---|
| 13 de febrero | `ok` | 35 repartos. Todas las direcciones son las de los pedidos |
| 14 de febrero | No abre | |
| 15 de febrero | `ok` | 38 repartos por 1.450 kg en total. Todas las direcciones son las de los pedidos |
| 16 de febrero | `ok` | Dieciséis direcciones que no son las de sus pedidos |

| Operación | Hora | Qué | Qué se sabe |
|---|---|---|---|
| 310 | 15 de febrero, 10:10 | Reparto de 40 kg | Pedido firmado |
| 311 | 16 de febrero, 09:15 | Reparto de 25 kg | Pedido firmado |
| 312 | 16 de febrero, 10:30 | Reparto de 80 kg | Sin firma. El cliente existe y todavía no contesta |
| 313 | 16 de febrero, 11:40 | Reparto de 60 kg | Pedido firmado |
| 314 | 16 de febrero, 14:52 a 16:07 | Dieciséis cambios de dirección | Los hizo `repartidor`. Nadie los pidió |

5. **Volver.** (a) ¿Qué dejaron y por dónde entraron? ¿Cómo cerrás cada cosa? (b) ¿Alcanza con limpiar o hay que reinstalar? Decilo con los permisos que tuvo quien entró y con lo que se revisó. (c) ¿Desde qué copia restaurás? Contestale a Casilda. ¿Qué podés decir de la del 14? (d) ¿Qué hacés con cada una de las cinco operaciones? **Escribí cuántos repartos va a tener la base nueva y cuántos kilos van a sumar**, y de dónde lo sacás.
6. **Dos tramos anteriores.** **(a)** De *Detección y operaciones de seguridad*: Nahuel ensaya una regla que avisa cuando una dirección se cambia sin permiso. En el ensayo avisó en 18 de 20 cambios sin permiso y, por error, en 3 de 100 normales. En un mes hay 2.010 cambios, y 10 son sin permiso. Si se porta igual, ¿cuántos avisos va a dar, y qué parte van a ser ciertos? ¿Por qué da tan distinto del ensayo? **(b)** De *Seguridad de sistemas e identidad*: en `taller` cambió `/etc/mapa.conf`, y el registro de auditoría tiene esto. Perla dice: «Fue root, así que no salió de la cuenta de nadie». ¿Qué le contestás, qué une los tres renglones y qué no demuestran?

   ```text
   type=LOGIN    ...:71) : pid=820 uid=root old-auid=unset auid=nahuel ses=4 res=yes
   type=USER_CMD ...:83) : pid=861 uid=nahuel auid=nahuel ses=4 cmd=tee /etc/mapa.conf
   type=SYSCALL  ...:86) : syscall=openat success=yes ppid=865 pid=866 auid=nahuel uid=root ses=4 comm=tee
   ```

### Para comparar (A2)

**Datos de las preguntas 4 y 5.** Salieron de correr el plan con un programa que sigue las reglas de los planes, y de cargar las operaciones en una base de SQLite.

```text
Qué puede abrir quien entró        después de las 17:15    al terminar
deposito, con la cuenta copias              sí                 no
el servicio de mapas                        no                 no
la página del proveedor                     sí                 sí

Minutos que para hoja-de-ruta: 15
Base nueva: 40 repartos, 1.535 kg en total
```

¿Acertaste? Explicá la coincidencia o la diferencia. **Escribilo antes de seguir leyendo.**

- **Declarar y anotar.** **(a)** La página que no abre no es un incidente: el cuaderno lo decía desde el día anterior, con la hora. Lo de las direcciones sí. Por ejemplo: «**Se sabe:** `repartidor` cambió ocho o más direcciones de los repartos de mañana, una cada cinco minutos, y sigue. **Desde:** 14:52. **Nivel:** medio, por medio-1. **Dirige:** Nahuel. **Próximo control:** 16:15. **Para cerrar:** todas las direcciones como en los pedidos, ningún cambio nuevo sin su pedido, y saber por qué los hizo». **(b)** Una versión posible:

  ```text
  4,2027-02-16T15:40:00Z,2027-02-16T15:40:00Z,casilda,decision,Hoy no se imprimen las hojas de ruta,no consta,m5,
  5,2027-02-16T15:05:00Z,2027-02-16T15:44:00Z,perla,hecho,Perla miró la tabla y las direcciones estaban bien,,m6,
  6,2027-02-16T15:50:00Z,2027-02-16T15:50:00Z,nahuel,decision,Sacar el historial de la tabla,no consta,m7,
  7,2027-02-16T15:05:00Z,2027-02-16T15:52:00Z,perla,hecho,"Perla miró la hoja impresa de la mañana, no la tabla",,m8,5
  8,2027-02-16T16:03:00Z,2027-02-16T16:03:00Z,perla,decision,Dirige perla,Nahuel se tiene que ir,m9 m10,
  ```

  Casilda no dijo por qué: el motivo es `no consta`, aunque parezca obvio. m7 es un anuncio, y va como decisión. A las 15:58 dirige Nahuel: el cambio vale desde que Perla contesta que sí, a las 16:03. **(c)** Baja a bajo, por bajo-1: ya no hay datos mal, y algo sigue sin explicación. El control pasa a ser, como mucho, a las 20:30. No se cierra si tu criterio pedía saber la causa. Si no la pedía, podés cerrar según lo que escribiste, y queda la tarea de averiguarla. Clase 1.
- **Frenar.** **Guardar lo que el agente tiene en la memoria y, enseguida, pausarlo.** El daño sigue y se repara: las direcciones buenas están en la copia y en los pedidos, y los repartos salen mañana. Por eso hay dos minutos para juntar lo que la pausa se lleva; cuesta, como mucho, una dirección más. El daño pasa por los pasos del agente. Lo que se pierde, si no se guarda, son sus instrucciones y sus respuestas. La pausa no deja a nadie sin atender pedidos; el recorrido de mañana lo arma Perla. La decide Perla, que tiene permiso escrito y dirige. Se vuelve atrás reanudándolo, y no antes de encontrar qué lo llevó a hacerlo. Se revisa a las 16:50 como mucho. Para saber si frenó se mira la tabla: ningún cambio nuevo pasados los cinco minutos. **Después** se copian, con su hash, la tabla y los archivos que lee el agente, antes de corregir nada. **A Casilda:** el agente, el modelo y la tabla están en el mismo equipo. Sin red, seguiría cambiando direcciones, y ella y Perla no podrían atender. Clases 2 y 3.
- **Reconstruir.** **(a)** La copia 1. Tiene lo mismo que el original de las 08:05, y copiarlo no lo cambió: a las 10:15 seguía igual. La copia 2 no es igual, y no se usa. `cmp` dice que hay un solo byte distinto y dónde está. No dice quién lo cambió, cuándo ni si fue a propósito. Cuál es la buena sale de comparar con el original. Que coincidan no muestra que el disco estuviera intacto antes de copiarlo. **(b)** Cinco de estos:

  | UTC | Hecho | Fuente | Se deduce, y qué falta |
  |---|---|---|---|
  | 16 de febrero, 01:12:48 | Entra `repartos`, con contraseña, desde 198.51.100.187 | `auth.log` | Alguien la sabía. Falta quién y cómo |
  | 01:15:30 | Aparece `notas-viejas.txt` en este disco | Fechas | Pudo ser con el `cp -p` del historial, que no tiene hora |
  | 01:19:02 | Cambia el contenido de `authorized_keys` | Fechas | Pudieron agregar una clave. Falta qué decía antes |
  | 01:31:05 | Se cierra la sesión | `auth.log` | Falta qué más se hizo adentro |
  | 14:50:01 | La tarea programada lanza `repartidor` | `cron.log` | Pudo leer las notas. Falta si las leyó |
  | 16:07:10 | Último cambio de `repartos.db` | Fechas | Es el último, no el primero: el de las 14:52 lo muestra la tabla |

  **(c)** El archivo está en ese disco desde el 16 de febrero a las 01:15:30: lo dicen `b` y `c`. La fecha de contenido, de 2025, vino con el archivo o se la pusieron. El historial tiene un `cp -p`, que conserva la fecha del original. No estaba ahí en 2025, y apareció durante la sesión ajena. Que el agente haya hecho caso a esas notas es una deducción: cierra con la dirección y con la hora, y no hay un registro que lo diga. **(d)** La dirección sí: 198.51.100.187. No dice qué persona fue. Cómo consiguió la contraseña, no: este disco muestra que se usó, no de dónde salió. Haría falta otra fuente, como preguntarles a quienes la usan o los registros de otros lugares donde se escribió. Clases 4 y 5.
- **Las credenciales.** **(a)** Tres. En `oficina`, con la cuenta `repartos`, se leían `clave-copias` y `token-mapa`. `clave-copias` abre `deposito`, y ahí se lee `contrasena-proveedor`: está expuesta aunque nunca estuvo en `oficina`. `clave-nomina` no: la lee solo `root`. `contrasena-casilda` no: está en papel. **(b)** La contraseña nueva del proveedor se guarda en `deposito` a las 17:05, y `clave-copias` sirve hasta las 17:30: quien entró la lee. Y `hoja-de-ruta` se queda sin token desde las 17:00 hasta las 17:15, porque se anuló el viejo antes de entregar el nuevo. **(c)** Desde `taller`. Un orden que cierra todo: crear, entregar y anular `clave-copias`; cambiar `contrasena-proveedor`; crear, entregar y anular `token-mapa`. Vale otro si la contraseña del proveedor se cambia con `clave-copias` ya anulada. No hace falta cortar: no se ve daño en curso, y con ese orden `hoja-de-ruta` para 0 minutos. **(d)** Las tres viejas no abren; la copia diaria, `hoja-de-ruta` y Perla trabajan con las nuevas; `clave-nomina` y `contrasena-casilda` siguen igual. Clase 6.
- **Volver.** **(a)** Dejaron la nota y la clave `…Q7ZL`. Dice `perla@casa`, pero ese comentario lo escribe cualquiera: la de Perla termina en `…M2VB`. `ordenar.sh` lo explica el trabajo 31. Entraron con la contraseña de `repartos`. Se saca la clave y se aparta la nota con su evidencia, para que el agente no la lea. La contraseña se cambia, y se cierran las sesiones de esa cuenta: sin eso, vuelven a entrar aunque saques lo demás. **(b)** Limpiar puede alcanzar: tuvo una cuenta común, los registros guardados afuera no muestran más permisos, y se comparó todo lo que esa cuenta podía escribir. Reinstalar también vale, y es lo más prudente. **(c)** Desde la del 15: es la última anterior al primer dato alterado, el del 16 a las 14:52. **A Casilda:** la del 16 pasa el control, que mira la forma de la base y no si una dirección es la correcta. Trae dieciséis mal. De la del 14 se dice que no abre: no se sabe si sus datos estaban bien. **(d)** 310, ya está. 311 y 313, se cargan. 312, dudosa: no se carga y se anota que falta la respuesta del cliente. 314, no: nadie la pidió, y se anota. La cuenta: 38 + 2 = **40 repartos**, y 1.450 + 25 + 60 = **1.535 kg**. Clases 7 y 8.
- **Dos tramos anteriores.** **(a)** Se esperan 69 avisos: 9 ciertos, el 90 % de 10, y 60 por error, el 3 % de 2.000. Son ciertos 9 de 69, cerca del 13 %. En el ensayo, uno de cada seis cambios era sin permiso; en el mes, uno de cada 201. Con tan pocos, los errores sobre lo normal son más que los aciertos. Detección, clase 7. **(b)** `uid=root` dice con qué permisos corría `tee`. `auid=nahuel` dice con qué cuenta se inició la sesión. Los tres renglones comparten `ses=4`: Nahuel entró, pidió `tee` con `sudo` y ese comando abrió el archivo. No demuestran que fuera la persona: alguien pudo usar su cuenta. Tampoco qué escribió. Seguridad de sistemas e identidad, clase 11.

---

## Caso B · La escuela de parapente

En una escuela de parapente trabajan Leandra, que la dirige; Tobías, que mantiene los equipos, e Ifigenia, que toma las reservas. Un parte de vuelo es el informe que cada instructor firma después de volar. Los partes y la página donde la gente reserva están en el servidor `pista`. Es el martes 5 de octubre de 2027.

```text
m1  09:10  Ifigenia  Faltan partes de vuelo en pista: anoche había 512 y ahora hay 498. No tienen copia.
m2  09:16  Tobías    En el cuaderno no hay nada. Los borra una cuenta desde internet, por la página: uno cada
                     tres minutos, y sigue. El primero es de las 08:34. Me hago cargo, dirijo yo.
m3  09:20  Tobías    La cuenta es tobias, la mía. Yo no fui.
m4  09:22  Leandra   Entonces, desde ahora dirijo yo.
```

A las 09:16 la bitácora tiene tres entradas: la 1 con el hecho de m1; la 2 con el de m2, «El primer borrado es de las 08:34», y la 3 con la decisión «Dirige tobias». Después de m4 llegan estos mensajes:

```text
m5  09:26  Ifigenia  A las 08:20 me llamó Tobías: la página lo había sacado de su cuenta. No le di importancia.
m6  09:28  Tobías    Voy a buscar en mi teléfono si anoté algo de eso.
m7  09:31  Leandra   Miré el registro: el primer borrado es de las 08:31. Tobías se había salteado un renglón.
```

1. **Declarar y anotar.** (a) Escribí la declaración de las 09:16, con sus seis datos y la fila que la sostiene, y decí si hay algo que explique lo que pasa. (b) Escribí las entradas de la bitácora para m4, m5, m6 y m7, con sus nueve columnas. (c) ¿Qué cambia en la declaración con m3 y m4, y qué no? ¿Desde qué hora? ¿Qué puede seguir haciendo Tobías, y por dónde?

**Son las 09:32.** Van 21 partes borrados. Todos los pedidos de borrar llegan a la página desde 198.51.100.140, con la cuenta `tobias`; el registro de la página ya guarda esa dirección. Suspender una cuenta en `pista` cierra sus sesiones: lo comprobaron en agosto. La gente reserva todo el día en esa página, desde internet. Leandra está en la oficina. Ifigenia dice: «Cortemos la salida a internet de `pista`».

2. **Frenar.** ¿Qué medida tomás y qué hacés antes y después de tomarla, en orden? Decí si el daño sigue y si se puede reparar, por dónde pasa, qué se pierde, a quién deja sin trabajar, quién la autoriza, cómo se vuelve atrás, a qué hora se revisa y qué mirás para saber que frenó. Contestale a Ifigenia.

**El mismo día.** Suspendieron la cuenta a las 09:35. A las 12:30 se cortó la luz, y `pista` se apagó de golpe. Leandra sacó el disco y lo copió en otra computadora. A las 14:20, Tobías montó el original con la opción `ro` «para mirar una cosa», sobre un dispositivo que permite escribir.

| Qué | Hora, 5 de octubre | Hash |
|---|---|---|
| Original | 13:00 | `3d70…` |
| Copia | 14:05 | `3d70…` |
| Original | 14:40 | `a8c2…` |

De la copia salió esto. `/etc/localtime` apunta a `America/Guayaquil`, cinco horas detrás de UTC. Ifigenia cuenta que a las 11:20 corrigió el precio del vuelo en `precio.txt`: decía 4.800, y vale 48.000.

```text
auth.log       2027-10-05T02:58:11-05:00 pista sshd-session[318]: Accepted password for tobias from 198.51.100.140 port 55310 ssh2
.bash_history  sudo -l                                      (de la cuenta tobias, sin horas)
.bash_history  sudo nano /srv/web/precio.txt
cronologia     2027-10-05T08:09:12Z  macb  /home/tobias/.ssh/authorized_keys
cronologia     2027-10-05T08:12:47Z  macb  /etc/sudoers.d/turnos
web.log        2027-10-05 03:31:00 tobias borra el parte 2211
auth.log       2027-10-05T04:02:19-05:00 pista sshd-session[318]: session closed for user tobias
web.log        2027-10-05 04:34:00 tobias borra el parte 2190
cronologia     2027-10-05T11:20:45Z  m.c.  /srv/web/precio.txt
```

3. **Reconstruir.** (a) ¿Sirve la copia? ¿Y el original? Decí qué muestran los tres hashes, qué pudo pasar en el medio y algo que no muestran. (b) Escribí cinco hechos en UTC, del más viejo al más nuevo, cada uno con su fuente, qué se deduce y qué falta. (c) Tobías dice: «El precio lo cambiaron a las 11:20:45, lo dice la fecha». ¿Qué cuenta de verdad esa fecha? (d) Leandra pregunta desde qué dirección entraron por SSH, y a qué hora exacta pusieron el precio en 4.800. ¿Cuál se puede contestar con este disco y cuál no? ¿Qué fuente haría falta?

**Las credenciales.** Son las 16:10, y `pista` sigue apagado. En otro servidor, `torre`, corre `recordatorios`, un servicio que les manda a los pasajeros la hora de su vuelo. Desde las 15:40, alguien está mandando con el mismo token mensajes falsos: «tu vuelo se adelantó a hoy». Hay gente en camino a la montaña. Leandra está sentada al lado de `torre` y puede usar su teclado; Tobías trabaja desde `notebook-tobias`, que está limpia. La contraseña de `tobias` en `pista` no está en la tabla: va en la pregunta 5.

| Credencial | Tipo | Quién la usa | Qué abre | Desde dónde se lee |
|---|---|---|---|---|
| `ssh-torre` | Clave de SSH | Tobías | `torre`, con la cuenta `tobias` | `pista`, con la cuenta `tobias` |
| `token-mensajes` | Token | `recordatorios` | El envío de mensajes a los pasajeros | `torre`, con la cuenta `tobias` |
| `clave-archivo` | Clave de copias | La copia diaria | `archivo`, donde se agregan las copias | `pista`, solo con `root` |
| `clave-meteo` | Contraseña | El programa del pronóstico | Un servicio del tiempo | `torre`, solo con `root` |
| `contrasena-leandra` | Contraseña | Leandra | La cuenta del banco | La computadora de Leandra |

En `pista`, la cuenta `tobias` puede usar `sudo` para todo. En `torre`, no. En cada paso de un plan salen seis mensajes falsos si, después del cambio, quien entró todavía puede usar algún token que sirva. Tobías propone este plan, «para no cortar nada»:

```text
16:10  crear token-mensajes
16:15  entregar token-mensajes
16:20  anular token-mensajes
16:25  crear ssh-torre
16:30  entregar ssh-torre
16:35  anular ssh-torre
16:40  crear clave-archivo
16:45  entregar clave-archivo
16:50  anular clave-archivo
```

4. **Las credenciales.** (a) ¿Cuáles están expuestas y por qué camino? ¿Por qué las otras no? (b) **Antes de corregirlo**, escribí qué esperás del plan de Tobías: después del paso de las 16:20 y al terminar, ¿a cuáles de estos tres puede entrar quien entró: `torre`, el envío de mensajes y `archivo`? ¿Cuántos mensajes falsos salen en los nueve pasos? (c) Escribí tu orden, desde qué equipo lo hacés y por qué. ¿Conviene cortar el servicio? ¿Quién lo decide, y cuántos minutos para? (d) ¿Cómo comprobás que quedó bien?

**Volver a abrir.** Tobías cuenta que el lunes a la noche recibió un mensaje que lo llevó a una página igual a la de la escuela, y ahí escribió su contraseña. Compararon `/etc` y `/home` de la copia del disco con una referencia de septiembre, guardada afuera. Hay dos diferencias, y el cuaderno no explica ninguna: un `authorized_keys` nuevo en `/home/tobias`, con una clave que nadie conoce, y el archivo nuevo `/etc/sudoers.d/turnos`, que le da `sudo` para todo a la cuenta `turnos`. Tobías dice: «Instalo todo de nuevo y encima le copio la configuración que tenía `pista`, así no la escribo otra vez».

Las reservas están en una base aparte de los partes, y esa sí tiene copias, de las 12:00. Hay también una lista de precios firmada: el vuelo vale 48.000.

| Copia | `integrity_check` | Qué tiene |
|---|---|---|
| 2 de octubre | `ok` | 57 reservas. Precios y señas, bien |
| 3 de octubre | `ok` | 59 reservas. Precios y señas, bien |
| 4 de octubre | `ok` | 61 reservas por 2.880.000 en total. Precios y señas, bien |
| 5 de octubre | `ok` | El precio, 48.000. La reserva 640 dice que dejaron 3.000 de seña |

| Operación | Hora | Qué | Qué se sabe |
|---|---|---|---|
| 901 | 4 de octubre, 09:00 | Reserva por 96.000 | Pagada |
| 902 | 5 de octubre, 07:20 | Reserva por 48.000 | Pagada |
| 903 | 5 de octubre, 08:45 | Reserva por 4.800, con el precio cambiado | Pagada: 4.800 |
| 904 | 5 de octubre, 08:50 | La seña de la reserva 640 pasa de 30.000 a 3.000 | Cuenta `tobias`, desde 198.51.100.140. La clienta tiene el recibo por 30.000 |
| 905 | 5 de octubre, 10:30 | Reserva por 144.000 | Sin pagar. El teléfono que dejaron no contesta |

5. **Volver.** (a) ¿Qué dejaron y por dónde entraron? ¿Cómo cerrás cada cosa? (b) ¿Alcanza con limpiar o hay que reinstalar? Decilo con los permisos que tuvo quien entró y con lo que no se revisó. Contestale a Tobías. (c) Ifigenia dice que la copia del 5 está bien, porque tiene el precio correcto. ¿Desde cuál restaurás? (d) ¿Qué hacés con cada una de las cinco operaciones? **Escribí cuántas reservas va a tener la base nueva y cuánto van a sumar**, y de dónde lo sacás.
6. **Dos tramos anteriores.** **(a)** De *Detección y operaciones de seguridad*: Ifigenia quiere dejar escrito cuándo llamar a Leandra: «Si se borran muchos partes y parece raro». ¿Qué tiene de malo ese criterio? Reescribilo. Con el tuyo, ¿a qué hora de ese martes se habría cumplido? **(b)** De *Seguridad de sistemas e identidad*: en el servidor nuevo, Tobías solo necesita reiniciar la página. Le ponen esta regla, y `visudo -c` contesta `parsed OK`:

   ```text
   tobias ALL=(root) /usr/bin/systemctl restart reservas.service
   ```

   ¿Qué pasa si escribe `sudo systemctl restart reservas`, y si escribe `sudo systemctl stop reservas.service`? ¿Por qué? ¿Qué no te dice `parsed OK`?

### Para comparar (B)

**Datos de las preguntas 4 y 5.** Salieron de correr el plan con un programa que sigue las reglas de los planes, y de cargar las operaciones en una base de SQLite.

```text
Qué puede abrir quien entró        después de las 16:20    al terminar
torre, con la cuenta tobias                 sí                 no
el envío de mensajes                        sí                 sí
archivo                                     sí                 no

Mensajes falsos en los nueve pasos: 54, y siguen saliendo
Base nueva: 63 reservas, 2.932.800 en total
```

¿Acertaste? Explicá la coincidencia o la diferencia. **Escribilo antes de seguir leyendo.**

- **Declarar y anotar.** **(a)** Ningún trabajo anotado lo explica. Por ejemplo: «**Se sabe:** faltan 14 partes de vuelo, que no tienen copia; los borra una cuenta desde internet, uno cada tres minutos, y sigue. **Desde:** el primero es de las 08:34. **Nivel:** alto, por alto-3. **Dirige:** Tobías. **Próximo control:** 09:36. **Para cerrar:** ningún borrado nuevo, saber quién usó la cuenta y cómo, y los partes que quedan con copia». **(b)** Una versión posible:

  ```text
  4,2027-10-05T09:22:00Z,2027-10-05T09:22:00Z,leandra,decision,Dirige leandra,La cuenta que borra es la de Tobías,m3 m4,
  5,2027-10-05T08:20:00Z,2027-10-05T09:26:00Z,ifigenia,hecho,Tobías la llamó: la página lo había sacado de su cuenta,,m5,
  6,2027-10-05T09:28:00Z,2027-10-05T09:28:00Z,tobias,decision,Buscar en su teléfono si anotó algo de eso,no consta,m6,
  7,2027-10-05T08:31:00Z,2027-10-05T09:31:00Z,leandra,hecho,El primer borrado es de las 08:31,,m7,2
  ```

  m6 es un anuncio: todavía no lo hizo. La 2 queda como está. **(c)** Cambia quién dirige, desde las 09:22, y se suma qué cuenta es. No cambia el nivel: la fila que se cumple es la misma. No es una acusación. Quien use esa cuenta podría leer lo que se decide, y nadie da por bueno lo que hizo su propia cuenta. Tobías sigue ayudando y contando qué hizo, por teléfono o en persona, sin usar `tobias`. No decide. Clase 1.
- **Frenar.** **Suspender la cuenta `tobias`, ya.** El daño sigue y no se repara: los partes no tienen copia. Todos los borrados entran por esa cuenta. No se espera a juntar: lo que la suspensión se lleva es la sesión abierta, y su dirección ya está en el registro. No deja sin trabajar a nadie más que a Tobías, y la página sigue tomando reservas. La autoriza Leandra; Tobías no puede decidir sobre su cuenta. Se vuelve atrás habilitándola, con una contraseña nueva. Se revisa a las 09:52 como mucho. Para saber si frenó se mira el registro de la página, o se cuentan los partes: pasados tres minutos, no falta ninguno más. **Después:** copiar afuera los partes que quedan y los registros, y buscar qué más hizo esa cuenta en el equipo, como un programa que haya dejado corriendo. **A Ifigenia:** cortar la salida no frena lo que llega desde afuera, y los pedidos llegan desde afuera. Aislar `pista` sí lo frenaría, y dejaría a todos sin reservar. Clases 2 y 3.
- **Reconstruir.** **(a)** La copia sirve: tiene lo mismo que el original de las 13:00. El original ya no es el que se copió: cambió entre las 13:00 y las 14:40. Pudo ser al montarlo. `pista` se apagó de golpe y podía tener cambios pendientes; `ro` no impide que ext4 los complete si el dispositivo permite escribir. Los hashes no dicen qué cambió, cuánto ni quién. Se trabaja con la copia, y se anota lo que pasó. **(b)** Cinco de estos:

  | UTC | Hecho | Fuente | Se deduce, y qué falta |
  |---|---|---|---|
  | 07:58:11 | Entra `tobias` por SSH, con contraseña, desde 198.51.100.140 | `auth.log` | Alguien la sabía. Falta qué persona fue |
  | 08:09:12 | Aparece `authorized_keys` en `/home/tobias` | Fechas | Pudieron dejar una clave para volver |
  | 08:12:47 | Aparece `/etc/sudoers.d/turnos` | Fechas | Pudieron darle permisos a otra cuenta. Falta quién lo escribió |
  | 08:31:00 | `tobias` borra el parte 2211 | `web.log`, en hora local | Es el primero que se vio. Falta qué decía |
  | 09:02:19 | Se cierra la sesión de SSH | `auth.log` | Los borrados siguieron por la página |
  | 09:34:00 | `tobias` borra el parte 2190 | `web.log` | Es el último, un minuto antes de suspender la cuenta |
  | 11:20:45 | Cambia el contenido de `precio.txt` | Fechas | Es la corrección de Ifigenia |

  `sudo nano /srv/web/precio.txt` va sin hora. Pudo ser el cambio del precio, durante la sesión de SSH. **(c)** Es la última vez que cambió el contenido: la corrección que hizo Ifigenia. El cambio a 4.800 fue antes, y esa fecha ya no está. **(d)** La dirección sí: 198.51.100.140. La hora exacta del cambio a 4.800, no: el archivo guarda solo el último, y el historial no tiene horas. Haría falta una copia anterior del archivo, o un registro de cambios. Un renglón de `sudo` en `auth.log` diría, si está, cuándo se abrió el editor, no cuándo se guardó el precio. Una venta con ese precio diría, al menos, que a esa hora ya estaba. Clases 4 y 5.
- **Las credenciales.** **(a)** Tres. En `pista`, `tobias` lee `ssh-torre`. Con `sudo` para todo puede leer lo que es de `root`: `clave-archivo` también. `ssh-torre` abre `torre` como `tobias`, y ahí se lee `token-mensajes`. `clave-meteo` no: la lee solo `root`, y en `torre` esa cuenta no puede usar `sudo`. `contrasena-leandra` no: está en otra computadora. **(b)** El token nuevo se entrega en `torre` a las 16:15, con `ssh-torre` todavía viva: quien entró lo lee, y anular el viejo no lo deja afuera. Salen seis mensajes en cada uno de los nueve pasos. **(c)** Primero, **anular `token-mensajes`**: el daño sigue y no se repara, porque un mensaje que llegó no vuelve y hay gente viajando. Después, anular `ssh-torre`, y recién entonces crear y entregar el token nuevo. Al final, `ssh-torre` nueva y `clave-archivo`. Se hace desde el teclado de `torre`. `recordatorios` para, y es lo correcto: 15 minutos con ese orden, de las 16:10 a las 16:25. Lo decide Leandra, y se anota cuánto y por qué. Mientras tanto, se avisa a los pasajeros por otro medio. Con ese orden no sale ningún mensaje falso desde las 16:10. **(d)** Las tres viejas no abren y no sale ningún mensaje falso más; `recordatorios`, Tobías y la copia diaria trabajan con las nuevas; `clave-meteo` y `contrasena-leandra` siguen igual. Clase 6.
- **Volver.** **(a)** Dejaron una clave en `/home/tobias/.ssh/authorized_keys` y una regla de `sudo` para `turnos`. Entraron con la contraseña de Tobías, que escribió en una página falsa. No sale de comparar carpetas: sale de `auth.log` y de lo que cuenta él. Se cambia esa contraseña, se cierran sus sesiones, y la nueva no se repite en otro lado. **(b)** Reinstalar. `tobias` podía usar `sudo` para todo, así que quien entró pudo tocar cualquier cosa. Se compararon `/etc` y `/home`; nadie miró los programas del sistema ni el arranque. **A Tobías:** en la configuración que tenía `pista` están la clave y la regla: las dos volverían. Encima va la referencia, más lo que el cuaderno explica. **(c)** Desde la del 4: es la última anterior al primer dato alterado. En la del 5 el precio está bien porque Ifigenia lo corrigió, y la seña de la reserva 640 sigue mal: 3.000, con un recibo por 30.000. Hay que mirar todos los datos, no el que ya se sabe. **(d)** 901, ya está. 902, se carga. 903, se carga con lo que se cobró, 4.800: la venta existió. 904, no: es ajena, y se anota. 905, dudosa: no se carga, y se anota que falta hablar con quien la hizo. La cuenta: 61 + 2 = **63 reservas**, y 2.880.000 + 48.000 + 4.800 = **2.932.800**. Los partes borrados no vuelven con ninguna copia. Clase 8.
- **Dos tramos anteriores.** **(a)** «Muchos» y «parece raro» no se pueden comprobar: dos personas con los mismos datos contestarían distinto. Por ejemplo: «Si se borran 3 partes o más en una hora y el cuaderno no lo explica, llamar a Leandra». Con ese, se cumplía a las 08:37, con el tercero: 08:31, 08:34 y 08:37. Con otro número cambia la hora; vale si sale de los datos. Detección, clase 14. **(b)** Las dos se rechazan. `sudo` compara lo escrito con la regla: `reservas` no es `reservas.service`, aunque para `systemctl` sean lo mismo, y `stop` no es `restart`. `parsed OK` dice que la regla está bien escrita. No dice si deja pasar de más o de menos: eso se prueba con la cuenta de Tobías. Seguridad de sistemas e identidad, clase 5.

---

## Caso B2 · Variante (otro día) · La cabaña de alpacas

Una cabaña cría alpacas y vende ovillos de lana. Trabajan Hortensia, que la dirige; Elías, que mantiene los equipos, y Magalí, que prepara los envíos. La base de pedidos está en la computadora `envios`. Es el jueves 5 de agosto de 2027.

```text
m1  15:02  Magalí     Dos clientes recibieron una oferta de otra lana, con el detalle de su último pedido. Nosotros
                      no le damos esos datos a nadie.
m2  15:12  Elías      En el cuaderno no figura ningún envío de datos. El registro del router muestra que ayer envios
                      mandó a internet un archivo con 1.900 pedidos, con nombre y dirección. Terminó ayer a las
                      20:06, y hoy no salió nada. Dirijo yo.
```

A las 15:12 la bitácora tiene tres entradas: la 1 con el hecho de m1; la 2 con el de m2, y la 3 con la decisión «Dirige elias». Después llegan estos mensajes:

```text
m3  15:16  Magalí     Ayer a las 19:05 apagué envios, como siempre.
m4  15:21  Elías      A las 20:06 estaba encendida: el router la vio. ¿Quién la prendió?
m5  15:27  Elías      Voy a guardar el registro del router en mi computadora.
m6  15:34  Magalí     Fui a mirar: ayer apagué la pantalla. El equipo quedó encendido.
```

1. **Declarar y anotar.** (a) Escribí la declaración de las 15:12, con sus seis datos y la fila que la sostiene, y decí si hay algo que explique lo que pasa. (b) Escribí las entradas de la bitácora para m3, m4, m5 y m6, con sus nueve columnas. (c) A las 15:40, Hortensia dice: «Desde ayer no sale nada. Cerrémoslo y sigamos». ¿Qué cambió en la declaración, y qué no? ¿Se cierra?

**Son las 15:45.** En `envios` corre un programa que nadie reconoce, `cosecha`, y su archivo ya no está en ninguna carpeta. No tiene ninguna conexión abierta. En este equipo, `/tmp` está en el disco y se vacía cada vez que arranca: ahí hay un archivo, `nuevos.csv`, que va creciendo con los pedidos de hoy. Una tarea programada hace que `cosecha` mande lo que juntó todos los días a las 20:00. Magalí y dos personas más usan `envios` hasta las 19:00 para cargar los paquetes en la página de la empresa de transporte, por internet; el camión pasa mañana temprano. Hortensia está en la oficina. Magalí dice: «Sacale la corriente ya, antes de que vuelva a mandar».

2. **Frenar.** ¿Qué medida tomás y qué hacés antes y después de tomarla, en orden? Decí si el daño sigue y si se puede reparar, por dónde pasa, qué se pierde, a quién deja sin trabajar, quién la autoriza, cómo se vuelve atrás, a qué hora se revisa y qué mirás para saber que frenó. Contestale a Magalí.

**Al otro día.** Elías aisló `envios` el jueves a las 19:05 y después la apagó. El viernes copió el disco en otra computadora:

| Qué | Hora, 6 de agosto | Hash |
|---|---|---|
| Original | 08:20 | `9f62…` |
| Copia | 09:30 | `9f62…` |

Nadie calculó el tercer hash. A las 09:45, Magalí volvió a poner el disco y encendió `envios`, sin red, para buscar un teléfono. De la copia salió esto. `/etc/localtime` apunta a `America/Costa_Rica`, seis horas detrás de UTC.

```text
auth.log       2027-08-03T21:47:52-06:00 envios sshd-session[377]: Accepted password for despacho from 198.51.100.203 port 47115 ssh2
cronologia     2027-08-04T03:55:26Z  macb  /home/despacho/.local/cosecha.conf
cron.log       2027-08-03T21:58:13-06:00 envios crontab[401]: (despacho) REPLACE (despacho)
cronologia     2027-07-30T15:12:00Z  m...  /srv/envios/clientes.csv
cronologia     2027-08-04T04:02:41Z  ..c.  /srv/envios/clientes.csv
.bash_history  chmod 644 /srv/envios/clientes.csv          (de la cuenta despacho, sin horas)
auth.log       2027-08-03T22:51:30-06:00 envios sshd-session[377]: session closed for user despacho
cron.log       2027-08-04T14:00:01-06:00 envios CRON[655]: (despacho) CMD (/home/despacho/.local/cosecha)
```

3. **Reconstruir.** (a) ¿Sirve la copia? Decí qué muestran los dos hashes, qué se dejó de saber al no calcular el tercero y si se puede calcular ahora. (b) Escribí cinco hechos en UTC, del más viejo al más nuevo, cada uno con su fuente, qué se deduce y qué falta. (c) Elías dice: «A las 04:02 le cambiaron los datos a `clientes.csv`». ¿Qué cuentan de verdad las dos fechas de ese archivo? (d) Hortensia pregunta a qué hora se lanzó el programa que mandó los pedidos, y cómo consiguieron la contraseña de `despacho`. ¿Cuál se puede contestar con este disco y cuál no? ¿Qué fuente haría falta?

**Las credenciales.** Volvé al jueves a las 16:00: `envios` **todavía está conectado**, quien entró sigue ahí, y no se ve ningún uso raro de las credenciales. El servicio `facturador` corre en otro equipo, `telar`, donde nadie entró. Cada noche, la configuración de `telar` se copia a `archivo`. La contraseña con la que entraron a `envios` no está en la tabla: va en la pregunta 5.

| Credencial | Tipo | Quién la usa | Qué abre | Desde dónde se lee |
|---|---|---|---|---|
| `contrasena-magali` | Contraseña | Magalí | La página de la empresa de transporte | `envios`, con la cuenta `despacho` |
| `contrasena-archivo` | Contraseña | La copia de cada noche | `archivo`, con la cuenta `copias` | `envios`, con la cuenta `despacho` |
| `token-facturas` | Token | `facturador` | La página de facturación | La copia de la configuración, en `archivo`, con la cuenta `copias` |
| `ssh-elias` | Clave de SSH | Elías | `telar` | `notebook-elias` |
| `contrasena-hortensia` | Contraseña | Hortensia | La cuenta del banco | Un papel en su escritorio |

La página de la empresa de transporte pide la contraseña cada vez: no deja sesiones abiertas. En esta pregunta, suponé que desde las 16:00 Magalí entra a esa página solo desde otra computadora, que está limpia. `notebook-elias` está limpia. Elías propone hacer estos cinco pasos **desde `envios`**, «porque ahí están las claves viejas». Todo lo nuevo que se crea o se escribe en un equipo tocado lo ve quien está adentro:

```text
16:00  cambiar contrasena-magali
16:05  cambiar contrasena-archivo
16:10  crear token-facturas
16:15  entregar token-facturas
16:20  anular token-facturas
```

4. **Las credenciales.** (a) ¿Cuáles están expuestas y por qué camino? ¿Por qué las otras no? (b) **Antes de corregirlo**, escribí qué esperás del plan al terminar: ¿a cuáles de estos tres puede entrar quien entró: la página de transporte, `archivo` y la página de facturación? ¿Y si se hacen los mismos cinco pasos desde `notebook-elias`? ¿Cuántos minutos para `facturador`? (c) Escribí tu orden, desde qué equipo lo hacés y por qué. ¿Conviene cortar el servicio? ¿Qué tiene que pasar antes de la copia de esta noche? (d) ¿Cómo comprobás que quedó bien?

**Volver a abrir.** La cuenta `despacho` no figura en ninguna regla de `sudo`. Los registros de `envios` se guardan solo en `envios`. En `auth.log` hay, todos los días, por lo menos un renglón cada diez minutos. En la noche del ingreso, no hay ninguno entre las 04:05 y las 04:45 UTC. Elías comparó `/home/despacho` y las tareas programadas de esa cuenta con una referencia de julio, guardada afuera: hay dos diferencias, `cosecha.conf` y la tarea de las 20:00, y ningún trabajo las explica. Elías dice: «`despacho` no puede usar `sudo` y ya comparé su carpeta entera. Saco las dos cosas, y listo».

Las copias de la base son de las 12:00. El número de la cuenta del banco que sale en las facturas está también en un contrato en papel.

| Copia | `integrity_check` | Qué tiene |
|---|---|---|
| 2 de agosto | `ok` | 201 pedidos. La cuenta del banco es la del contrato |
| 3 de agosto | `ok` | 205 pedidos por 1.230.000 en total. La cuenta del banco es la del contrato |
| 4 de agosto | `ok` | La cuenta del banco es otra |
| 5 de agosto | `row 812 missing from index por_fecha` | La cuenta del banco es otra |

| Operación | Hora | Qué | Qué se sabe |
|---|---|---|---|
| 501 | 3 de agosto, 10:30 | Pedido por 36.000 | Pagado |
| 502 | 4 de agosto, 04:10 | Cambia la cuenta del banco de las facturas | Cuenta `despacho`, desde 198.51.100.203. Hortensia no lo pidió |
| 503 | 4 de agosto, 15:20 | Pedido por 15.000 | Pagado en efectivo, con recibo |
| 504 | 4 de agosto, 18:40 | Pedido por 270.000 | Sin pagar. Nadie se acuerda de haberlo cargado, y el cliente todavía no contesta |
| 505 | 5 de agosto, 13:05 | Pedido por 60.000 | Pagado con tarjeta |

5. **Volver.** (a) ¿Qué dejaron y por dónde entraron? ¿Cómo cerrás cada cosa? (b) ¿Alcanza con limpiar o hay que reinstalar? Decilo con los permisos que tuvo quien entró y con lo que no se puede saber. Contestale a Elías. (c) Magalí prefiere la copia del 4: «Da `ok` y perdemos menos». ¿Desde cuál restaurás, y qué decís de la del 5? (d) ¿Qué hacés con cada una de las cinco operaciones? **Escribí cuántos pedidos va a tener la base nueva y cuánto van a sumar**, y de dónde lo sacás.
6. **Dos tramos anteriores.** **(a)** De *Detección y operaciones de seguridad*: volvé al jueves a las 15:02, antes de mirar el router. Hay tres explicaciones: E1, un programa de `envios` mandó los pedidos; E2, se filtraron en la empresa de transporte; E3, Magalí los mandó por correo, por error. Los que se retiran en la cabaña no pasan por la empresa de transporte. ¿Qué daría cada consulta con cada explicación, y cuál correrías primero? Si la primera contesta que sí, ¿qué explicación cae?
   - «¿Alguno de los pedidos que nombra la oferta se retiró en la cabaña?»
   - «¿Los dos clientes compraron alguna vez?»
   - «¿Desde dónde salió de la cabaña un archivo con esos pedidos: un programa de `envios`, el correo de Magalí o ninguno de los dos?»

   **(b)** De *Seguridad de sistemas e identidad*: en `telar` corre `visor`, un servicio que ya nadie usa. Elías lo paró con `sudo systemctl stop visor`. Al otro día reiniciaron el equipo, y `visor` estaba corriendo otra vez. ¿Por qué? ¿Qué orden faltó, y cómo comprobás las dos cosas?

### Para comparar (B2)

**Datos de las preguntas 4 y 5.** Salieron de correr los dos planes con un programa que sigue las reglas de los planes, y de cargar las operaciones en una base de SQLite.

```text
Qué puede abrir quien entró, al terminar      desde envios    desde notebook-elias
la página de transporte                            sí                  no
archivo, con la cuenta copias                      sí                  no
la página de facturación                           sí                  no

Minutos que para facturador: 0 en los dos
Base nueva: 207 pedidos, 1.305.000 en total
```

¿Acertaste? Explicá la coincidencia o la diferencia. **Escribilo antes de seguir leyendo.**

- **Declarar y anotar.** **(a)** Ningún trabajo anotado lo explica. Por ejemplo: «**Se sabe:** `envios` mandó a internet un archivo con 1.900 pedidos, con nombre y dirección; dos clientes recibieron una oferta con su pedido. **Desde:** el envío terminó ayer a las 20:06; no se sabe cuándo empezó. **Nivel:** alto, por alto-2. **Dirige:** Elías. **Próximo control:** 15:30. **Para cerrar:** saber qué mandó el archivo y quién lo puso, que no pueda volver a salir nada, y tener la lista de a quiénes afecta». **(b)** Una versión posible:

  ```text
  4,2027-08-04T19:05:00Z,2027-08-05T15:16:00Z,magali,hecho,"Apagó envios, según Magalí",,m3,
  5,2027-08-04T20:06:00Z,2027-08-05T15:21:00Z,elias,hecho,envios estaba encendida según el router,,m4,
  6,2027-08-05T15:21:00Z,2027-08-05T15:21:00Z,elias,pregunta,¿envios estaba apagada o encendida entre las 19:05 y las 20:06? ¿Quién la prendió?,Los dos datos se contradicen,m3 m4,
  7,2027-08-05T15:27:00Z,2027-08-05T15:27:00Z,elias,decision,Guardar el registro del router en su computadora,no consta,m5,
  8,2027-08-04T19:05:00Z,2027-08-05T15:34:00Z,magali,hecho,Apagó la pantalla. El equipo quedó encendido,,m6,4
  ```

  Las dos versiones van, cada una con su fuente, hasta que algo lo resuelve. m5 es un anuncio: va como decisión. **(c)** No cambió nada de lo que sostiene el nivel: sigue comprobado que salieron datos de personas. Que hoy no salga nada ya se sabía a las 15:12. No se cierra: falta lo que pide el criterio, y nadie sabe si puede volver a pasar. Clase 1.
- **Frenar.** **Juntar ahora con calma y, a las 19:00, cortar la salida a internet de `envios` o aislarla.** El envío de ayer terminó, y hasta las 20:00 no sale nada. El próximo no se podría reparar: hay que llegar antes. Pasa por la salida a internet, a una hora conocida. Antes de cortar se junta el programa, desde `/proc/PID/exe`; la lista de procesos, y `nuevos.csv`. Se guarda fuera del equipo, con su hash. Con eso guardado, el corte se lleva poco. Entre las 19:00 y las 20:00 no deja a nadie sin trabajar. La autoriza Hortensia. Se vuelve atrás habilitando la red, y no antes de sacar lo que dejaron. El caso se revisa cada 20 minutos, y la medida, a las 20:10: se mira el router, y no tiene que haber salido nada. **Cortar ahora también frena:** deja a tres personas sin cargar paquetes durante tres horas, sin salvar nada que se esté yendo. Vale si decís por qué lo preferís y cómo salen los paquetes de mañana. **A Magalí:** sin corriente se pierden el programa, que ya no tiene archivo; lo de `/tmp`, que se vacía al arrancar, y quizás los últimos renglones del registro. Además, los paquetes no salen. Clases 2 y 3.
- **Reconstruir.** **(a)** Sirve: tiene lo mismo que el original de las 08:20. Sin el tercero no se puede mostrar que copiarlo no lo haya cambiado. Ahora no se puede saber: `envios` arrancó, y arrancar ya cambia el disco. Se anota así. **(b)** Cinco de estos:

  | UTC | Hecho | Fuente | Se deduce, y qué falta |
  |---|---|---|---|
  | 4 de agosto, 03:47:52 | Entra `despacho`, con contraseña, desde 198.51.100.203 | `auth.log` | Alguien la sabía. Falta quién |
  | 03:55:26 | Aparece `cosecha.conf` | Fechas | Pudo dejarlo esa sesión |
  | 03:58:13 | Cambian las tareas programadas de `despacho` | `cron.log` | Pudo ser para lanzar `cosecha`. Falta qué decían antes |
  | 04:02:41 | Cambian los metadatos de `clientes.csv` | Fechas | Pudo ser el `chmod` del historial, que no tiene hora |
  | 04:51:30 | Se cierra la sesión | `auth.log` | Falta qué más se hizo adentro |
  | 20:00:01 | La tarea programada lanza `cosecha` | `cron.log` | Pudo ser el envío que terminó a las 20:06. Falta qué mandó |

  En hora local, el ingreso fue el 3 a la noche; en UTC ya era el 4. **(c)** A las 04:02:41 cambiaron los metadatos: permisos, dueño, nombre o alguna fecha. No dice que cambiaran los datos: la última fecha de contenido es del 30 de julio. Esa se puede poner a mano, así que tampoco lo descarta del todo. El `chmod 644` del historial, que deja leer el archivo a todas las cuentas, alcanza para explicarla. **(d)** La hora sí: 20:00:01, por `cron.log`. Cómo consiguieron la contraseña, no: este disco muestra que se usó. Haría falta otra fuente, como preguntarles a quienes la usan o los registros de otros lugares donde se escribió. Clases 4 y 5.
- **Las credenciales.** **(a)** Tres. En `envios`, con la cuenta `despacho`, se leían `contrasena-magali` y `contrasena-archivo`. La segunda abre `archivo`, y ahí está la copia de la configuración con `token-facturas`: está expuesta aunque nunca estuvo en `envios`. `ssh-elias` no: está en otra computadora. `contrasena-hortensia` no: está en papel. **(b)** Desde `envios`, quien está adentro ve cada una en el momento: tiene las tres nuevas. Desde `notebook-elias`, los mismos pasos lo dejan sin nada: `contrasena-archivo` se cambia antes de que exista el token nuevo. **(c)** Desde `notebook-elias`, con `envios` afuera de la red o sin escribir en él nada nuevo. Cualquier orden sirve si `contrasena-archivo` se cambia antes de la copia de esta noche, que va a llevar el token nuevo a `archivo`. Para `token-facturas`: crear, entregar y anular. No hace falta cortar: no se ve daño en curso con las credenciales, y `facturador` para 0 minutos. **(d)** Las tres viejas no abren; Magalí, la copia y `facturador` trabajan con las nuevas; `ssh-elias` y `contrasena-hortensia` siguen igual. Clase 6.
- **Volver.** **(a)** Dejaron `cosecha.conf` y la tarea programada. Entraron con la contraseña de `despacho`. No sale de comparar: sale de `auth.log`. Se cambia, se cierran las sesiones de esa cuenta, y no se repite en otro lado. **(b)** Reinstalar. No se sabe qué permisos consiguió: faltan 40 minutos de `auth.log` durante la sesión, y ese registro solo está en el equipo tocado. **A Elías:** el hueco no prueba que hayan llegado a `root`, pero tampoco se puede descartar. Tampoco se compararon `/srv/envios` ni los programas del sistema. Encima del equipo nuevo va la referencia, más lo que el cuaderno explica. **(c)** Desde la del 3: es la última anterior al primer dato alterado, el del 4 a las 04:10. **A Magalí:** la del 4 da `ok` porque su forma está bien. Trae otra cuenta del banco, y las facturas mandarían ahí los pagos. La del 5 tiene ese dato mal y, además, un índice dañado. **(d)** 501, ya está. 503 y 505, se cargan. 502, no: es ajena, y se anota. 504, dudosa: no se carga, y se anota que falta la respuesta del cliente. La cuenta: 205 + 2 = **207 pedidos**, y 1.230.000 + 15.000 + 60.000 = **1.305.000**. Clase 8.
- **Dos tramos anteriores.** **(a)** Así queda:

  | Consulta | E1 | E2 | E3 | Respuestas distintas |
  |---|---|---|---|---|
  | ¿Alguno se retiró en la cabaña? | sí o no | no | sí o no | 2 |
  | ¿Compraron alguna vez? | sí | sí | sí | 1 |
  | ¿Desde dónde salió? | un programa de `envios` | ninguno de los dos | el correo de Magalí | 3 |

  Primero, la tercera: da distinto con cada explicación. La segunda no separa nada. Si la primera contesta que sí, cae E2: esa empresa nunca tuvo ese pedido. Detección, clase 12. **(b)** `stop` lo para ahora, y no lo saca del arranque: estaba habilitado. Faltó `sudo systemctl disable visor`, o `disable --now`, que hace las dos cosas. `systemctl is-active visor` dice si corre, y `systemctl is-enabled visor`, si vuelve al arrancar. Seguridad de sistemas e identidad, clase 6.
