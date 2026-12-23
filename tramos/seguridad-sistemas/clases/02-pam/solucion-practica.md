# Una resolución de referencia

Las salidas son de la práctica corrida en Debian 13 al armar el contenedor del laboratorio, con Linux-PAM 1.7.0 y pamtester 0.1.2. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. El servicio

Quien pudiera escribir ese archivo decidiría quién entra: le alcanza con cambiar una palabra. En el de práctica no pasaría nada, y en el de `login`, sí. Por eso esos archivos son de `root`.

## 2. Las lecturas

**pam.d(5).** `required` rechaza «but only after the remaining stacked modules (for this service and type) have been invoked». `sufficient` corta si el módulo sale bien «and no prior required module has failed». En la forma con corchetes, `required` y `requisite` se diferencian en una sola palabra: `default=bad` y `default=die`. `bad` anota el rechazo; `die` lo anota y corta.

**crypt(5).** Las cuatro partes son prefijo, opciones, sal y hash. La página recomienda yescrypt para los hashes nuevos.

**Tu renglón.** El octavo dato es la fecha de vencimiento de la cuenta y está vacío: no vence. Al poner la misma contraseña cambian la **sal** y el **resultado**; el método y los parámetros quedan igual. Quien mire los dos hashes no puede saber que la contraseña es la misma.

## 3. Tres casos

| Caso | ¿Entra? | Línea que decide | Qué contestó |
| --- | --- | --- | --- |
| 1. Contraseña correcta | Sí | El final de la lista | `successfully authenticated` y `account management done.` |
| 2. Contraseña incorrecta | No | 1 | `Authentication failure` |
| 3. Cuenta vencida, contraseña correcta | No | 2 | `successfully authenticated` y después `User account has expired` |
| 4. Cuenta vencida, contraseña incorrecta | No | 1 | `Authentication failure` |

En el caso 1 las dos reglas dicen que sí y ninguna corta. Si anotaste «la 1 y la 2», es la misma idea.

El caso 3 es el de Bruno: PAM contestó bien la primera pregunta y se cortó en la segunda. Con `authenticate` solo, `pamtester` dice `successfully authenticated` y termina bien. Un programa que se olvide de `account` dejaría entrar a una cuenta vencida.

**Lo que esto no demuestra:** que `login` o `sshd` rechacen esa cuenta. Tienen otros archivos.

## 4. Tres fallos

**Dos fallos y la correcta:** entra. Antes hay dos renglones anotados y después, ninguno. Los borró la línea 5, la `account` de `pam_faillock.so`.

| Caso | ¿Entra? | Línea que decide | Qué contestó |
| --- | --- | --- | --- |
| 5. Tercera incorrecta seguida | No | 3 | `Permission denied` |
| 6. Después, la correcta | No | 1 | `The account is locked due to 3 failed logins.` y `Authentication failure` |
| 7. Después, otra incorrecta | No | 1 | Lo mismo que en el 6 |

- **El bloqueo empieza con el tercer fallo**, y se nota en el cuarto intento. La frase del manual, «more than deny», hace pensar que haría falta un cuarto fallo. El programa compara con «mayor o igual»: vale lo que observaste.
- El mensaje cambia porque cambia la línea que decide. En el 5, la 3 corta con una regla que no devuelve un motivo propio. En el 6, lo que queda es la respuesta de la 1.
- Después del 7 siguen anotados tres fallos. Con la cuenta bloqueada no se suman más.
- **Con `requisite`** aparece el aviso y no se pide la contraseña: la 1 corta. El resultado es el mismo. Ahorra escribir una contraseña que no va a servir. El manual avisa el costo: tanto el aviso de bloqueo como el corte temprano dejan ver qué cuentas existen.
- **Liberar** no toca la contraseña: solo borra los fallos.

**Lo que esto no demuestra:** que se libere sola a los diez minutos, si no esperaste. En la prueba del laboratorio se comprobó con tres segundos en lugar de 600.

## 5. Las dos primeras, al revés

| Caso | ¿Entra? | Línea que decide | Qué contestó |
| --- | --- | --- | --- |
| 8. Contraseña incorrecta, sin fallos | No | 3 | `Permission denied` |
| 9. Hasta tres fallos, y otra incorrecta | No | 2 | El aviso de bloqueo y `Authentication failure` |
| 10. Después, la correcta | **Sí** | 1 | `successfully authenticated` y `account management done.` |

Los números son los del archivo cambiado: la 1 es `pam_unix.so` y la 2, `preauth`.

El caso 10 muestra el problema. La 1 acepta y corta: la línea que mira el bloqueo no se consulta. Después, la línea `account` borra los tres fallos y no queda ni el rastro. Con el 8 y el 9 solos habrías visto fallos que se anotan, un aviso de cuenta bloqueada y rechazos: parecía andar.

El bloqueo deja de servir justo contra quien prueba contraseñas. Puede seguir probando: cuando dé con la correcta, entra.

`check.sh` marca tres casos, los de tres fallos con la contraseña correcta antes de que se libere. Con el archivo original, ninguno.

## 6. El borrador

| Caso | ¿Entra? | Línea que decide |
| --- | --- | --- |
| Contraseña correcta | Sí | 2 |
| **Contraseña incorrecta** | **Sí** | El final de la lista |
| Cuenta vencida, contraseña correcta | No | 3 |
| Cuenta vencida, contraseña incorrecta | No | 3 |
| Muchas incorrectas y la correcta | Sí: nadie anota | 2 |

**La contraseña incorrecta entra.** La 1 no mira la contraseña: contesta que la cuenta no está bloqueada, y eso es un sí. El no de la 2 se pasa por alto, porque es `sufficient`. La lista termina con un sí y ningún rechazo.

- **a. Sin sustento.** Entrar con la contraseña correcta es cierto y no muestra que las reglas anden: con cualquier otra también entraba. Faltaba probar una incorrecta. Si la marcaste «equivocada» por esa razón, vale: la conclusión es falsa.
- **b. Equivocada.** Falta anotar los fallos, y además falta rechazar. Lo segundo es más grave.
- **c. Correcta.** La 3 mira la fecha después de `auth`, haya dicho que sí por el motivo que sea.

**El archivo corregido.** El más directo es `servicios/2-con-bloqueo`. Vale cualquier otro que cumpla el pedido:

- Sin `pam_deny.so`: la 3 ya corta siempre que la contraseña falla. Es menos seguro ante un cambio futuro.
- Con `requisite` en la primera.
- Sin `deny` ni `unlock_time`: los valores por defecto son los mismos.

**Correcciones que no alcanzan:**

- Agregar solo `auth required pam_deny.so` al final: ya no entra la incorrecta, y sigue sin anotarse nada. `check.sh` marca tres casos.
- Agregar solo la línea `authfail`: rechaza y bloquea, y falta que un ingreso bueno borre los fallos. `check.sh` marca uno, el de los fallos no seguidos.
- Cambiar `sufficient` por `required` en la 2 y dejar `authfail` debajo: `[default=die]` rechaza también la contraseña correcta.

**Lo que esto no demuestra:** `check.sh` mira diez casos en papel. No prueba que el archivo tenga los permisos justos, ni qué hacen los otros servicios de la computadora.

## 7. Limpiar

El `diff` no muestra nada: la carpeta tiene los mismos archivos que al empezar. No compara el contenido. Si editaste otro archivo por error, volvé a la snapshot.
