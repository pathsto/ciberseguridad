# Un reino para dos servicios

La práctica suma 180 minutos en ocho partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 8, **sin ayuda**. Todo es gratis y sin cuentas.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **En tu máquina virtual con Debian 13:** hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas predicciones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. El reino es de prueba: vive en una carpeta tuya, escucha solo en `127.0.0.1`, la dirección con la que una máquina se habla a sí misma, y nadie llega desde afuera.

## 1. Armar el reino (25 min)

1. En la máquina virtual, conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Entrá con `cd` en `tramos/seguridad-sistemas/labs/12-un-reino-de-prueba`. Para confirmar, `ls` tiene que mostrar `crear.sh`.
2. Instalá los programas. Son dos comandos, uno por renglón:

   ```sh
   sudo env DEBIAN_FRONTEND=noninteractive apt install krb5-kdc krb5-admin-server krb5-user python3-gssapi
   sudo systemctl disable --now krb5-kdc krb5-admin-server
   ```

   El primero instala el KDC, la herramienta de administración, los programas de la persona y una biblioteca de Python. `DEBIAN_FRONTEND=noninteractive` evita las preguntas sobre un reino que no vas a usar. Los paquetes traen dos servicios del sistema, y el segundo comando los apaga: el laboratorio arranca su propio KDC con tu usuario. Si durante la instalación ves que esos servicios no pudieron arrancar, no importa: no tienen un reino.
3. Corré `bash crear.sh`. Sin `sudo`. Arma el reino `MAREAS.EXAMPLE` en la carpeta `trabajo/`, con dos personas, Celia y Omar, y dos servicios, `planillas` y `boyas`. Muestra las contraseñas de práctica.
4. Comprobá que el KDC escucha solo para esta máquina: `ss -lntu` muestra los puertos abiertos. Buscá los renglones del `7088`. ¿Qué dirección tienen adelante?
5. Prepará la terminal para Celia: `source entorno.sh celia`. `source` carga unas variables que les dicen a los programas de Kerberos que usen este reino. En cada terminal nueva hay que repetirlo.
6. Mirá quién existe: `kadmin.local list_principals`. Encontrá las dos personas y los dos servicios. Después `klist -k trabajo/servicios/planillas/keytab`: muestra de quién es la clave guardada y su número de versión, **KVNO**. No muestra la clave.

Si algo falla, mirá «Si algo falla» en el README. Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.

Sin instalar: leé `crear.sh` y las **salidas A**. ¿En qué renglón de la configuración se decide que nadie llegue desde afuera?

**Para retomar:** el reino queda en `trabajo/`. Si reiniciás la máquina, corré `bash kdc.sh arrancar` y otra vez `source entorno.sh celia`.

## 2. Una lectura en inglés (20 min)

Abrí el [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html) y leé el §1.1, «The Kerberos Protocol». Llama *client* a la persona con su computadora, *application server* al servicio, y separa el KDC en dos ventanillas: la que comprueba a la persona (*AS*) y la que entrega tickets a quien ya tiene uno (*TGS*). Contestá:

1. ¿En qué cosas dice el primer párrafo que Kerberos **no** se apoya? Nombrá dos.
2. ¿Qué dos cosas forman las credenciales que recibe la persona?
3. ¿Con qué clave va cifrado el ticket que se le manda al servicio?
4. Si alguien copia un ticket al pasar, ¿qué le falta para usarlo?
5. ¿Qué parte de una conexión queda comprobada, si el programa no protege lo que sigue?

**Para retomar:** guardá tus respuestas.

## 3. Dos tickets (20 min)

