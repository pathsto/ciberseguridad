Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** no cuentan las afirmaciones 8 y 9 de la parte 2 ni los caminos c, d, e y f de la 3, con sus cortes y sus pruebas. Cada objetivo queda en «logrado» con lo demás.
-->

## 1. Qué pasó con la partida 118

Un párrafo, entre muchos posibles:

> A las 9:51:40, desde la sesión 23 de la cuenta `ismael`, se agregó `118;blancas` (A2, A3, F1). Esa sesión se cerró a las 11:10 (A4). A las 12:17:30, desde la sesión 21, que había empezado a las 9:02 con la cuenta `gaspar` (A1), alguien usó `su` y la contraseña de `ismael` para pasar a esa cuenta (A6). A las 12:18:43 pidió, con la regla de sudo de `ismael`, agregar un renglón al archivo (A7, J1), que se abrió un segundo después (A8). Entre las 12:00 y las 13:00 apareció `118;negras` (F2), y la última modificación es de las 12:18:44 (F3). Como vale la última, la liga muestra que ganaron las negras. Los registros no dicen quién estaba usando la sesión 21, cómo consiguió la contraseña ni cuál es el resultado correcto.

En A8, `uid=root` dice con qué permiso corría `tee`; `auid=gaspar`, con qué cuenta empezó la sesión. En J1, `_UID=ismael` es la cuenta que había tomado con `su`. Los tres datos son ciertos a la vez.

**El objetivo 1 queda en «logrado»** si están las dos cargas, cada una con su sesión, el paso a `ismael` con A6 y algo importante que no se sabe. Decir «lo hizo la cuenta `gaspar`» está bien. Decir «lo hizo Gaspar» como un hecho, no.

## 2. Las diez afirmaciones

| | Categoría | Qué la decide, o qué falta |
| --- | --- | --- |
| 1 | probada | A8 tiene `ses=21`, que empezó en A1. F2 y F3 unen esa apertura con el renglón |
| 2 | refutada | A8: `auid=gaspar ses=21` |
| 3 | no alcanza | Quién usaba la sesión 21. Una cámara, por ejemplo, o alguien que estuviera ahí |
| 4 | probada | A6: `su` pide la contraseña de `ismael` y dice `success` |
| 5 | refutada | A8: fue la 21. La 23 ya estaba cerrada (A4) |
| 6 | refutada | J2: el proceso fue `logger`, con la cuenta `berta`, desde la sesión 24 |
| 7 | no alcanza | Para qué se mandó: hay que preguntar, o encontrar un mensaje que lo diga |
| 8 | probada | K4, doce minutos después de la baja |
| 9 | no alcanza | El registro de `actas`. K4 dice que se entregó un ticket, no que se usó |
| 10 | refutada | F3: la última modificación es de las 12:18:44, anterior a A10 |

Las que más se discuten:

- **3.** Todo pasó en la sesión de Gaspar. Pero una sesión abierta la puede usar otra persona, y la cuenta no es la persona.
- **6 y 7.** El nombre `posiciones` lo eligió quien mandó el mensaje. Eso desmiente la 6. No dice por qué lo hizo, y puede haber una explicación común.
- **10.** Abrir para escribir no es escribir.

**El objetivo 2 queda en «logrado»** si las diez coinciden, cada una con su renglón, y si cada «no alcanza» tiene un dato que la decidiría.

## 3. Qué acceso retirar

**a y b:**

| | ¿Sirve? | ¿Hasta cuándo? | Por qué la baja lo cortó o no | Cómo se corta |
| --- | --- | --- | --- | --- |
| a | no | — | SSH mira al entrar si la cuenta está vencida | Ya está |
| b | **sí** | Sin fecha | El vencimiento se mira al entrar, y esta sesión empezó antes | Cerrar la sesión 21: `loginctl terminate-session 21` |
| c | no | — | `-allow_tix` frena el ticket inicial. Lo muestra K3 | Ya está |
| d | **sí** | 19:04 | `pagos` mira el ticket y su lista. La baja no tocó ninguno de los dos | Sacar a Gaspar de la lista de `pagos` |
| e | **sí** | 19:04 | Lo mismo en `actas`. Con el ticket inicial de K1 se pudo pedir este después de la baja | Sacarlo de la lista de `actas` |
| f | **sí** | Sin fecha | `sala` miró el ticket una vez, a las 10:20 | Bloquearlo en `sala` **y** cerrar su conexión |
| g | **sí** | 14:55 | La puerta mira el permiso y su lista, que está vacía | Poner `t-61` en la lista de retirados |
| h | **sí** | 21:30 | La sesión es de `tablas`, que no vuelve a preguntar | Cerrar su sesión en `tablas` |
| i | **sí** | Hasta que se cambie la contraseña | La baja fue sobre `gaspar`, y esta es otra cuenta | Ismael cambia su contraseña |

