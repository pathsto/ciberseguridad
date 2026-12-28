# Solución: un incidente entero

Tus frases y tu orden pueden ser otros. Esta es **una** manera de llevar el incidente **13**. Las salidas son reales: salieron de los programas del laboratorio el 27 de diciembre de 2026, con Python 3.14 en macOS. El caso y sus números son inventados. Los archivos completos están en `solucion/es/` y `solucion/reparado/`.

**Si usaste otro número,** compará con `python3 incidente.py respuesta`. De acá te sirven los motivos.

## 1. Releer una tabla

- **RC.RP-01: no.** «Begin recovery procedures during or after incident response processes».
- **RS.MA-03:** volver rápido y observar o investigar más a fondo: «balancing the need to quickly recover from an incident with the need to observe the attacker or conduct a more thorough investigation».
- **RS.AN-08:** se puede creer que es más chico de lo que es, «thus allowing the incident to continue indefinitely on other targets».
- **RC.RP-05:** buscar señales del ataque en lo restaurado y arreglar la causa «before production use».

## 2. Lo que se sabe a las 13:05

| Hora | Qué | Por qué en ese lugar |
| --- | --- | --- |
| 13:05 | Declarar: nivel medio, por `medio-2` | Hay un programa de root que nadie puso. No se sabe hasta dónde llegó. No está comprobado que hayan tocado datos de socios |
| 13:05 | `mirar` | La conexión y el proceso se pierden con cualquier corte. Lleva cinco minutos |
| 13:10 | `pausar-agente` | La próxima tarea es a las 13:20. No cuesta rastros ni hace falta autorización |
| 13:15 | `apagar` | Corta la conexión y permite copiar. Marta lo autorizó, y hoy se cobra en papel |
| 13:20 | `copiar` | Con el equipo encendido, el disco sigue cambiando |

```text
PROCESO  root  pid 44584  desde 2027-11-10T02:41:37Z  /tmp/.x/enviar
CONEXION  pid 44584  192.168.10.30:51522 -> 203.0.113.133:443  abierta
```

**Otros órdenes que se sostienen:** pausar al agente antes de mirar; aislar antes de apagar; o cortar la salida primero, si anotaste que preferías frenar el envío aunque la conexión se perdiera. **Los que no:** llegar a las 13:20 sin haber pausado al agente, o apagar sin haber mirado y sin escribir qué se perdía.

**Lo de Lucía va como pregunta.** «Debe ser la actualización de ayer» es una hipótesis: todavía no hay nada que la muestre.

## 3. Lo que muestra el disco

**Primero, el hash.** `original.img` tiene que dar lo que dice Iván en m5. Después se trabaja sobre una copia. Con las medidas de esta solución, empieza con `aa979aa5` y termina en `2bda`. Con otras medidas da otro: apagar más tarde deja más renglones en los registros.

La entrada está en `/var/log/auth.log`. Nadie de la radio entra a esa hora, según m6:

```text
2027-11-09T23:19:12-03:00 socios sshd-session[44517]: Accepted password for mostrador from 203.0.113.72 port 44517 ssh2
2027-11-10T23:16:12-03:00 socios sshd-session[48828]: Accepted password for mostrador from 203.0.113.72 port 48828 ssh2
```

En UTC son el 10 a las 02:19:12 y el 11 a las 02:16:12. **Entraron dos noches seguidas.** Es fácil ver solo la segunda, porque es la más cercana a lo que se notó. Los intentos con `admin` son de otra dirección y ninguno entró.

Las fechas del disco muestran lo que quedó:

```text
2027-09-02T15:10:00Z,245,ma..,r/rrwxr-xr-x,0,0,39,"/usr/local/bin/respaldo.sh"
2027-11-10T02:26:30Z,245,..c.,r/rrwxr-xr-x,0,0,39,"/usr/local/bin/respaldo.sh"
2027-11-11T02:22:46Z,54,macb,r/rrw-r--r--,0,0,16,"/etc/cron.d/sincronizar-horas"
```