1. `klist` muestra los tickets guardados. Predecí qué dice ahora y correlo.
2. Pedí el ticket inicial: `kinit celia`, con la contraseña que mostró `crear.sh` (está en `trabajo/contrasenas.txt`). Mientras la escribís no se ve nada: es así. Si sale bien, no contesta nada.
3. `klist` otra vez. `krbtgt/MAREAS.EXAMPLE` es el ticket inicial. Anotá `Expires`: la fecha va como mes/día/año.
4. **Predecí:** vas a pedir el ticket de `planillas`. ¿Cuántos renglones va a mostrar `klist` después? ¿Te va a pedir la contraseña? ¿Cuándo va a vencer el nuevo?
5. Pedilo con `kvno planillas/faro.example`. `kvno` pide el ticket de un servicio y dice el número de versión de la clave con la que está cifrado. Compará ese número con el del keytab de la parte 1. Después corré `klist`.
6. Mirá lo que anotó el KDC: `bash kdc.sh registro` resume los pedidos, uno por renglón. `AS_REQ` es un pedido a la primera ventanilla y `TGS_REQ`, a la segunda. `ISSUE` quiere decir «entregado». `NEEDED_PREAUTH` es el KDC pidiendo una prueba de que sabés la contraseña: aparece en cada `kinit` y no es un error.
7. Empezá el dibujo de la **secuencia de pedidos**: tres columnas, la persona con su computadora, el KDC y el servicio. Una flecha por cada pedido y cada respuesta que viste.

Sin instalar: **salidas B**.

**Para retomar:** guardá el dibujo.

## 4. El servicio comprueba (20 min)

`pedir.py` hace de programa de la persona: arma un pedido de entrada y lo deja en un archivo. `servicio.py` hace de servicio: lee ese archivo, su keytab y su lista `permitidos.txt`. En la vida real el pedido viaja por la red; con un archivo se puede mirar.

1. Abrí `servicio.py` y buscá los archivos que lee. ¿Alguno tiene la contraseña de Celia?
2. **Predecí** si el registro del KDC va a tener más renglones después de los próximos dos comandos. Corré `python3 pedir.py planillas && python3 servicio.py planillas`. `&&` corre el segundo enseguida, si el primero salió bien. Conviene hacerlo así siempre: un pedido con más de 30 segundos se rechaza por viejo. Después, mirá otra vez `bash kdc.sh registro`.
3. Repetí los dos y, enseguida, corré `python3 servicio.py planillas` una vez más, con el mismo pedido. ¿Qué contesta? ¿Qué dato del pedido le permite notarlo?
4. **Con el KDC apagado.** Corré `bash kdc.sh apagar`. Predecí los tres resultados y después probá:

   | Comando | Predicción | Resultado |
   | --- | --- | --- |
   | `python3 pedir.py planillas && python3 servicio.py planillas` | | |
   | `python3 pedir.py boyas` | | |
   | `kinit celia` | | |

   Volvé a prenderlo con `bash kdc.sh arrancar`. Si `kinit` borró algo, `klist` lo muestra: Celia tiene que seguir con sus dos tickets. Si no están, corré `kinit celia` y `kvno planillas/faro.example`.
5. Agregá las flechas al dibujo. ¿Cuáles no pasan por el KDC?

Sin instalar: leé los dos programas y las **salidas C**.

**Para retomar:** guardá la tabla y el dibujo. Los tickets duran ocho horas: si volvés otro día, empezá con `kinit celia` y `kvno planillas/faro.example`.

## 5. La baja (30 min)

Celia deja la estación. Tiene un ticket inicial y uno de `planillas`. Todavía **no** tiene el de `boyas`: mirá `klist`. Si aparece, corré `kdestroy`, que borra los tickets guardados, y pedí otra vez los dos primeros.

1. En `trabajo/respuestas.txt` hay una tabla con once renglones. **Antes de probar**, copiá los seis primeros en tu cuaderno y escribí tu predicción para cada uno: `corta` o `sigue`.
2. Dá la baja:

   ```sh
   kadmin.local modify_principal -allow_tix celia
   kadmin.local get_principal celia
   ```

   El primero no contesta nada si sale bien. El segundo muestra la cuenta: buscá `DISALLOW_ALL_TIX` en `Attributes`.
3. Probá los tres casos **por separado** y en este orden. Anotá el mensaje de cada uno:
   - El ticket de `planillas` que ya tenía: `python3 pedir.py planillas && python3 servicio.py planillas`.
   - El de otro servicio, con el ticket inicial que ya tenía: `python3 pedir.py boyas && python3 servicio.py boyas`.
   - Un ticket inicial nuevo: `kinit celia`.
