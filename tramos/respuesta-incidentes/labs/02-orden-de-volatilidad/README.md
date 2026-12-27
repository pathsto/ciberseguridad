# Cinco rastros antes de apagar

Caso ficticio. En la Radio Comunitaria Totoral hay un equipo sospechoso, `grilla`, y alguien quiere apagarlo. Se arma una escena inofensiva en una máquina virtual tuya, se junta lo que hay desde afuera y después se reinicia para ver qué quedó.

Necesitás Python 3.9 o posterior en tu computadora y una máquina virtual con Debian 13, donde Python ya suele venir. En la máquina virtual corre todo con tu cuenta común; `sudo` hace falta solo para reiniciar, y para instalar el servidor SSH si no lo tenés. Si no podés usar una máquina virtual, hay una corrida guardada en `ejemplo/`.

## Los archivos

| Archivo | Dónde se usa | Qué hace |
| --- | --- | --- |
| `escena.py` | En la máquina virtual | Arma los cinco rastros, dice si el equipo se reinició y borra todo. |
| `guardar.py` | En tu computadora | Corre un comando en el equipo y guarda acá la salida, la hora y el hash. |
| `revisar.py` | En tu computadora | Revisa la tabla, lo que juntaste y lo que quedó. |
| `comun.py` | En tu computadora | Cómo se lee cada archivo. |
| `ejemplo/` | | Una corrida guardada. No abras `despues/` antes de la parte 6. |

`probar.py`, `probar.sh` y `prueba-debian/` son para quien mantiene la clase.

## Qué hace la escena

`python3 escena.py empezar`, con tu cuenta y sin `sudo`:

1. Copia el programa `sleep` a `~/totoral-escena/copia-sleep` y le agrega un renglón al azar al final. Así cada copia tiene su propio hash.
2. Abre una conexión de `127.0.0.1` consigo mismo, en puertos que elige el sistema. No sale a la red y nadie puede entrar por ahí.
3. Inicia la copia, que espera 24 horas y tiene abiertas las dos puntas de la conexión. Después borra su archivo.
4. Escribe `/tmp/totoral-nota.txt` y un mensaje en el registro con la etiqueta `totoral`.
5. Anota el hash, el PID y las marcas en `~/totoral-escena/inicio.json`, para corregirte.

`python3 escena.py estado` dice si el equipo se reinició y si la copia sigue corriendo. `python3 escena.py terminar` cierra la copia y borra la carpeta y la nota. El mensaje del registro queda, porque un registro no se edita. Con `en` al final de `empezar`, `escena.py` contesta en inglés.

## Llegar a la máquina virtual

Se usa **SSH**, que permite correr comandos en otro equipo por una conexión cifrada. Con VirtualBox:

1. En la máquina virtual, fijate si ya tiene el servidor: `systemctl is-active ssh` tiene que decir `active`. Si no, instalalo con `sudo apt install openssh-server`.
2. Ahí mismo, corré `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` y anotá lo que sigue a `SHA256:`. Es la huella que identifica a ese servidor.
3. Apagala. En tu computadora, con el nombre que tiene en VirtualBox:

   ```sh
   VBoxManage modifyvm "NOMBRE" --natpf1 "ssh,tcp,127.0.0.1,2222,,22"
   ```

   Lo que llegue al puerto 2222 de **tu** computadora pasa al 22 de la máquina virtual. Con `127.0.0.1`, desde otro equipo de tu red no se llega. Se puede hacer también en la ventana de VirtualBox, en la configuración de red del adaptador 1: es el reenvío de puertos (*Port Forwarding*).
4. Encendela y probá `ssh -p 2222 USUARIO@127.0.0.1 hostname`. La primera vez muestra una huella y pregunta si seguís. **Comparala con la que anotaste** antes de contestar `yes`.

Va a pedir tu contraseña en cada comando. Si ya usás una clave de SSH, no.

**Para deshacerlo** al terminar, con la máquina apagada: `VBoxManage modifyvm "NOMBRE" --natpf1 delete "ssh"`.

Con otro programa de máquinas virtuales, lo que cambia es cómo se llega. Si tu máquina virtual tiene su propia dirección, usá esa y sacá `-p 2222`.

## Usarlo

```sh
python3 guardar.py preparar
python3 guardar.py equipo ssh -p 2222 USUARIO@127.0.0.1
python3 revisar.py tabla
python3 guardar.py antes ARCHIVO "COMANDO"
python3 guardar.py antes cuaderno
python3 revisar.py antes
python3 guardar.py despues ARCHIVO "COMANDO"
python3 guardar.py despues cuaderno
python3 revisar.py despues
```