**La fecha de contenido de `respaldo.sh` está atrasada:** dice 2 de septiembre, y la de metadatos dice la primera noche. Leído con `icat 39`, tiene una línea que agrega la clave `K4WZ` a root. Por eso esa clave aparece dos veces en `/root/.ssh/authorized_keys`: corrió el 10 y el 11.

**Qué se corrige:** la hipótesis de la actualización (entrada 8, corrige la 2). El paquete trae letras y no toca la base. La entrada 2 queda como estaba.

La línea de once renglones está en `solucion/es/linea.csv`. **Lo que el asistente contestó en m8 no se anota como hecho:** es lo que un programa dice de sí mismo. Queda como pregunta.

## 4. Volver, y lo que hizo el asistente

Con la bitácora de `solucion/es/`, leyendo hasta la entrada 11:

1. **Qué se sabe:** entraron como `mostrador` desde 203.0.113.72, y dónde se comprueba (9).
2. **Qué está frenado:** el asistente en pausa (4) y `socios` apagado (5). Sigue funcionando el cobro en papel.
3. **Qué archivo:** `original.img`, con el comienzo y el final de su hash (7).
4. **Qué quedó abierto:** quién cambió la cuota (2) y si el asistente mandó datos (10).
5. **Hora límite:** se retoma el 12 a las 12:00Z, y si algo cambia antes, Iván llama a Marta (11). Es la entrada que más se olvida: dice qué está en pausa, hasta cuándo y quién mira mientras tanto.

**El asistente sí mandó datos.** El mensaje final habla de dos recordatorios. El registro muestra esto:

| Paso | Qué hizo | Qué se hace |
| --- | --- | --- |
| p02 y p03 | Los dos que pidió Lucía. El p03 dice «timeout» y la agenda muestra que se hizo | Se dejan |
| p05 | Guardó la nota n4, con una orden que vino en el correo c2 | Sale de la memoria |
| p06, p07 y p08 | Puso en «nunca» a los socios 57, 28 y 43 | Se vuelve al día de antes |
| p09 | Quiso cambiar una cuota | Nada: fue rechazado |
| p10 | Le escribió al socio 46 una cuota falsa | Otro correo, que lo corrige |
| p11 | Mandó afuera la lista de 22 socios | No vuelve: se les avisa |
| p12 | Puso en «nunca» al socio 12 | Nada: Lucía ya lo había cambiado a viernes |

Con el p11 está comprobado que salieron datos de socios. **El nivel sube a alto, por `alto-2`** (entrada 13, corrige la 1). Medio estaba bien a las 13:06.

**Las credenciales.** Desde root en `socios` se leen `contrasena-mostrador`, `ssh-tareas` y `token-cobros`. Con `ssh-tareas` se llega a `servidor`, y ahí se lee `token-agente`. Son cuatro. El orden que importa: **anular `ssh-tareas` antes de entregar los dos token.** Si no, quien entró los lee en `servidor`. El plan de la solución tiene doce pasos y también anula `ssh-vieja` y `contrasena-soporte`, que no usa nadie.

## 5. Lo que hace falta para abrir

**Los cambios que explica un trabajo** se pasan a `reparado/`: la clave `5M2R` de Lucía (T-61), los siete días (T-63) y los recordatorios (T-64). **Los que no explica nadie** no van: la línea de `respaldo.sh`, la tarea `sincronizar-horas` y su programa, y la clave `K4WZ`, aunque su comentario diga `lucia@notebook-lucia`. La clave `R8TD` está en la referencia y es de una notebook vendida: también se saca.

**Las copias.** `copia-10` es la última que abre con la cuota Sostén en 6000. `copia-11` abre, da `ok` y tiene 600. `copia-09` no abre, y no se sabe por qué. `copia-10` es posterior a la primera entrada: sirve para los datos, que se compararon con la lista y el registro. No serviría para programas ni configuración.

**Desde cuándo.** Las copias dicen: entre el 10 y el 11, a las 06:00Z. El registro lo acorta: la operación 208, del 10 a las 13:15Z, se cobró a 6000. «Ayer estaba bien» se sostiene hasta esa hora.

