# Una conexión adentro de otra

## El técnico de las cámaras

Caso ficticio. El técnico que mantiene las cámaras de la quesería no usa el túnel. Entra por **SSH**, que sirve para administrar un equipo a distancia, a un servidor llamado `puente`. El router le abre un solo camino desde internet: a `puente`, TCP 22.

Necesita mirar `camaras`, TCP 8080, que no se abre a internet. SSH lo resuelve con la **redirección de puertos**: lleva otra conexión por adentro de la suya. En su computadora, el técnico corre:

```sh
ssh -N -L 127.0.0.1:18080:10.34.30.12:8080 visitas@203.0.113.34
```

- `visitas@203.0.113.34` es la cuenta y la dirección donde se llega a `puente`. Es la del router, que le pasa a `puente` lo que llega al puerto 22.
- `-N` pide no ejecutar nada en `puente`: solo redirigir.
- `-L` tiene cuatro partes. Las dos primeras dicen dónde escucha **su** computadora: en `127.0.0.1`, que es ella misma, puerto 18080. Las otras dos, a dónde se conecta **`puente`** cuando alguien use ese puerto: `10.34.30.12`, 8080.

Después abre `http://127.0.0.1:18080` y ve el tablero de `camaras`.

## Resuelto: quién ve qué

Son dos conexiones, y cada una empieza en un equipo distinto:

| Conexión | La abre | ¿Cruza el router? | Qué ve el router |
| --- | --- | --- | --- |
| a `puente`, TCP 22 | la computadora del técnico | sí | origen, destino, puerto y cuánto se manda. Lo de adentro va cifrado |
| a `camaras`, TCP 8080 | `puente` | no: los dos están en `servicios` | nada |

Para `camaras`, quien se conecta es `puente`. Para el router, hubo una conexión permitida al puerto 22. Ninguno de los dos vio al técnico entrar a `camaras`, y los dos dicen la verdad.

Ahora cambiá una parte de la orden: `10.34.30.11:8443`, que es `recetas`. La primera conexión es idéntica, y el router no puede distinguirlas. Una regla más estricta en `forward` tampoco sirve, porque la segunda no pasa por ahí. El límite tiene que estar en `puente`, que es quien recibe el pedido y lo entiende, en un filtro de salida de ese mismo equipo o en cada servicio.

## La línea que decide

En `puente`, la cuenta `visitas` tiene un archivo, `authorized_keys`. Cada línea es una clave pública que se acepta. Adelante puede llevar **opciones**, separadas por comas y sin espacios, que valen solo para esa clave. La del técnico:

```text
restrict,port-forwarding,permitopen="10.34.30.12:8080",command="/usr/bin/false" ecdsa-sha2-nistp384 AAAA… tecnico
```

| Opción | Qué hace | Qué **no** hace |
| --- | --- | --- |
| `restrict` | cierra las redirecciones, la terminal y otros reenvíos | no impide ejecutar una orden |
| `port-forwarding` | vuelve a abrir la redirección que `restrict` cerró | no dice hacia dónde: sola, vale cualquier destino |
| `permitopen="equipo:puerto"` | deja redirigir con `-L` solo a ese destino | no vuelve a abrir lo que cerró `restrict` |
| `command="…"` | pida lo que pida, se ejecuta ese programa | no toca las redirecciones, que no ejecutan nada |

`/usr/bin/false` es un programa que termina sin hacer nada: así la clave sirve para redirigir y para nada más.

Se leen en orden, y entre dos que se contradicen vale la última: por eso `port-forwarding` va **después** de `restrict`. Una línea sin opciones deja abrir una terminal y redirigir a cualquier destino que `puente` alcance, si la configuración del servidor no lo prohíbe.

`ecdsa-sha2-nistp384` dice el tipo de clave: usa la curva P-384. Alcanza **por ahora**. No es poscuántica: una computadora cuántica lo bastante grande, que hoy no existe, podría calcular la privada desde la pública. Limitar la línea no cambia eso.

## Lo que sigue abierto

`permitopen` limita **un** pedido: «`puente`, conectate a tal lugar». Quedan otros caminos:

- **`-R`, al revés.** Le pide a `puente` que **escuche** en un puerto y mande lo que llegue hacia la computadora del técnico. `port-forwarding` también lo permite. Si nadie lo necesita, en la configuración del servidor, `/etc/ssh/sshd_config`, se pone `AllowTcpForwarding local`, que deja solo `-L`.
- **Ejecutar programas.** Quien puede correr lo que quiera en `puente` puede llevar su propio programa que redirija. Por eso hace falta también `command`: el manual avisa que cerrar las redirecciones no mejora la seguridad si la persona conserva una terminal.
- **El servicio permitido.** Adentro de `camaras`, el técnico puede hacer lo que `camaras` le deje.

## Para decidir sin ayuda

Un vecino de la quesería, un criadero de cabras, tiene un servidor igual. Quien lo cuida dice: «El veterinario entra por SSH y redirige un puerto, solo para ver las historias clínicas. Le abrí únicamente el puerto 22 de un equipo y, para que no pueda correr nada, puse `command`. Más limitado, imposible».

¿A qué puede llegar el veterinario? ¿Qué le agregarías a su línea, y qué prueba tendría que fallar después? Escribilo antes del chequeo.

## Para llevarte

- **La clave dice quién es.** A qué llega lo decide otra cosa, y alguien la tiene que escribir.
- **El límite va donde la otra persona no lo puede cambiar** y donde se ve lo que se quiere limitar: para el túnel, el filtro del router; para una redirección, el servidor de SSH.
- **Una baja está hecha cuando la clave no está ni en lo que anda ni en el archivo,** y los demás siguen entrando.
- **Que el router no lo haya visto no prueba que no pasó.**

> **Fuente:** `-L`, `-N` y `-R`, de [ssh(1)](https://manpages.debian.org/trixie/openssh-client/ssh.1.en.html). Las opciones de cada línea, de «AUTHORIZED_KEYS FILE FORMAT», en [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). `AllowTcpForwarding` y el aviso sobre quien conserva una terminal, de [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). Que una redirección puede saltear lo que decide un firewall, del §9.5.2 del [RFC 4251](https://www.rfc-editor.org/rfc/rfc4251.html#section-9.5.2). Los cuatro solo se enlazan. Que un servidor de acceso remoto solo tendría que poder iniciar conexiones con los equipos y servicios autorizados para eso, del §3.2.1 de [SP 800-46 Rev. 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-46r2.pdf), del NIST, de dominio público. En español, con un dibujo: §9.2 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.remote-login.html), de Raphaël Hertzog y Roland Mas, CC BY-SA 3.0. El caso es propio, y la orden de esta lectura **no se corrió**: el ensayo con un servidor de verdad está en la práctica.
