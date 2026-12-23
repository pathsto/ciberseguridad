# La cabina de la esclusa

Caso ficticio. Una computadora maneja la esclusa de un canal, y varios entran en ella a distancia. Sirve para entrar con una clave de SSH, limitar lo que puede hacer cada clave, cerrar la entrada con contraseña y retirar una clave perdida.

Necesitás Linux con Bash y los programas de OpenSSH. Está pensado para Debian 13, donde son los paquetes `openssh-client` y `openssh-server`. También anda en Ubuntu 24.04, que trae una versión anterior: ahí el método para acordar el cifrado es `sntrup761x25519-sha512@openssh.com`, otro híbrido poscuántico. En macOS y Windows no lo probamos: usá una máquina virtual o las salidas guardadas de la práctica.

Los scripts corren con tu usuario, sin `sudo`. El servidor escucha solo en `127.0.0.1`: desde otra computadora no se llega.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `crear.sh` | Crea el servidor de práctica y las claves de dos tablets en la carpeta `trabajo`, y lo arranca. |
| `servidor.sh` | Arranca, recarga o detiene ese servidor. Antes de recargar revisa la configuración. |
| `vuelta.sh` | Prepara la vuelta atrás: repone la configuración sola si no la cancelás a tiempo. |
| `nivel.sh` | Muestra el nivel del canal. Es lo único que tiene que poder correr el cartel. |
| `check.sh` | Prueba ocho puntos de tu servidor y dice cuáles revisar. No cambia nada. |
| `comun.sh` | Lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

En `trabajo/servidor` está lo que en la vida real estaría en la cabina: `sshd_config`, la carpeta `sshd_config.d`, `authorized_keys`, la clave del servidor y `registro.txt`. En `trabajo` está lo del cliente.

## Las claves

Son ECDSA P-384. Las usamos por ahora, porque el OpenSSH de Debian 13 no trae firmas con ML-DSA. P-384 no es poscuántica: habrá que reemplazarla.

`trabajo` tiene claves privadas de prueba, y algunas no tienen frase. Solo tu usuario puede leerlas. No las uses para nada más ni las subas a ningún lado. **No uses en tu servidor de verdad la línea `PerSourcePenalties no`** que puede aparecer en `sshd_config`: apaga una protección, y acá está porque vas a fallar a propósito. Tampoco `LogLevel DEBUG`: anota de más sobre quienes entran, y el manual no lo recomienda.

## Si algo falla

- **«Falta el programa sshd»**: instalá `openssh-server`.
- **«El puerto 2222 está ocupado»**: usá otro con `PUERTO=2223 bash crear.sh`. En la práctica, donde dice 2222, poné ese número.
- **«Otras cuentas pueden cambiar la carpeta…»**: `sshd` no confía en una lista de claves que otra cuenta pueda cambiar. Seguí lo que dice el mensaje.
- **`Permission denied (publickey…)`** cuando tenía que entrar, o si pide una contraseña: el registro dice por qué. Corré `grep -E 'expired|bad' trabajo/servidor/registro.txt | tail -n 3`. Si dice `bad key options`, hay un error en las opciones del renglón: una coma con espacio, una comilla sin cerrar o un nombre mal escrito. Si dice `expired`, la fecha ya pasó. Si no dice nada de eso, la clave pública no está en `authorized_keys` o quedó partida en dos renglones.
- **`Please type 'yes', 'no' or the fingerprint`**: lo que pegaste no es igual a la huella del servidor. Copiala otra vez, desde `SHA256:` y sin el tamaño ni el nombre.
- **`Connection refused`**: el servidor está apagado. Corré `bash servidor.sh iniciar`.
- **«La configuración tiene un error»**: el mensaje de arriba dice el archivo y la línea. El servidor sigue andando con lo anterior.
- **Olvidaste la frase**: no se puede recuperar. Borrá `trabajo/renata` y `trabajo/renata.pub`, sacá su renglón de `authorized_keys` y creá otra.
- **Querés empezar de nuevo**: corré `bash servidor.sh detener`, borrá todo con `rm -r trabajo` y después `bash crear.sh`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta con un usuario común. Usa la carpeta `trabajo`, que borra al salir, y no arranca si ya tiene algo. Prueba el verificador con respuestas que cumplen y con otras que no.

El `Dockerfile` es para el CI: corre lo mismo con el OpenSSH de Debian 13. Al construir la imagen corre también `probar-debian.sh`, que prueba el `sshd` del sistema con root, PAM y una contraseña inventada. No lo corras en tu computadora.
