# Una resolución de referencia

Las salidas son las guardadas en la práctica. En tu reino cambian las contraseñas, las fechas y los tamaños.

## 1. El reino

Los dos renglones del `7088`, uno de UDP y otro de TCP, tienen adelante `127.0.0.1`. Si dijeran `0.0.0.0`, escucharía en todas las direcciones de la máquina. Lo deciden `kdc_listen` y `kdc_tcp_listen` en `trabajo/kdc.conf`.

En la lista de principals hay algunos que no creaste: `krbtgt/MAREAS.EXAMPLE` es el propio KDC, para el que se piden los tickets iniciales, y `K/M` guarda la clave maestra que cifra la base.

**Lo que esto no demuestra:** que el reino sea seguro para usarlo de verdad. Las contraseñas están escritas en un archivo y el KDC comparte la máquina con los servicios.

## 2. La lectura

1. En lo que afirma el sistema operativo del otro equipo, en las direcciones de red, en que todos los equipos estén en un lugar físicamente seguro. Tampoco supone que nadie lea o cambie lo que viaja.
2. Un ticket para el servicio y una clave de sesión.
3. Con la del servicio.
4. La clave de sesión, para armar un autenticador con la hora.
5. El comienzo. Si el programa no cifra ni protege lo que sigue, nada asegura que los mensajes posteriores vengan de la misma persona.

## 3 y 4. La secuencia

| | Quién | A quién | Qué | ¿Pasa por el KDC? |
| --- | --- | --- | --- | --- |
| 1 | Celia | KDC | Pide el ticket inicial. El KDC le pide una prueba, y ella manda la hora cifrada con su clave (`AS_REQ`) | Sí |
| 2 | KDC | Celia | Ticket inicial y una clave de sesión | Sí |
| 3 | Celia | KDC | Muestra el ticket inicial y pide uno para `planillas` (`TGS_REQ`) | Sí |
| 4 | KDC | Celia | Ticket de `planillas` y otra clave de sesión | Sí |
| 5 | Celia | `planillas` | Ticket y autenticador | **No** |
| 6 | `planillas` | Celia | Entra o no entra | **No** |

- Después de `kvno`, `klist` muestra dos renglones, sin pedir la contraseña, y los dos vencen a la misma hora.
- `servicio.py` lee el pedido, el keytab, la lista y la configuración. Ninguno tiene la contraseña de Celia. Los renglones del registro son los mismos antes y después.
- La segunda vez, el mismo pedido se rechaza: `Request is a replay`, «es un pedido repetido». El autenticador trae una hora, y el servicio guarda los que ya vio.
- Con el KDC apagado, `planillas` entra; el pedido para `boyas` no se puede armar, porque falta el ticket, y `kinit` tampoco puede: `Cannot contact any KDC`.

**Lo que esto no demuestra:** que nadie más pueda usar los tickets de Celia. Quien copie el archivo `trabajo/tickets/celia` entra igual.

## 5 y 6. Qué se corta y qué sigue

| Renglón de `respuestas.txt` | Qué pasa | Quién decide y qué mira |
| --- | --- | --- |
| `baja-kinit-nuevo` | **corta** | El KDC mira la cuenta: `Client's credentials have been revoked` |
| `baja-planillas-con-el-ticket-que-tenia` | **sigue** | `planillas` mira el ticket. No sabe nada de la baja |
| `baja-boyas-con-el-ticket-inicial` | **sigue** | El KDC de MIT mira el ticket inicial, no la marca de la persona. Entrega uno nuevo |
| `vencido-kinit-nuevo` | **corta** | El KDC, por la cuenta |
| `vencido-planillas` | **corta** | El ticket venció |
| `vencido-boyas` | **corta** | El de `boyas` venció a la misma hora que el inicial |
| `lista-planillas-celia` | **corta** | `planillas` mira su lista. Comprueba que es ella y no la deja pasar |
| `lista-boyas-celia` | **sigue** | `boyas` tiene otra lista |
| `clave-con-la-vieja-celia` | **sigue** | El keytab todavía tiene la versión con la que se cifró su ticket |
| `clave-sin-la-vieja-celia` | **corta** | Ya no hay clave que abra ese ticket |
| `clave-sin-la-vieja-omar` | **corta** | Lo mismo, aunque nadie lo haya dado de baja |