4. Buscá los tres en el registro: `bash kdc.sh registro`. ¿Cuál no dejó ningún renglón? ¿Por qué?
5. **Hasta cuándo.** Los tickets de ocho horas son largos para esperar. Repetí con uno de un minuto. `+allow_tix` deshace la baja y `-l` pide una duración. Correlos de a uno; el `kinit` te pide la contraseña:

   ```sh
   kadmin.local modify_principal +allow_tix celia
   kinit -l 1m celia
   kvno planillas/faro.example
   kadmin.local modify_principal -allow_tix celia
   ```

   Enseguida, probá `planillas` una vez, corré `kvno boyas/faro.example` y mirá `klist`. ¿A qué hora vence el de `boyas`, que pediste más tarde? Si alguno contesta «Ticket expired», se te pasó el minuto: repetí los cuatro comandos.
6. Esperá a que pase la hora de `Expires`. Predecí y repetí las tres pruebas del punto 3. Este reino tolera 30 segundos de diferencia entre relojes, en lugar de los cinco minutos habituales. Si mirás el registro, puede haber algún `AS_REQ` que no pediste: cerca del vencimiento, la biblioteca de `pedir.py` intenta conseguir sola un ticket inicial.
7. Completá los seis primeros renglones de `trabajo/respuestas.txt` con lo que **observaste**. Con `nano trabajo/respuestas.txt` se edita; Ctrl+O y Enter guardan, Ctrl+X sale.

Fijate quién contesta en el punto 6: el programa de la persona, que ni manda un ticket vencido. Esta prueba no muestra qué haría el servicio si le llegara.

Sin instalar: **salidas D**.

**Para retomar:** guardá la tabla con las predicciones y los resultados.

## 6. Cortar antes de que venza (25 min)

1. Deshacé la baja, `kadmin.local modify_principal +allow_tix celia`, y pedí tickets nuevos: `kinit celia` y `kvno planillas/faro.example`.
2. **Por la lista.** Abrí `trabajo/servicios/planillas/permitidos.txt` con `nano` y borrá el renglón de Celia. Predecí y probá `planillas` y `boyas`, con `pedir.py` y `servicio.py`. Fijate en los dos renglones que da `planillas`: ¿qué comprobó y qué negó? Volvé a poner el renglón: `celia@MAREAS.EXAMPLE`.
3. **Por la clave.** Prepará también a Omar, en otra terminal, dentro de la misma carpeta: `source entorno.sh omar`, `kinit omar` y `python3 pedir.py planillas && python3 servicio.py planillas`. Entra. Ahora, en la terminal de Celia, dale una clave nueva al servicio:

   ```sh
   kadmin.local ktadd -k trabajo/servicios/planillas/keytab planillas/faro.example
   klist -k trabajo/servicios/planillas/keytab
   ```

   `ktadd` crea una clave nueva en el KDC y la agrega al keytab. ¿Cuántas versiones hay? Predecí y probá `planillas` con los tickets de Celia, sin pedir otros.
4. Sacá la vieja, predecí para Celia y para Omar, y probá en las dos terminales. De a una: las dos usan el mismo archivo de pedido.

   ```sh
   kadmin.local ktremove -k trabajo/servicios/planillas/keytab planillas/faro.example old
   ```

5. ¿Qué tiene que hacer Omar para volver a entrar? Probalo.
6. Completá los cinco renglones que faltan de `trabajo/respuestas.txt` y corré `bash check.sh`. Arma **otro** reino, hace cada cambio, mide qué pasa y lo compara con tu tabla. Tarda poco más de un minuto. Con `REVISAR` marca lo que no coincide: volvé a hacer esa prueba y leé el mensaje.

Sin instalar: **salidas E**, y compará tu tabla con la solución.

Al terminar, `bash kdc.sh apagar` apaga el KDC. Para borrar todo: `rm -r trabajo`.

**Para retomar:** guardá la tabla completa.

## 7. El mismo dibujo en Active Directory (15 min)

Leé en [Kerberos authentication overview](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview), de Microsoft, la sección «How Kerberos authentication works».

