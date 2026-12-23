# Una clave que sirve para una sola cosa

## El cartel del muelle

Caso ficticio, sigue la esclusa. En el muelle hay un cartel que muestra el nivel del agua. Cada minuto entra por SSH en la computadora de la cabina, pregunta el nivel y sale. Nadie está ahí para escribir una frase, así que su clave privada queda en el cartel sin cifrar. El cartel está a la intemperie y cualquiera lo puede abrir.

Una clave sin frase en un lugar así se puede perder. Lo que se decide es **qué se lleva quien la robe**. Con un renglón común en `authorized_keys`, se lleva una terminal completa en la cabina.

## Los límites van en el servidor

Cada renglón de `authorized_keys` puede empezar con **opciones**, antes de la clave:

```text
restrict,command="bash /srv/esclusa/nivel.sh",expiry-time="20270122" ecdsa-sha2-nistp384 AAAA… cartel
```

Van separadas por comas y sin espacios, salvo adentro de las comillas. Al final está el **comentario**, `cartel`. Lo puede escribir cualquiera y el servidor no lo usa: sirve para que una persona se ubique.

| Opción | Qué limita | Qué no limita |
| --- | --- | --- |
| `command="…"` | Qué se ejecuta. Siempre es ese comando, pida lo que pida el cliente | Los reenvíos de puertos |
| `restrict` | Los reenvíos, la terminal y el archivo `~/.ssh/rc` | Qué comandos se ejecutan |
| `expiry-time="…"` | Hasta cuándo sirve la clave para entrar | Qué se puede hacer mientras tanto |

Un **reenvío de puertos** (*port forwarding*) usa la conexión de SSH como un pasillo: el cliente pide llegar, a través del servidor, a otro programa que quizá solo escucha adentro. Para eso no hace falta ejecutar ningún comando, y por eso `command` no lo frena.

`restrict` tiene otra ventaja. Si una versión futura suma otra cosa que se pueda limitar, también la incluye.

## Un caso resuelto

El renglón del cartel dice solo `restrict`, sin `command`. Alguien abre el cartel y copia la clave.

1. **¿Puede pedir una terminal?** No: `restrict` la niega.
2. **¿Puede usar la cabina para llegar a otros programas?** Con un reenvío, no.
3. **¿Puede correr `cat notas.txt`, o borrar un archivo?** Sí. Un comando suelto no necesita terminal, y nada en el renglón dice cuál se permite. **Falta `command`.**

El nombre engaña: «restringir» suena a que ya está todo cerrado.

## Elegir bien el comando

El comando fijo corre con los permisos de la cuenta. Conviene que haga una sola cosa, con la ruta completa, y que no abra otros programas ni reciba datos del cliente. Lo que el cliente había pedido queda en la variable `SSH_ORIGINAL_COMMAND`. Si tu script la ejecuta, el límite desaparece.

También hay que cuidar quién escribe en `authorized_keys`. Quien puede cambiar ese archivo se saca los límites solo.

## Para completar

La primera fila está resuelta. Completá las otras con una razón:

| Renglón del cartel | Se intenta | ¿Se puede? ¿Por qué? |
| --- | --- | --- |
| `command="…nivel.sh"` | Leer `notas.txt` | No: corre `nivel.sh`, y el pedido se ignora |
| `command="…nivel.sh"` | Reenviar un puerto | … |
| `restrict,command="…nivel.sh"` | Reenviar un puerto | … |
| `restrict,command="…nivel.sh",expiry-time="20270122"` | Ver el nivel el 25 de enero de 2027 | … |

> **Fuente:** el formato del renglón y qué hace cada opción, de «AUTHORIZED_KEYS FILE FORMAT» en [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). Solo se enlaza. El caso, el consejo sobre el comando y las tablas son propios.