Ninguno de estos cortes afecta a otra persona, salvo el último: Ismael tiene que usar la contraseña nueva. En g, el agente sigue trabajando con otros permisos.

En d y e, un servicio puede aceptar el ticket unos minutos más, por la tolerancia del reloj.

Dos que se suelen escapar:

- **f.** Cerrar la conexión no alcanza. `-allow_tix` frena el ticket inicial, y el de K1 sigue sirviendo hasta las 19:04 para pedir otros: así salió K4. Con uno para `sala`, vuelve a entrar.
- **i.** Es fácil mirar solo lo que lleva el nombre de Gaspar. A las 12:17 esa contraseña se usó desde su sesión.

Cambiar la clave de `pagos` también corta el ticket de K2. Obliga a todas las personas a pedir otro, y con K1 Gaspar puede pedir uno nuevo. La lista es mejor.

**c. Un orden posible:**

1. Guardar lo que se puede perder: una copia de `resultados.csv` como está, los registros y la lista de sesiones y procesos abiertos.
2. Avisarle a Ismael por otro medio. Cambia su contraseña. Se mira que no haya otra sesión de `ismael`.
3. Cerrar la sesión 21.
4. Sacar a Gaspar de las listas de `pagos` y `actas`, y bloquearlo en `sala`.
5. Cerrar su conexión de `sala` y su sesión de `tablas`.
6. Retirar `t-61` y revisar qué escribió el agente en `abril.csv`.
7. Preguntarle a Ismael cuál es el resultado de la 118. Corregirlo con un renglón nuevo, sin borrar los otros.

Si primero se cierra la sesión 21 y la contraseña queda para más tarde, quien la conoce vuelve a entrar como `ismael`.

**La cuenta de Ismael** sigue abierta: alguien la usó, y nada muestra que haya sido él. **La de Berta**, también. J2 muestra que desde su sesión se mandó un mensaje con otro nombre. No muestra que haya cambiado el archivo. Se le pregunta.

**d. Pruebas:**

| Tiene que fallar | Tiene que andar |
| --- | --- |
| Entrar a `torre` como `ismael` con la contraseña vieja | Ismael entra con la nueva y agrega un resultado |
| Usar `pagos` con el ticket de K2 | Berta usa `pagos` |
| Volver a conectarse a `sala` como Gaspar | `agente-fixture` lee el fixture con un permiso nuevo de otra persona |
| Un pedido a la puerta con `t-61` | `posiciones` arma la tabla |

El pedido con `t-61` se prueba antes de las 14:55, y el ticket de K2, antes de las 19:04. Más tarde fallan porque vencieron, y la prueba no dice nada de tu corte.

También sirve comprobar que la sesión vieja de `tablas` ya no entra.

**El objetivo 3 queda en «logrado»** si:

- los nueve caminos coinciden, con su hora y su porqué;
- cada uno que sirve tiene un corte que de verdad lo corta, y `sala` tiene los dos;
- guardaste antes de cortar, y la contraseña de `ismael` cambia antes de cerrar la sesión 21 o enseguida;
- Ismael y Berta pueden seguir trabajando, o limitaste a Berta con una razón que no la da por culpable;
- hay tres pruebas que fallan y tres que andan, ciertas con lo que decidiste.

## 4. La puerta

**a. Una función que cumple:**

```python
def decidir(cabecera, campos, llama, permiso, ahora, retirados):
    if str(cabecera.get("typ")).lower() not in ("at+jwt", "application/at+jwt"):
        return False
    if campos.get("iss") != EMISOR:
        return False
    destinos = campos.get("aud")
    if isinstance(destinos, str):
        destinos = [destinos]
    if not destinos or "fixture" not in destinos:
        return False
    if "exp" not in campos or ahora >= campos["exp"]:
        return False
    if "act" in campos:
        actor = campos["act"].get("sub")
    else:
        actor = campos.get("sub")
    if actor is None or actor != llama:
        return False
    if permiso not in campos.get("scope", "").split():
        return False
    if retirados is None or "jti" not in campos or campos["jti"] in retirados:
        return False
    return True
```

La tuya puede ser distinta. Lo que importa es que pase estos casos.

**b. 26 casos.** Reemplazá los cinco de `puerta.py` por estos y corré `python3 puerta.py`. Con tu función, todos tienen que decir `bien`. Si no tenés Python, seguí a mano los catorce de la tabla de abajo y los que esperan `True`:

```python
caso("el permiso de las 14:30", True)
caso("un token de identidad", False, tipo="JWT")
caso("sin tipo", False, tipo=FALTA)
caso("el tipo en mayúsculas", True, tipo="AT+JWT")
caso("la forma larga del tipo", True, tipo="application/at+jwt")
caso("otro emisor que empieza igual", False, iss=EMISOR + "-juvenil")
caso("sin emisor", False, iss=FALTA)
caso("destinatario parecido", False, aud="fixture-juvenil")
caso("destinatario en una lista", True, aud=["actas", "fixture"])
caso("una lista sin fixture", False, aud=["fixture-juvenil"])
caso("sin destinatario", False, aud=FALTA)
caso("un minuto antes de vencer", True, ahora=894)
caso("a la hora exacta de vencer", False, ahora=895)
caso("sin vencimiento", False, exp=FALTA)
caso("lo trae otro agente", False, llama="agente-avisos")
caso("lo trae la persona, y es del agente", False, llama="gaspar")
caso("sin actor, lo usa su dueño", True, llama="gaspar", act=FALTA)
caso("sin actor, lo trae otro", False, llama="agente-avisos", act=FALTA)
caso("un permiso que empieza igual", False, scope="fixture:leer-borradores")
caso("sin permisos", False, scope=FALTA)
caso("retirado", False, retirados=["t-61"])
caso("retiraron otro", True, retirados=["t-60"])
caso("la lista no se pudo leer", False, retirados=None)
caso("sin número", False, jti=FALTA)
caso("un tipo que termina igual", False, tipo="no-at+jwt")
caso("un actor sin nombre", False, llama="gaspar", act={})
```

El programa de hoy da `REVISAR` en catorce:

| Caso | Qué hace hoy | Por qué |
| --- | --- | --- |
| sin tipo | lo acepta | Rechaza uno malo en lugar de pedir el bueno |
| otro emisor que empieza igual | lo acepta | `startswith` mira solo el comienzo |
| destinatario parecido | lo acepta | `in`, en un texto, busca un pedazo |
| a la hora exacta de vencer | lo acepta | `>` en lugar de `>=` |
| sin actor, lo trae otro | lo acepta | Sin `act` no compara a quien llama |
| un permiso que empieza igual | lo acepta | `in`, otra vez en un texto |
| la lista no se pudo leer | lo acepta | `None` cuenta como «no hay lista» |
| sin número | lo acepta | Con la lista vacía ni mira el `jti` |
| un tipo que termina igual | lo acepta | Solo rechaza el tipo «JWT» |
| un actor sin nombre | lo acepta | Un `act` vacío cuenta como si no estuviera |
| sin emisor, sin destinatario, sin vencimiento, sin permisos | se corta | `campos["…"]` falla si el campo no está |

**c.** Desde que la puerta ve la lista, rechaza lo que se pida con `t-61`. Sin la lista, serviría hasta las 14:55. Lo que el agente ya escribió queda escrito. Hay que revisar `abril.csv`: P2 es de las 14:20, después de la baja, y se cumplió porque la puerta no se había enterado.

**El objetivo 4 queda en «logrado»** si tu función da `bien` en los 26, corridos o seguidos a mano como dice arriba, si tus ocho casos esperan lo correcto, si seis fallan con el programa de hoy por razones distintas y si contestaste la c.

## Cómo seguir

Si los cuatro están en «logrado», elegí un dato de cada uno, comprobalo y cerrá el desafío. Si uno quedó en «todavía no», corregí esa parte y volvé a comparar.

Si un asistente te dijo otra cosa, pedile el renglón o el caso exacto y comprobalo vos.

Para ver que lo entendiste, contestá sin mirar: ¿qué cambiaría en la tabla de la parte 3 si los tickets duraran una hora? ¿Y si Ismael entrara solo con una clave y su contraseña estuviera bloqueada?

> **Fuente:** qué es el auid y qué anota cada renglón, de [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html) y [pam_loginuid(8)](https://manpages.debian.org/trixie/libpam-runtime/pam_loginuid.8.en.html); los campos con guion bajo, de [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html); `-allow_tix`, de [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html), del MIT; los permisos prestados, del [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §4.1; el tipo `at+jwt`, del [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html), §2.1 y §4, y `aud`, `exp` y `jti`, del [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html), §4.1. Están en inglés y solo se enlazan. El 23 de diciembre de 2026 corrimos la función y los casos con Python, y repetimos en Ubuntu 24.04 el paso de una cuenta a otra con `su` y `sudo`: la auditoría y el journal conservaron la cuenta y la sesión del comienzo. Los tickets se siguieron a mano, con lo que muestra el laboratorio de la clase 12.