1. Copiá tu dibujo y ponele a cada pieza el nombre que tiene en Active Directory. Usá esta lista: dominio, controlador de dominio, base de AD DS, SPN (*service principal name*), cuenta deshabilitada, TGT.

   | En el laboratorio | En Active Directory |
   | --- | --- |
   | El reino `MAREAS.EXAMPLE` | |
   | El KDC, en `127.0.0.1:7088` | |
   | La base de `trabajo/kdc/` | |
   | `planillas/faro.example` | |
   | `krbtgt/MAREAS.EXAMPLE` en `klist` | |
   | `-allow_tix celia` | |

2. Una pieza de Active Directory no está en tu laboratorio: la que contesta en qué grupos está Celia. ¿Cuál es, y qué usaste vos en su lugar?
3. Marcá el renglón de tu tabla de la parte 5 que **no** pasarías a Active Directory sin probarlo. La lectura 3 dice por qué.

**Para retomar:** guardá el esquema.

## 8. El taller de vitrales (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un taller de vitrales tiene un reino de MIT Kerberos. Los tickets duran diez horas, no se renuevan y la tolerancia del reloj es de cinco minutos. `hornos` mira el ticket y su lista en cada pedido. `bocetos` mira el ticket y su lista **solo al abrir una sesión**. Todo es del 15 de octubre de 2026.

| | Constancia |
| --- | --- |
| A | 08:02, KDC: `AS_REQ` … `ISSUE`, `raul` para `krbtgt/VITRALES.EXAMPLE` |
| B | 08:05, KDC: `TGS_REQ` … `ISSUE`, `raul` para `hornos` |
| C | 11:30, administración: `modify_principal -allow_tix raul` |
| D | 11:41, KDC: `AS_REQ` … `CLIENT LOCKED OUT`, `raul` |
| E | 12:10, KDC: `TGS_REQ` … `ISSUE`, `raul` para `bocetos` |
| F | 12:11, `bocetos`: es `raul`, está en mi lista, sesión abierta |
| G | 12:20, sacan a `raul` de la lista de `hornos`. 12:25, `hornos`: es `raul`, no está en mi lista, rechazado |
| H | 18:30, `bocetos`: la sesión de las 12:11 sigue abierta y acaba de guardar un cambio |

Este es el informe que circula:

1. «El cambio de las 11:30 no llegó a aplicarse: a las 12:10 el KDC todavía entregó un ticket.»
2. «Para conseguir el ticket de las 12:10 hubo que volver a escribir la contraseña de Raúl.»
3. «A las 12:25, `hornos` comprobó que el pedido era de `raul` y lo rechazó igual.»
4. «A las 18:30 la sesión de `bocetos` no podía seguir abierta: los tickets vencieron a las 18:02.»
5. «Raúl entró a `bocetos` para llevarse diseños.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- a qué hora vence el ticket de `bocetos` y por qué;
- qué había que hacer a las 11:30, además de lo que se hizo, para que Raúl no usara ninguno de los dos servicios desde ese momento;
- cómo comprobarías cada una de esas medidas;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son salidas reales de este laboratorio. Las corrió `probar.sh` el 23 de diciembre de 2026 en la comprobación automática del repositorio, en GitHub: un contenedor de Debian 13, un usuario común, MIT Kerberos 1.21.3 y sin red. No se corrieron en una máquina virtual. Acortamos la ruta de la carpeta. Las horas son UTC, y muchos pasos caen en el mismo segundo porque los hizo un programa. En tu reino cambian las contraseñas, las horas y los tamaños.

**Salidas A.** Crear el reino:

```text
$ bash crear.sh
El KDC corre y escucha solo en 127.0.0.1:7088.
Reino MAREAS.EXAMPLE listo. Contraseñas de práctica, en trabajo/contrasenas.txt:
celia  bajamar-949567
omar   bajamar-62192d
```

Los puertos, la lista de principals y el keytab de `planillas`:

```text
$ ss -lntu
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:Port
udp   UNCONN 0      0          127.0.0.1:7088      0.0.0.0:*
tcp   LISTEN 0      5          127.0.0.1:7088      0.0.0.0:*
$ kadmin.local list_principals
K/M@MAREAS.EXAMPLE
boyas/faro.example@MAREAS.EXAMPLE
celia@MAREAS.EXAMPLE
kadmin/admin@MAREAS.EXAMPLE
kadmin/changepw@MAREAS.EXAMPLE
krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
omar@MAREAS.EXAMPLE
planillas/faro.example@MAREAS.EXAMPLE
$ klist -k trabajo/servicios/planillas/keytab
Keytab name: FILE:trabajo/servicios/planillas/keytab
KVNO Principal
---- --------------------------------------------------------------------------
   2 planillas/faro.example@MAREAS.EXAMPLE
```

