# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en el CI con el OpenSSH de Debian 13. Las huellas y las fechas van a ser otras en tu máquina. Si algo más es distinto, vale lo tuyo: anotalo y buscá la causa.

## 1. Conocer al servidor y entrar

La huella tiene 384 al principio y `(ECDSA)` al final. `renata` tiene permisos `-rw-------`: la lee solo tu usuario. `renata.pub` suele quedar `-rw-r--r--`: la puede leer cualquiera, y no pasa nada, porque es pública. Las públicas de las tablets, y todas las de las salidas guardadas, tienen `-rw-------`, porque los scripts del laboratorio usan `umask 077`: lo que crean lo lee solo tu usuario. Es la `umask` de la clase 9 de Arquitectura.

`ssh` pregunta primero por la huella del servidor y después por la frase. El orden importa: antes de usar tu clave, quiere saber con quién habla. La segunda vez pide solo la frase, porque la clave del servidor quedó en `trabajo/known_hosts`.

`echo $SSH_CONNECTION` muestra cuatro datos adentro de la sesión, y un renglón vacío afuera.

En Debian 13, `kex: algorithm` dice `mlkem768x25519-sha256` y `host key algorithm`, `ecdsa-sha2-nistp384`. Acordar el cifrado es híbrido poscuántico. La firma del servidor y la tuya no lo son. En la lista de firmas no aparece `mldsa`.

**Lo que esto demuestra:** que del otro lado está quien tiene la clave que anotaste. **Lo que no:** que esa computadora no tenga otro problema, ni que la huella que anotaste viniera de la cabina. Eso depende de cómo la conseguiste.

## 2. Las lecturas

**sshd(8).**

- Para nada: es para que una persona reconozca la clave.
- Se ignora y corre el del renglón. Lo que había pedido queda en `SSH_ORIGINAL_COMMAND`.
- Que el cliente puede pedir reenvíos si no se los prohíbe explícitamente, por ejemplo con `restrict`.
- En la del sistema. Con una `Z` al final, en UTC.

**El manual de Debian.**

- Deshabilitar esa clave donde se instaló, borrándola de `authorized_keys`, y reemplazarla por una nueva. La frase da tiempo, y el manual aclara que no es infalible.
- El tipo: acá es `-t ecdsa -b 384`. Es por ahora: P-384 no es poscuántica, y RSA tampoco.

## 3. La clave del cartel

| Renglón del cartel | `'echo hola'` | `-W` |
| --- | --- | --- |
| A. Sin opciones | Dice `hola` | Llega: `SSH-2.0-OpenSSH…` |
| B. Solo `command` | Muestra el nivel | **Llega** |
| C. Solo `restrict` | **Dice `hola`** | Se rechaza: `administratively prohibited` |
| D. `restrict` y `command` | Muestra el nivel | Se rechaza |

Las dos filas del medio son la clase entera: cada opción deja abierto justo lo que cierra la otra.

Con `-t`, el servidor contesta `PTY allocation request failed` y la conexión termina sin mostrar el nivel. `PTY` es la terminal que se pidió. Sin `-t`, desde una terminal, aparece el mismo aviso, porque `ssh` también la pide; pero ahí sigue y muestra el nivel.

**El vencimiento.** Con la fecha de ayer, el cartel ve `Permission denied`, lo mismo que con cualquier clave que no sirve. El motivo está solo en el registro del servidor: el cliente no tiene por qué saberlo. Está porque este servidor usa `LogLevel DEBUG`. Uno de verdad, como se instala, no anota el motivo: ahí se mira la fecha del renglón. Antes de que se cumplan los 30 días, alguien tiene que renovar la fecha o poner una clave nueva. Conviene anotar quién y cuándo: si no, un día el cartel deja de andar.

El renglón final:

```text
restrict,command="bash /ruta/completa/nivel.sh",expiry-time="AAAAMMDD" ecdsa-sha2-nistp384 AAAA… cartel
```

El orden de las opciones no importa. También vale escribir uno por uno los límites que junta `restrict`: `no-pty`, `no-port-forwarding`, `no-agent-forwarding`, `no-X11-forwarding` y `no-user-rc`. Es más largo, y no suma los que aparezcan en el futuro.

**Lo que esto no demuestra:** que `nivel.sh` no tenga un error propio. El límite dice qué se corre, no si está bien hecho.

## 4. Cerrar la contraseña

Al empezar, el servidor acepta tres métodos: `publickey,password,keyboard-interactive`.

**Punto 5.** Después de cambiar solo `sshd_config`, `sshd -T` sigue diciendo `passwordauthentication yes`. La primera línea del archivo incluye los de `sshd_config.d`, y ahí `10-instalacion.conf` dice `yes`. Se lee primero, así que gana. Hay varios arreglos que valen: ponerlo en `no`, borrar esa línea o borrar ese archivo.

**Punto 6.** Ya no pide contraseña, y entre paréntesis queda `publickey,keyboard-interactive`. La línea que falta es `KbdInteractiveAuthentication no`. Al final, el mensaje es:

```text
Permission denied (publickey).
```

También vale `AuthenticationMethods publickey`, que exige ese método y no ofrece otro.

**Punto 7.** Que la sesión vieja conteste demuestra que recargar no la cortó, y que todavía tenés desde dónde arreglar. No demuestra que se pueda entrar ahora: para eso está la conexión nueva.

