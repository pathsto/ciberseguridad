# Las reglas de un ingreso: PAM

Caso ficticio. Una fundición de campanas tiene una computadora que registra la temperatura del horno. Acá probás qué reglas dejan entrar a alguien y cuáles no, con un servicio de práctica que ningún programa usa y una cuenta inventada, `ensayo`.

Hace falta Debian 13 con `sudo`: una máquina virtual propia o el contenedor de abajo. Sin ninguno de los dos, la clase trae las salidas guardadas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `servicios/1-basico` | Dos reglas: la contraseña y la fecha de la cuenta |
| `servicios/2-con-bloqueo` | Lo mismo, con bloqueo después de tres fallos |
| `servicios/borrador` | El que hay que revisar en la parte 6. No lo uses en ningún servicio de verdad |
| `check.py` y `check.sh` | Leen tu archivo de servicio y dicen en qué casos no cumple el pedido |

`probar.py`, `probar.sh` y `en-debian.sh` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Con un contenedor

Es un Debian 13 que se descarta. Con Docker instalado, desde esta carpeta:

```sh
docker build -q -t pam-practica .
docker run --rm -it --network none pam-practica
```

El primero tarda unos minutos, porque al armar la imagen corre la práctica entera para comprobar que anda. `-q` hace que no muestre las respuestas. El segundo abre una terminal ya parada en la carpeta del laboratorio, sin red. Ahí sos `root` y `sudo` está instalado, así que los comandos de la clase se escriben igual. Al salir con `exit` se borra todo.

## Qué hace check.sh

```sh
bash check.sh                      # lee /etc/pam.d/practica-pam
bash check.sh servicios/borrador   # lee otro archivo
```

Solo lee: no corre módulos, no pregunta contraseñas y no cambia nada. Sigue tus reglas como lo hace la biblioteca de PAM, en diez casos: contraseña correcta e incorrecta, cuenta vencida, y fallos en distintos momentos. Hay más de un archivo que cumple el pedido, y los acepta.

Solo conoce `pam_unix.so`, `pam_faillock.so`, `pam_deny.so` y `pam_permit.so`. Con otro módulo, con `@include` o con una opción que no conoce avisa que no puede evaluarlo: eso no quiere decir que esté mal. Supone que `/etc/security/faillock.conf` está como viene en Debian, todo comentado. Un «todo coincide» no reemplaza probar con `pamtester`.

## Si algo falla

- **`pamtester: command not found`**: falta instalarlo, con `sudo apt install pamtester`.
- **Entra cuando no tenía que entrar, o al revés**: mirá primero el nombre del servicio. Si está mal escrito, PAM usa las reglas de `/etc/pam.d/other`. Tiene que ser `practica-pam`.
- **La contraseña correcta se rechaza**: puede haber quedado bloqueada. Mirá con `sudo faillock --user ensayo` y liberala con `sudo faillock --user ensayo --reset`. Si dice que la cuenta venció, corré `sudo usermod --expiredate '' ensayo`.
- **`System error` o `Module is unknown`**: hay un nombre mal escrito en el archivo. `sudo journalctl -n 20` muestra el motivo en la máquina virtual.
- **Tarda unos segundos en contestar que no**: es a propósito, para frenar a quien prueba muchas.
- **Querés empezar de nuevo**: `sudo cp servicios/1-basico /etc/pam.d/practica-pam`, y liberá la cuenta.

## Para borrar todo

```sh
sudo rm /etc/pam.d/practica-pam
sudo faillock --user ensayo --reset
sudo userdel ensayo
```

## Mantenimiento

- `bash probar.sh`, con un usuario común y sin `sudo`: prueba `check.py` con archivos que valen, archivos que no y archivos que no sabe evaluar. En Linux compara además cada intento con la biblioteca de PAM de verdad, en una carpeta temporal, con `pam_debug.so` en el lugar de `pam_unix.so`.
- `docker build` corre `en-debian.sh`: la práctica completa en Debian 13, con `pamtester`, la cuenta `ensayo` y contraseñas. Si algo cambia, la imagen no se arma.