**Salidas B.** Antes de pedir nada:

```text
$ klist
klist: No credentials cache found (filename: trabajo/tickets/celia)
```

El ticket inicial y el de `planillas`:

```text
$ kinit celia
Password for celia@MAREAS.EXAMPLE:
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
$ kvno planillas/faro.example
planillas/faro.example@MAREAS.EXAMPLE: kvno = 2
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
```

El registro. En esta corrida, antes del `kinit` bueno hubo uno con la contraseña mal escrita, a propósito: son los dos primeros renglones.

```text
$ bash kdc.sh registro
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ PREAUTH_FAILED: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ ISSUE: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 TGS_REQ ISSUE: celia@MAREAS.EXAMPLE for planillas/faro.example@MAREAS.EXAMPLE
```

**Salidas C.** Un pedido, y el mismo pedido otra vez:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 servicio.py planillas
planillas: RECHAZADO. No pude comprobar quién es: Request is a replay
```

El registro tenía 5 renglones de pedidos antes de estos comandos y 5 después. Con el KDC apagado:

```text
$ bash kdc.sh apagar
El KDC está apagado.
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py boyas
No se pudo armar el pedido: Cannot contact any KDC for realm 'MAREAS.EXAMPLE'
$ kinit celia
kinit: Cannot contact any KDC for realm 'MAREAS.EXAMPLE' while getting initial credentials
$ bash kdc.sh arrancar
El KDC corre y escucha solo en 127.0.0.1:7088.
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
```

**Salidas D.** La baja:

```text
$ kadmin.local modify_principal -allow_tix celia
$ kadmin.local get_principal celia
Principal: celia@MAREAS.EXAMPLE
Expiration date: [never]
Last password change: Wed Dec 23 21:11:46 UTC 2026
Password expiration date: [never]
Maximum ticket life: 0 days 08:00:00
Maximum renewable life: 0 days 00:00:00
Last modified: Wed Dec 23 21:11:47 UTC 2026 (celia/admin@MAREAS.EXAMPLE)
Last successful authentication: Wed Dec 23 21:11:47 UTC 2026
Last failed authentication: Wed Dec 23 21:11:47 UTC 2026
Failed password attempts: 0
Number of keys: 1
Key: vno 1, aes256-cts-hmac-sha384-192
MKey: vno 1
Attributes: DISALLOW_ALL_TIX REQUIRES_PRE_AUTH
Policy: [none]
```

Las tres pruebas, con los tickets de ocho horas:

```text
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py boyas
Pedido para boyas, con los tickets de celia: trabajo/pedido-boyas.bin, 825 bytes.
$ python3 servicio.py boyas
boyas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
boyas: ENTRA. Está en mi lista.
$ kinit celia
kinit: Client's credentials have been revoked while getting initial credentials
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  boyas/faro.example@MAREAS.EXAMPLE
```

El registro, desde el principio:

```text
$ bash kdc.sh registro
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ PREAUTH_FAILED: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ ISSUE: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 TGS_REQ ISSUE: celia@MAREAS.EXAMPLE for planillas/faro.example@MAREAS.EXAMPLE
21:11:47 TGS_REQ ISSUE: celia@MAREAS.EXAMPLE for boyas/faro.example@MAREAS.EXAMPLE
21:11:47 AS_REQ CLIENT LOCKED OUT: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
```

Con tickets de un minuto:

```text
$ kadmin.local modify_principal +allow_tix celia
$ kinit -l 1m celia
Password for celia@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:50  12/23/26 21:12:50  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:50  12/23/26 21:12:50  planillas/faro.example@MAREAS.EXAMPLE
$ kadmin.local modify_principal -allow_tix celia
```

Unos veinte segundos después, todavía sin vencer:

```text
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py boyas
Pedido para boyas, con los tickets de celia: trabajo/pedido-boyas.bin, 844 bytes.
$ python3 servicio.py boyas
boyas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
boyas: ENTRA. Está en mi lista.
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:50  12/23/26 21:12:50  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:50  12/23/26 21:12:50  planillas/faro.example@MAREAS.EXAMPLE
12/23/26 21:12:10  12/23/26 21:12:50  boyas/faro.example@MAREAS.EXAMPLE
```

Este pedido se armó cinco segundos antes de la hora de vencimiento:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
```