**Lo que esto no demuestra:** que antes entrara alguien con contraseña. Este servidor no puede comprobar ninguna, y lo que viste es que dejó de ofrecerla. En la lectura 3 está la misma prueba con una contraseña de verdad.

## 5. Una tablet perdida

El comentario no alcanza: las dos dicen `tablet-mantenimiento`. La huella de `perdida.txt` coincide con una sola.

Al borrar el renglón, la perdida no vuelve a entrar y la otra sí. **La sesión abierta sigue contestando.** Se corta recién con `kill`. En Debian 13, el proceso se llama `sshd-session` y termina en el nombre de la terminal, como `pts/1`; en versiones anteriores empieza con `sshd`.

El registro muestra que esa huella entró, desde qué dirección, y que después se la rechazó. El archivo de esta práctica no anota la hora; el registro de un servidor de verdad, sí. No muestra qué comandos corrió adentro.

| Quién | Con qué | A hacer qué | Prueba |
| --- | --- | --- | --- |
| Renata | Su clave P-384, con frase | Todo lo que puede la cuenta | Entra en una conexión nueva |
| El cartel | Su clave, sin frase, hasta la fecha que pusiste | Ver el nivel | Filas D de la parte 3 |
| La tablet en uso | Su clave, sin frase | Todo lo que puede la cuenta | `echo adentro` contesta |
| La tablet perdida | Clave retirada | Nada | `Permission denied`, y su sesión cerrada |
| Cualquiera | Contraseña | Nada | `Permission denied (publickey)`, sin que la pida |

La tercera fila muestra algo para mejorar: la tablet puede mucho más de lo que necesita, y si se pierde vuelve el problema. Lo mismo que hiciste con el cartel sirve para ella.

**El verificador** dice `Todo coincide: 8 puntos`. Si te quedó alguno:

- **«solo se entra con clave»**: el mensaje dice qué método sobra. Mirá los dos archivos y si recargaste.
- **«la clave de renata»**: el mensaje dice si falta la frase, el tipo o el renglón.
- **«el cartel no tiene terminal ni reenvíos»**: falta `restrict`, o hay otro renglón del cartel sin límites más arriba.
- **«el cartel vence…»**: la fecha tiene que caer dentro de los próximos 31 días.
- **«no queda una vuelta atrás pendiente»**: cancelala, o en un rato vuelve la configuración de antes.

## 6. El planetario

**Dictamen:**

1. **Equivocado.** Una de las dos opciones estaba apagada y la otra no (A), y a las 03:12 alguien entró por ahí (B).
2. **Equivocado.** El renglón 2 tiene `restrict` y no tiene `command`. Sin terminal se puede correr un comando suelto, por ejemplo uno que borre un archivo.
3. **Correcto.** Venció el 1 de diciembre, y el 10 se la rechazó (renglón 4 y C).
4. **Equivocado.** El renglón se borró a las 11:40 (E), y una entrada nueva no pasa. Lo que hay a las 12:05 es la sesión de las 11:20, que empezó antes (D, F).
5. **Sin sustento.** Entró alguien que contestó lo que pedía el servidor. Acá es la contraseña de `cupula`. La cuenta es una sola para todos, así que el registro no dice quién fue. La dirección es de afuera del planetario, y Orlando pudo estar en su casa.

**Los renglones:**

```text
1  ecdsa-sha2-nistp384 AAAA…k1 orlando
2  restrict,command="/srv/proxima-funcion" ecdsa-sha2-nistp384 AAAA…k5 boleteria
3  restrict,command="/srv/proxima-funcion" ecdsa-sha2-nistp384 AAAA…k3 pantalla-entrada
```

El 2 vuelve solo si la boletería lo necesita, con límites. Puse una clave nueva, `k5`, porque no se sabe por qué Orlando retiró la otra. Al 3 le faltaba `restrict`. El 4 se borra: el trabajo terminó, y un renglón vencido que nadie usa confunde. Sumar `expiry-time` a los otros es razonable si alguien se ocupa de renovarla.

**Cerrar la contraseña:** comprobar que Orlando entra con su clave en una conexión nueva; dejarla abierta; preparar la vuelta atrás; poner `KbdInteractiveAuthentication no` en el archivo que gana; mirar `sshd -T`; recargar. **Las dos pruebas:** con la clave se entra, y a un cliente que solo ofrece contraseña, por los dos métodos, no se la piden. Recién ahí, cancelar la vuelta atrás. Además hay que cambiar la contraseña de `cupula`, porque quizá la tiene alguien más.

**La sesión de las 12:05:** cerrarla, después de anotar desde dónde venía y a qué hora empezó. Que la dirección sea del planetario no dice quién estaba sentado ahí.

**La tabla:** Orlando, con su clave, a todo; la boletería y la pantalla, cada una con la suya, a ver la próxima función; la empresa y la contraseña, nada.

**Lo que no se puede saber:** quién entró el 9 y qué hizo, qué pasó en la sesión de las 11:20, por qué Orlando retiró la clave `k2` y si en esos días alguien cambió un archivo. Por eso conviene revisar si en `authorized_keys` hay una clave que nadie reconozca.

El error más tentador es el 1: `passwordauthentication no` parece decir justo eso. La constancia que lo evita está en la misma línea, una opción más allá.