Con `preparar en`, los mensajes salen en inglés. Con Bash también sirven `bash preparar.sh` y `bash check.sh`, que sin nada más revisa las tres cosas.

## Qué revisa `revisar.py`

- **`tabla`:** que esté completa. No dice si acertaste.
- **`antes`:** que haya seis comandos como máximo, sin contar los que fallaron; que ningún archivo haya cambiado; que estén los cinco rastros, y que el hash del programa sea el que anotó la escena. Reconoce cada rastro por su contenido: podés usar otros comandos y otros nombres de archivo.
- **El orden:** solo pide que el registro, si en tu tabla sobrevive, no vaya antes que la conexión, el proceso o el programa. El motivo de tu orden lo comparás con la solución.
- **`despues`:** que el equipo se haya reiniciado, que hayas buscado los cinco rastros y que `quedo` diga lo mismo que los archivos guardados.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar.

## La corrida de ejemplo

`python3 guardar.py ejemplo` la copia en `trabajo/`. Son salidas reales, del 27 de diciembre de 2026, con esta diferencia: no salieron de un Debian 13 que se reinició, sino de un **espacio aislado** en un Ubuntu 26.04, con sus propios procesos, su propia red y su propio `/tmp` en memoria. Se cerró con todo lo que corría adentro y se abrió otro, con la misma carpeta personal en disco.

Por eso:

- no hay conexión de SSH, y los comandos corren en el mismo espacio;
- el proceso 1 es el programa que fue corriendo los pasos (`/mnt/uno.sh`, y después `/mnt/dos.sh`), y no el del sistema;
- el servicio del registro es el de afuera, que nunca se detuvo. Cambiamos el nombre del equipo, dejamos solo el mensaje de esa escena y volvimos a calcular el hash de ese archivo;
- el programa recuperado no está, solo su hash: es una copia de un programa del sistema, y pesa 11 MB.

## Si algo falla

- **«Connection refused» o «No se pudo llegar al equipo»**: la máquina virtual está apagada o todavía arrancando, falta el servidor SSH o falta el reenvío del puerto.
- **«REMOTE HOST IDENTIFICATION HAS CHANGED»**: ya usaste el puerto 2222 con otra máquina virtual. Si es eso, y la huella nueva es la que anotaste, corré `ssh-keygen -R '[127.0.0.1]:2222'`. Si no sabés por qué cambió, no sigas.
- **«Primero completá la tabla»**: el primer comando se corre cuando la predicción está escrita.
- **«Ya existe antes/…»**: lo juntado no se pisa. Usá otro nombre.
- **«No pude traer el cuaderno»**: la escena no está armada en esa cuenta.
- **«Ya hay una escena»**: seguí con ella, o borrala con `python3 escena.py terminar`.
- **La copia de `sleep` no arrancó**: puede que tu carpeta personal no permita correr programas. Usá las salidas guardadas.
- **`copia-sleep` no aparece antes de reiniciar**: pasaron 24 horas, o el equipo se reinició. Miralo con `python3 escena.py estado`.
- **`cat /proc/PID/exe` dice «Permission denied»**: ese PID no es el de `copia-sleep`, o entraste con otra cuenta.
- **`journalctl` dice «insufficient permissions»**: en tu equipo, tu cuenta no puede leer el registro. Entrá y sumala al grupo que sí puede, con `sudo usermod -aG systemd-journal USUARIO`. Vale desde la próxima vez que entres.
- **El registro no quedó después de reiniciar**: fijate si existe `/var/log/journal`. Si no, vivía en memoria, y `no` es la respuesta correcta.
- **La nota quedó después de reiniciar**: tu `/tmp` está en el disco y nada la vacía. `sí` es la respuesta correcta.
- **Querés empezar otra vez**: en la máquina virtual, `terminar` y `empezar`; en tu computadora, cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` corre con un usuario común, sin `sudo`, en alrededor de un minuto. Arma la escena, prueba entregas válidas distintas y rechaza las que tienen errores previsibles. Ahí el reinicio se imita. Usa `/tmp/totoral-nota.txt`, así que no corras dos a la vez.

En el CI corre en Ubuntu 24.04 y además hace la práctica entera en un contenedor de Debian 13 con systemd, que se detiene y vuelve a arrancar. Lo hace tres veces: con `/tmp` en memoria, en disco con la regla que lo vacía y en disco sin ella. Un contenedor usa el kernel del equipo donde corre: arrancan de nuevo todos los servicios, pero no el kernel. La práctica en VirtualBox, por SSH, no se probó de punta a punta. Tampoco se probó en Windows ni en macOS.
