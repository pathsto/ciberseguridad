# Cerrar la contraseña sin quedarse afuera

Para comparar con tu tabla de la lectura 2: con `command` solo, el reenvío se puede, porque no ejecuta nada. Con `restrict`, no. El 25 de enero de 2027 la clave ya venció, y no entra ni a ver el nivel.

## Dos puertas con la misma llave

Renata ya entra con su clave. Mientras el servidor siga aceptando contraseñas, el camino viejo está abierto para todos. En la configuración de `sshd` hay **dos** opciones que pueden pedir una:

- **`PasswordAuthentication`**: el cliente manda la contraseña.
- **`KbdInteractiveAuthentication`**: el servidor hace preguntas y el cliente las contesta. En Debian, esas preguntas las hace PAM, la parte del sistema que comprueba quién entra, y una puede ser la contraseña.

Debian 13 instala la segunda en `no`. En otro equipo puede estar en `yes`. Lo probamos en Debian 13, con una cuenta de prueba. Arriba está lo que vale; después, un cliente que solo ofrece `password`, y al final, uno que contesta las preguntas y corre un comando que dice quién entró:

```text
passwordauthentication no
kbdinteractiveauthentication yes

renata@127.0.0.1: Permission denied (publickey,keyboard-interactive).

(renata@127.0.0.1) Password:
adentro: renata
```

La misma contraseña entró por la otra puerta.

## Lo que dice el archivo y lo que vale

La configuración está en `/etc/ssh/sshd_config`. En Debian, ese archivo empieza por incluir los que haya en `/etc/ssh/sshd_config.d/`. Y para cada opción **vale el primer valor que se lee**, no el último.

Entonces, si un archivo de esa carpeta dice `PasswordAuthentication yes`, escribir `no` en el principal no cambia nada. Para no adivinar, se le pregunta al programa:

```sh
sudo sshd -T | grep -E '^(password|kbdinteractive|pubkey)authentication'
```

**`sshd -T`** lee todos los archivos y muestra qué valor queda para cada opción. Muestra lo que dicen los archivos **ahora**. Si hay reglas para un usuario o una dirección, en bloques que empiezan con `Match`, no las aplica solo: hay que decirle para quién, por ejemplo con `-C user=renata,host=casa,addr=192.0.2.10`. El servidor que está andando usa lo que leyó cuando arrancó o cuando lo recargaron. Por eso hace falta también probar desde un cliente.

## El orden importa

Un error en este cambio puede dejar a Renata afuera, a kilómetros de la cabina. Este es el orden:

1. **Comprobar que la clave entra**, en una conexión nueva.
2. **Dejar esa sesión abierta.** Recargar la configuración no corta las que ya están.
3. **Preparar la vuelta atrás**: una copia de la configuración y algo que la reponga solo, dentro de unos minutos, si no se cancela.
4. **Cambiar, mirar con `sshd -T` y recargar.** En Debian, `sudo systemctl reload ssh` revisa los archivos antes: con un error de escritura, no recarga.
5. **Probar desde otra terminal**: con la clave tiene que entrar, y un cliente que solo ofrece contraseña tiene que quedar afuera.
6. **Recién ahí, cancelar la vuelta atrás** y cerrar la sesión vieja.

La sesión abierta sirve para arreglar. No prueba nada sobre el cambio: entró antes.

Al hacer pruebas en un servidor de verdad, contá con otra cosa. El `sshd` de Debian 13 deja de atender por un rato a una dirección que falla varias veces seguidas. Si después de varios intentos no contesta, esperá unos minutos antes de tocar nada.

## Retirar una clave

Retirar es borrar su renglón de `authorized_keys`. No hace falta recargar: el archivo se lee en cada entrada. Antes hay que saber **cuál** borrar. Dos renglones pueden tener el mismo comentario, y la huella los distingue:

```sh
ssh-keygen -lf ~/.ssh/authorized_keys
```

Y falta algo. La clave se comprueba **al entrar**. Una sesión que ya estaba abierta con esa clave sigue abierta después de borrar el renglón. Si la clave la tiene otra persona, además hay que buscar sus sesiones y cerrarlas, y mirar qué hizo mientras estuvo adentro. Si tenía una terminal completa, pudo agregar otra clave.

## Para decidir sin ayuda

Caso ficticio. Un acuario entra por SSH en la computadora que regula el agua. Hay tres renglones en `authorized_keys`: la encargada, una bomba que manda la temperatura y una empresa que terminó su trabajo la semana pasada. Los tres sin opciones. La contraseña está activa. La encargada está de viaje y va a hacer los cambios a distancia.

Antes del chequeo, escribí cómo quedaría cada renglón, en qué orden harías los cambios y qué probarías para darlos por hechos. La lectura no lo resuelve.

## Para llevarte

- En una conexión se presentan los dos. La huella del servidor se compara con una que llegó por otro camino.
- `command` limita qué se ejecuta; `restrict`, los reenvíos y la terminal; `expiry-time`, hasta cuándo se entra. Hacen falta los tres.
- Lo que vale no es lo que escribiste: se mira con `sshd -T` y se prueba con un cliente nuevo.
- Retirar una clave evita que vuelva a entrar. No cierra lo que ya estaba abierto.

> **Fuente:** qué hace cada opción, qué trae Debian, que vale el primer valor y cómo se frena a quien falla (`PerSourcePenalties`), de [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). Qué hacen `-T` y `-t`, de [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). Solo se enlazan. Qué hace `reload`, del archivo `ssh.service` que instala Debian 13. Que retirar una clave es borrarla de `authorized_keys`, del §9.2.1 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.remote-login.html), de Raphaël Hertzog y Roland Mas, CC BY-SA 3.0. Que las sesiones abiertas siguen después de recargar y de borrar el renglón lo comprobamos en el laboratorio de esta clase. La salida es de una prueba con el OpenSSH de Debian 13 en un contenedor, el 23 de diciembre de 2026. Los casos y el orden de los pasos son propios.
