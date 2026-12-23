# Contar los fallos

## Tres fallos y a esperar

Con el archivo de dos líneas, alguien puede probar contraseñas todo el día. Úrsula quiere que, después de tres fallos, la cuenta quede bloqueada diez minutos. Para eso está `pam_faillock.so`, que guarda los fallos de cada cuenta en un archivo, por defecto en `/run/faillock/`.

No comprueba contraseñas: mira cuentas y anota. Por eso aparece más de una vez, y cada vez hay que decirle qué papel cumple:

| Papel | Dónde va | Qué hace | Qué contesta |
| --- | --- | --- | --- |
| `preauth` | Antes de pedir la contraseña | Mira si la cuenta está bloqueada | No, si está bloqueada; sí, si no lo está |
| `authfail` | Después de una contraseña incorrecta | Anota el fallo. Si ya estaba bloqueada, no anota más | No importa: la regla corta igual |
| En `account` | Después de un ingreso bueno | Borra los fallos anotados | Sí |

## El archivo completo

```text
1  auth     required       pam_faillock.so preauth deny=3 unlock_time=600
2  auth     sufficient     pam_unix.so
3  auth     [default=die]  pam_faillock.so authfail deny=3 unlock_time=600
4  auth     required       pam_deny.so
5  account  required       pam_faillock.so
6  account  required       pam_unix.so
```

Los números de línea no van en el archivo. Lo nuevo:

- `deny=3` es cuántos fallos bloquean. `unlock_time=600` son los segundos hasta que se libera sola, contados desde el último fallo. Por defecto, un fallo cuenta durante 15 minutos.
- `[default=die]` es la otra manera de escribir un control: entre corchetes va qué hacer con cada respuesta. `default` son todas las que no se nombran, y `die` es rechazar y cortar. O sea: conteste lo que conteste, acá se termina. Si una regla así corta, es la que decidió, salvo que ya hubiera un rechazo anotado.
- `pam_deny.so` siempre dice que no. Cierra la lista por si alguien cambia las líneas de arriba.

## Dos recorridos

**Contraseña incorrecta, sin fallos anotados.** La 1 dice que sí y se sigue. La 2 dice que no: es `sufficient`, se sigue como si nada. La 3 anota un fallo, rechaza y corta. Decidió la **3**.

**Contraseña correcta, sin fallos anotados.** La 1 dice que sí. La 2 dice que sí, no hay rechazos, y corta. Pasa a `account`: la 5 borra los fallos, la 6 mira la fecha. Entra.

Falta el recorrido que más importa: la cuenta tiene tres fallos y llega la contraseña **correcta**. Seguilo vos, línea por línea, antes del chequeo. ¿Qué anota la 1? ¿Puede cortar la 2?

## Lo que cuesta y lo que no cubre

- **Cualquiera que sepa el nombre de una cuenta puede bloquearla** fallando tres veces. Por eso conviene que se libere sola, y por eso el módulo no bloquea a `root` si no se lo piden.
- **Vale para los servicios que tienen estas líneas.** Otro servicio de la misma computadora, con otro archivo, no se entera.
- **No frena a quien copió los hashes.** Esa persona prueba en su propia máquina, donde nadie cuenta.

La página de manual aconseja poner los valores en `/etc/security/faillock.conf` y no en cada línea. En la práctica van en la línea para no tocar un archivo que comparten todos los servicios.

## Para llevarte

- `auth` pregunta quién es; `account`, si esa cuenta puede entrar ahora. Una contraseña correcta contesta solo la primera.
- El orden decide. Una regla que corta deja sin efecto a las que vienen después.
- Una regla que dice que sí cuenta como un sí, aunque no haya mirado la contraseña.
- Probar que entra quien corresponde no alcanza: hay que probar también a quien tiene que quedar afuera.

> **Fuente:** los papeles de `pam_faillock.so`, dónde van y el consejo sobre `faillock.conf`, de [pam_faillock(8)](https://man7.org/linux/man-pages/man8/pam_faillock.8.html). Los valores por defecto, de [faillock.conf(5)](https://man7.org/linux/man-pages/man5/faillock.conf.5.html). Qué quiere decir `[default=die]`, de [pam.d(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.d.5.en.html). Qué contesta cada papel, del código de [Linux-PAM 1.7.0](https://github.com/linux-pam/linux-pam/blob/v1.7.0/modules/pam_faillock/pam_faillock.c), la versión de Debian 13. Todos solo se enlazan. El caso es inventado.
