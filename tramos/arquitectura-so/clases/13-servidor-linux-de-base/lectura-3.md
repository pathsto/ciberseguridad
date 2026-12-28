# Escrito, cargado y al arrancar

## Tres respuestas a «¿está hecho?»

Cuando cambiás un archivo de configuración, el servicio no se entera. nginx lo lee al arrancar y se queda con lo que leyó, hasta que se le pide que lo vuelva a leer o se lo reinicia. Por eso, en un servidor, «está hecho» puede querer decir tres cosas:

| Estado | Dónde está | Con qué se mira |
| --- | --- | --- |
| **Escrito** | En el archivo, en el disco | `cat`, el hash, `sudo nginx -t` |
| **Cargado** | En el proceso que está corriendo | Pedirle algo: `curl -i http://127.0.0.1:8080/lista.txt` |
| **Al arrancar** | Lo que va a pasar en el próximo encendido | `systemctl is-enabled nginx`, y reiniciar de verdad |

Los tres pueden no coincidir, y mirar uno no contesta por los otros.

## De escrito a cargado

```sh
sudo nginx -t
sudo systemctl reload nginx
curl -i http://127.0.0.1:8080/lista.txt
```

- **`nginx -t`** lee los archivos y dice si los entiende. No toca el servicio que está andando: después de un `-t` exitoso, nginx sigue contestando con lo anterior.
- **`systemctl reload`** le pide al servicio que vuelva a leer su configuración. Si es válida, nginx pone en marcha workers nuevos con ella y deja que los viejos terminen lo que estaban atendiendo. Si no es válida, **sigue con la anterior**.
- **`curl -i`** hace un pedido y muestra la respuesta con su código. Es la única de las tres que mira lo cargado.

Que un reload fallido no corte el servicio es una ventaja y también una trampa. El archivo roto queda en el disco y nadie lo nota, porque todo sigue contestando. En el próximo encendido no hay una configuración anterior de la que agarrarse: nginx lee el archivo roto y no arranca. La falla aparece días después del cambio que la causó.

Que `reload` no dé error tampoco alcanza: si el puerto nuevo está ocupado, nginx sigue con la configuración anterior y el aviso queda en `error.log`.

## Andando y habilitado

systemd guarda por separado dos cosas:

- si el servicio **está andando ahora**: `systemctl is-active nginx`; se cambia con `start` y `stop`;
- si **va a arrancar solo** con la máquina: `systemctl is-enabled nginx`; se cambia con `enable` y `disable`.

`disable` no para un servicio que está andando, y `enable` no arranca uno parado. Un servidor puede contestar perfecto hoy y no volver después de un corte de luz.

## La comprobación que vale

Reiniciar la máquina prueba las tres cosas juntas: obliga a leer del disco, con lo que esté habilitado y sin nada de lo que arrancaste a mano. En una máquina virtual propia cuesta un minuto. En un servidor que otras personas están usando, no se reinicia para probar sin acordarlo antes.

Aun así, la prueba tiene un límite. Muestra que hoy, con lo que hay en el disco, el servidor vuelve. No muestra que alguien pueda llegar al mismo resultado desde una instalación nueva siguiendo tu registro.

## Para decidir sin ayuda

Caso ficticio. El sobrino te pasa estas cuatro salidas del servidor de la ferretería, sacadas una atrás de la otra, y dice: «está todo en orden, podés irte tranquilo».

```text
$ grep listen /etc/nginx/sites-available/ferreteria
    listen 127.0.0.1:9090;
$ curl -i http://127.0.0.1:8080/lista.txt
HTTP/1.1 200 OK
(recortado)
$ systemctl is-active nginx
active
$ systemctl is-enabled nginx
disabled
```

(Listado de ejemplo, armado para el caso.) Antes del chequeo, escribí qué pasa si la máquina se apaga y se enciende, y qué harías antes de irte. La lectura no lo resuelve.

## Para llevarte

- Un comando puede hacer varios cambios. El registro anota los que muestra la comparación con la foto de antes, no los que quisiste hacer.
- Cada foto ve una sola clase de cambio. «Sin diferencias» en una no dice nada de las otras.
- `/usr` es de los paquetes; tu configuración va en `/etc`, tus programas en `/usr/local` y los datos que servís en `/srv`.
- Escrito, cargado y al arrancar son tres estados. Se comprueban por separado, y un reinicio los prueba juntos.
- Una foto habla del momento en que se sacó. Si pasó un rato, sacala de nuevo antes de concluir.

> **Fuente:** que los cambios no se aplican hasta recargar o reiniciar, y que nginx vuelve a la configuración anterior si la nueva falla, de [Beginner’s Guide](https://nginx.org/en/docs/beginners_guide.html) y [Controlling nginx](https://nginx.org/en/docs/control.html), de nginx. Que Debian comprueba la configuración antes de arrancar el servicio, del archivo [nginx.service](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx-common.nginx.service/) del paquete. `reload`, `enable`, `disable`, `is-active` e `is-enabled`, de [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html). Que un puerto ocupado no hace fallar el `reload`, del [código fuente de nginx 1.26.3](https://github.com/nginx/nginx/blob/release-1.26.3/src/core/ngx_connection.c). Todo eso solo se enlaza. El caso y la tabla de estados son propios.