**En una frase:** `-allow_tix` corta al instante los tickets iniciales nuevos. Lo que ya se había entregado, y lo que se pida con eso, dura hasta que vence el ticket inicial.

El caso más tentador es el tercero. La documentación dice que la opción prohíbe entregar tickets **para** ese principal, y parece que alcanza a cualquier pedido suyo. En un pedido de servicio, el ticket es para `boyas`: si la marca la tuviera `boyas`, se negaría.

En el registro, la entrada con el ticket de `planillas` no deja nada, porque no pasó por el KDC. La de `boyas` deja un `TGS_REQ … ISSUE` **después** de la baja. El `kinit` nuevo deja `CLIENT LOCKED OUT`.

Omar vuelve a entrar con `kinit omar`, que reemplaza sus tickets, y pidiendo otra vez. Con `kvno` solo no alcanza: reutiliza el ticket guardado.

**Lo que esto no demuestra:** que otro KDC conteste igual, ni que un programa que comprueba solo al abrir corte una sesión cuando el ticket vence. Tampoco viste al servicio rechazar un ticket vencido: el programa de Celia no llegó a mandarlo. El que recibe es más paciente, por la tolerancia del reloj. En la corrida guardada, un pedido armado unos segundos antes de vencer entró aunque el servicio lo leyó cuatro segundos después de la hora.

## 7. Active Directory

| En el laboratorio | En Active Directory |
| --- | --- |
| El reino `MAREAS.EXAMPLE` | Dominio |
| El KDC | Controlador de dominio: el KDC corre en cada uno |
| La base de `trabajo/kdc/` | Base de AD DS |
| `planillas/faro.example` | SPN |
| `krbtgt/MAREAS.EXAMPLE` | TGT |
| `-allow_tix celia` | Cuenta deshabilitada |

La pieza que falta es el **directorio**, que en Active Directory es la misma base y guarda también los grupos. En el laboratorio, cada servicio tiene su `permitidos.txt`: sirve para dos, y con cuarenta servicios sería otra vez el problema de las copias.

El renglón que no pasarías sin probar es `baja-boyas-con-el-ticket-inicial`. Un KDC de Active Directory con la opción activada vuelve a mirar la cuenta si el ticket inicial pasó cierta edad. Los otros dos no dependen de eso: el `kinit` nuevo pasa por la cuenta, y `planillas` decide sin preguntar.

## 8. El taller de vitrales

1. **Equivocado.** A las 11:41 el KDC rechazó un ticket inicial de `raul` con `CLIENT LOCKED OUT` (D): el cambio estaba puesto. El de las 12:10 (E) es un `TGS_REQ`, pedido con el ticket inicial de las 8:02.
2. **Equivocado.** E es un `TGS_REQ`: se pide con el ticket inicial, sin contraseña. Y escribirla no habría servido: con la baja puesta, el KDC rechaza un ticket inicial nuevo, como muestra D.
3. **Correcto.** G lo muestra en dos pasos: supo que era `raul` y no estaba en la lista.
4. **Equivocado.** H muestra la sesión abierta y en uso. `bocetos` mira el ticket solo al abrir; que venza después no lo cambia.
5. **Sin sustento.** Las constancias muestran una sesión y un cambio guardado. No dicen para qué.

**El ticket de `bocetos`** vence a las 18:02, igual que el inicial (A). No a las 22:10.

**A las 11:30 faltó** sacar a `raul` de la lista de `hornos` y de la de `bocetos`, y cerrar las sesiones de `bocetos` que tuviera abiertas. La marca en el KDC hacía falta igual: sin ella, podía sacar otro ticket inicial y seguir con cualquier servicio que no tenga lista.

**Cómo se comprueba:** con un ticket vigente de una cuenta de prueba, sacarla de cada lista y ver que las dos entradas se rechazan; con una sesión de `bocetos` abierta, cerrarla y ver que un cambio ya no se guarda. También vale cambiar la clave de los dos servicios y dejar de aceptar la vieja, si se acepta que todos pidan otro ticket; las sesiones hay que cerrarlas igual.

**Lo que no se puede saber:** si era Raúl. El ticket muestra que alguien tenía sus credenciales, y un archivo de tickets se puede copiar. Tampoco qué diseños se abrieron ni si el pedido de las 11:41 lo hizo una persona o un programa.

El error más tentador es el 1: hay un ticket entregado después de la baja, así que la baja falló. La constancia que lo evita es D, junto con el tipo de pedido de E.