Y esto pasó desde cuatro segundos después de esa hora. El primer comando es el servicio, que lee el pedido anterior; los otros son pedidos nuevos:

```text
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py planillas
No se pudo armar el pedido: Ticket expired
$ python3 pedir.py boyas
No se pudo armar el pedido: Ticket expired
$ kinit celia
kinit: Client's credentials have been revoked while getting initial credentials
```

**Salidas E.** Baja deshecha y tickets nuevos:

```text
$ kadmin.local modify_principal +allow_tix celia
$ kinit celia
Password for celia@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

Sin Celia en la lista de `planillas`:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: RECHAZADO. celia@MAREAS.EXAMPLE no está en mi lista.
$ python3 pedir.py boyas
Pedido para boyas, con los tickets de celia: trabajo/pedido-boyas.bin, 825 bytes.
$ python3 servicio.py boyas
boyas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
boyas: ENTRA. Está en mi lista.
```

Celia otra vez en la lista. En la terminal de Omar:

```text
$ kinit omar
Password for omar@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de omar: trabajo/pedido-planillas.bin, 827 bytes.
$ python3 servicio.py planillas
planillas: es omar@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

Una clave nueva para `planillas`, y Celia con los tickets de antes:

```text
$ kadmin.local ktadd -k trabajo/servicios/planillas/keytab planillas/faro.example
Entry for principal planillas/faro.example with kvno 3, encryption type aes256-cts-hmac-sha384-192 added to keytab WRFILE:trabajo/servicios/planillas/keytab.
$ klist -k trabajo/servicios/planillas/keytab
Keytab name: FILE:trabajo/servicios/planillas/keytab
KVNO Principal
---- --------------------------------------------------------------------------
   2 planillas/faro.example@MAREAS.EXAMPLE
   3 planillas/faro.example@MAREAS.EXAMPLE
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

Sin la clave vieja, Celia:

```text
$ kadmin.local ktremove -k trabajo/servicios/planillas/keytab planillas/faro.example old
Entry for principal planillas/faro.example with kvno 2 removed from keytab WRFILE:trabajo/servicios/planillas/keytab.
$ klist -k trabajo/servicios/planillas/keytab
Keytab name: FILE:trabajo/servicios/planillas/keytab
KVNO Principal
---- --------------------------------------------------------------------------
   3 planillas/faro.example@MAREAS.EXAMPLE
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: RECHAZADO. No pude comprobar quién es: Cannot find key for planillas/faro.example@MAREAS.EXAMPLE kvno 2 in keytab
```

Y Omar:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de omar: trabajo/pedido-planillas.bin, 827 bytes.
$ python3 servicio.py planillas
planillas: RECHAZADO. No pude comprobar quién es: Cannot find key for planillas/faro.example@MAREAS.EXAMPLE kvno 2 in keytab
$ kinit omar
Password for omar@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de omar: trabajo/pedido-planillas.bin, 827 bytes.
$ python3 servicio.py planillas
planillas: es omar@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

> **Fuente:** la lectura de la parte 2 es el §1.1 del [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html), que solo se enlaza. `kinit`, `klist` y sus salidas, de [Ticket management](https://web.mit.edu/kerberos/krb5-latest/doc/user/tkt_mgmt.html); [`kvno`](https://web.mit.edu/kerberos/krb5-latest/doc/user/user_commands/kvno.html); `modify_principal`, `ktadd` y `ktremove`, de [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html); cómo se arma un reino, de [Installing KDCs](https://web.mit.edu/kerberos/krb5-latest/doc/admin/install_kdc.html). Las cuatro, de MIT Kerberos, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: comandos adaptados a un reino propio y explicaciones nuevas. La lectura de la parte 7 es de Microsoft Learn y solo se enlaza. El laboratorio y los casos son propios.