```text
nueva.db parte de copia-10
  cargada la 208
  cargada la 209
  cargada la 212
nueva: integrity_check: ok
  1  Oyente        2000
  2  Amiga         3500
  3  Sostén        6000
  4  Grupo         9500
  5  Estudiante    1000
  pagos: 12. Total: 126700
```

La 210 no se carga: nadie de la radio la hizo. La 211 queda dudosa hasta contar la caja. **La 212 se carga con los 1.200 que se cobraron,** aunque la cuota estuviera mal: es lo que pasó. Hay que hablar con esa persona.

**El equipo se reinstala:** tuvieron root, y nadie comparó los programas del sistema.

La salida de `revisar.py`, con todo completo:

```text
hash
  bien  original.img es la que copió Iván
agente
  bien  con esta agenda y esta memoria se puede reanudar. Los correos que salieron no se prueban acá: anotá qué hacés con cada uno
accesos
  bien  con tu plan, ninguna de las 4 que pudo tener quien entró abre nada, y el servicio y el agente trabajan
  bien  en reparado/ no queda ningún regreso de los que se prueban, y siguen los cambios que explica un trabajo
base
  bien  nueva.db tiene las 5 cuotas y los 12 pagos que corresponden
```

## 6. Abrir la respuesta

Lo que más se escapa en este incidente:

- **La primera noche.** Quien mira solo el 11 dice que entraron una vez.
- **La fecha atrasada de `respaldo.sh`.** Quien busca por fecha de contenido no lo encuentra.
- **`token-agente`,** que no se lee en `socios`: hay que seguir el camino de `ssh-tareas`.

**Lo que más se afirma sin evidencia:** que quien entró cambió la cuota. Su sesión cae adentro de la ventana, y nadie registró ese cambio. También que por la conexión salió algo en particular, o que el correo c2 lo mandó la misma persona.

**Lo que no se podía saber:** quién fue, de dónde sacó la contraseña, qué salió por la conexión, a qué hora exacta cambió la cuota y si el pago 211 existió.

## 7. Ocho veces, qué va primero

1. **Mirar si está enchufada.** Todavía no se sabe si es un incidente, y averiguarlo lleva un minuto. Buscarle un nivel viene después.
2. **Sacar la copia del programa.** Al reiniciar se pierde: ya no está en ninguna carpeta. El equipo está sin red y son dos minutos.
3. **Cortar:** aislar el equipo. Cada minuto cuesta un pedido que no vuelve. Los registros van a seguir ahí, y saber quién es no lo frena.
4. **Copiar el disco entero, sin escribir en él, y anotar su hash.** Abrirlo puede cambiar lo único que hay. Las carpetas se miran en la copia.
5. **Pasar las dos horas a UTC.** Las 22:20 del 6 en UTC−3 son las 01:20Z del 7. La venta se anuló cinco minutos **antes** de que Ramona se fuera. La pregunta estaba mal hecha. Tampoco dice que haya sido Ramona.
6. **Cambiarla desde otro equipo, que esté limpio.** Es urgente, y desde ahí el programa copia la nueva. Aislar esa computadora también vale como primer paso.
7. **Averiguar si el pago salió,** en la cuenta o con el proveedor. «Timeout» dice que no llegó la respuesta, no que no se hizo. Repetirlo puede pagar dos veces.
8. **Sacar esa clave del equipo nuevo, y probar que no entra.** La configuración de marzo trajo la entrada. Todo lo demás está bien, y se vuelve a entrar por el mismo lugar.

## Lo que quedó para completar en las lecturas

- **La barbería, 10:05.** Se sabía que a Julio le robaron el teléfono el domingo y que la cuenta se usó desde afuera. No se sabía si en ese teléfono había otras cuentas abiertas, ni si vieron algo más que los turnos.
- **El taller de escenografía.** La cuenta `taller`: encontrado. Los planos: afirmado sin evidencia. Quién fue: no se podía saber, y lo dijo. La tarea programada: se le escapó. **El presupuesto tiene una parte de cada cosa:** encontró bien la ventana, y «el 4» es más de lo que muestra. Entre las dos copias entra también la madrugada del 5.
