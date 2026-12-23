# Dos claves y una huella

## La esclusa

Caso ficticio. Una esclusa sube y baja barcos en un canal. La maneja una computadora con Debian que está en la cabina, y Renata, la encargada, entra a distancia desde su casa. Hoy entra con una contraseña.

**SSH** (*Secure Shell*) es la forma habitual de abrir una terminal en otra computadora a través de la red, con todo lo que se escribe cifrado. El programa que se usa para entrar es el **cliente**, `ssh`. El que espera las conexiones en la otra computadora es el **servidor**, `sshd`.

En cada conexión hay dos preguntas, y conviene no mezclarlas:

| Pregunta | Quién la contesta | Con qué |
| --- | --- | --- |
| ¿Este servidor es la cabina, u otro equipo en el medio? | El servidor | Su propia clave |
| ¿Quién quiere entrar tiene permiso? | El cliente | Una contraseña o una clave |

## Entrar con una clave

Una clave de SSH son dos archivos que se crean juntos:

- La **privada**, `renata`, se queda en la computadora de Renata. Con ella se firma.
- La **pública**, `renata.pub`, se copia al servidor. Con ella se comprueba una firma, y no sirve para entrar.

El servidor guarda las públicas que acepta en un archivo, **`authorized_keys`**, una por renglón. Al entrar, el cliente firma un dato de esa conexión con la privada, y el servidor lo comprueba con la pública. La privada no viaja.

Con la contraseña es distinto: hay que mandársela al servidor. Si del otro lado hay un impostor, la recibe. Además se puede probar desde cualquier lugar, una y otra vez, hasta acertar.

Quien copie el archivo de la privada entra como Renata. Por eso se la guarda con una **frase** (*passphrase*) que la cifra: el archivo solo no alcanza. La frase no la conoce el servidor y no viaja. Tampoco es una solución para siempre: si alguien se llevó el archivo, hay que retirar esa clave del servidor y crear otra.

## El servidor también se presenta

La primera vez que Renata se conecta, `ssh` no sabe si del otro lado está la cabina. Muestra la **huella** (*fingerprint*) de la clave del servidor, que es un hash de su parte pública, y pregunta:

```text
The authenticity of host '[127.0.0.1]:2222 ([127.0.0.1]:2222)' can't be established.
ECDSA key fingerprint is SHA256:qxcTUHfA/0YhzMfmIpSlCYu0t2v4iJHD/9IiZitlmpg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])?
```

Contestar `yes` sin mirar es aceptar a cualquiera. La huella tiene que llegar **por otro camino**: Renata la leyó en la pantalla de la cabina el día que la instaló. Si pega esa huella en vez de escribir `yes`, `ssh` la compara y solo sigue si es igual.

Después, `ssh` guarda esa clave en un archivo, **`known_hosts`**, y no pregunta más. Si un día el servidor muestra otra clave, avisa y corta.

## Un caso resuelto

Renata se conecta desde una computadora nueva. La huella que muestra `ssh` empieza con `SHA256:mBUt`. La que tiene anotada empieza con `SHA256:HvK7`.

1. **¿Qué se sabe?** Que ese servidor no tiene la clave que ella anotó.
2. **¿Qué no se sabe?** Por qué. Puede haber alguien en el medio, o haberse reinstalado la cabina, o haber otro equipo en esa dirección.
3. **¿Qué hace?** No sigue. Llama a la cabina y pide que lean la huella en la pantalla. Si es la nueva, la acepta. Que el mensaje sea común no cuenta como prueba.

## Qué tipo de clave

Si no elegís, el `ssh-keygen` de Debian 13 crea una clave Ed25519. En este camino usamos **ECDSA P-384**, y hay que pedirla. Es **por ahora**, y la razón tiene dos partes:

- **Acordar el cifrado de la conexión.** Quien guarde hoy lo que pasa por la red podría descifrarlo el día que exista una computadora cuántica grande. Debian 13 ya se cuida de eso: usa `mlkem768x25519-sha256`, un método **híbrido**, que combina uno poscuántico con uno clásico. No tenés que elegir nada.
- **Firmar, para demostrar quién sos.** Una firma se comprueba en el momento, así que no hay nada que guardar para después. Hay que cambiar de método antes de que esa computadora exista. El SSH de Debian 13 todavía no trae ninguna firma poscuántica.

**P-384 no es poscuántica**: habrá que reemplazarla por una firma con ML-DSA. Las versiones más nuevas de OpenSSH ya la traen, y Debian 13 sigue con la 10.0, que no. El NIST, el organismo de estándares de Estados Unidos, fijó en octubre de 2026 un plazo: desaconseja las firmas de este tipo después de 2030 y deja de permitirlas en sus estándares después de 2035. El 3 de diciembre pidió apurar el cambio y anunció plazos más exigentes. Al escribir esta clase, el 23 de diciembre, no encontramos que los haya publicado.

Antes del chequeo, tapá la tabla y decí de memoria qué dos cosas se comprueban en una conexión, y con la clave de quién.

> **Fuente:** para qué sirven el par de claves, la frase y `authorized_keys`, y qué hacer si copian la privada, adaptado del §9.2.1 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.remote-login.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen, otro tipo de clave y caso propio. Cómo se comprueba la clave del servidor, de «Verifying host keys» en [ssh(1)](https://manpages.debian.org/trixie/openssh-client/ssh.1.en.html); el tipo por defecto, de [ssh-keygen(1)](https://manpages.debian.org/trixie/openssh-client/ssh-keygen.1.en.html). La diferencia entre acordar una clave y firmar, de [OpenSSH: Post-Quantum Cryptography](https://www.openssh.com/pq.html), y desde cuándo firma con ML-DSA, de sus [notas de versión](https://www.openssh.com/releasenotes.html) 10.4 y 10.6. Los cuatro solo se enlazan. El plazo, del §4.1.1 y la tabla 2 del [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) del NIST, y el pedido de apurar, de su [aviso](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security): los dos son de dominio público en Estados Unidos. La pregunta de `ssh` es de una corrida del laboratorio con Debian 13, el 23 de diciembre de 2026. El caso y las tablas son propios.
