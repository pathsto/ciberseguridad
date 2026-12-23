# Dónde va cada cosa y quién llega a leerla

## El árbol dice de quién es cada archivo

Un sistema Linux tiene un solo árbol de carpetas, que empieza en `/`. Dónde está un archivo no es un detalle de orden: dice quién lo administra. Debian sigue un estándar, el *Filesystem Hierarchy Standard* (FHS). Para montar un servidor alcanza con cinco lugares:

| Lugar | Qué va | Quién lo cambia |
| --- | --- | --- |
| `/usr` | Programas y archivos que traen los paquetes | Los paquetes. Vos no |
| `/usr/local` | Lo que instalás a mano, como `estado.sh` en la clase 11 | Vos |
| `/etc` | Configuración de esta máquina | Los paquetes traen una inicial; vos la cambiás |
| `/srv` | Los datos que el servidor entrega | Vos |
| `/var` | Lo que cambia solo mientras el sistema anda, como los logs (archivos de registro) de `/var/log` | Los servicios |

¿Qué pasa si no se respeta? Supongamos que alguien corrige una opción en `/usr/lib/systemd/system/nginx.service`, un archivo del paquete. Funciona. Cuando llega una actualización, el paquete vuelve a poner su versión y el cambio desaparece sin preguntar. En cambio, los archivos de `/etc` que el paquete declara como configuración se tratan distinto. Si vos no los tocaste, se actualizan. Si los tocaste y la versión nueva también cambió, `dpkg`, el programa que instala los paquetes, te pregunta con cuál te quedás.

Por eso un cambio en `/usr` es una bomba de tiempo, aunque hoy ande: el registro diría que está hecho y la máquina ya no lo tendría.

## Agregar en vez de editar

Dentro de `/etc`, conviene un archivo propio antes que editar uno del paquete. El `nginx.conf` de Debian lee todo lo que haya en `/etc/nginx/sites-enabled/`. La costumbre es escribir cada sitio en `sites-available` y activarlo con un enlace simbólico:

```text
/etc/nginx/sites-available/ferreteria    el archivo, escrito una vez
/etc/nginx/sites-enabled/ferreteria      un enlace al anterior: activa el sitio
```

El sitio de la ferretería tiene cuatro líneas:

```nginx
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
```

- `listen` dice en qué dirección y puerto acepta conexiones. Con `127.0.0.1`, solo desde la misma máquina: para probar alcanza y no se le abre nada a otras máquinas.
- `root` dice en qué carpeta busca. nginx pega la ruta del pedido al final: si le piden `/lista.txt`, abre `/srv/ferreteria/precios/lista.txt`. No tiene nada que ver con la cuenta root, aunque se escriba igual.

Desactivar el sitio es borrar el enlace: el archivo queda. En la foto, esa activación aparece en `permisos.txt`, que muestra los enlaces, y no en `etc-contenido.txt`, que solo mira archivos comunes.

## Con qué cuenta lee nginx

nginx corre como varios procesos. El principal arranca como root, lee la configuración y abre los puertos. Los que atienden los pedidos se llaman *workers* y corren con la cuenta que indica la línea `user` de `nginx.conf`: en Debian, `www-data`. Cuando llega un pedido, el archivo lo abre un worker. Entonces vale lo de la clase 9: `www-data` tiene que poder pasar por cada carpeta del camino y leer el archivo.

`www-data` no es Marta ni está en el grupo `ferreteria`. Le toca la clase de las demás cuentas, como a Lucía:

| Componente | Permisos | A `www-data` le toca | Resultado |
| --- | --- | --- | --- |
| `/srv/ferreteria` | `drwxr-x--x` | `--x` | Pasa |
| `/srv/ferreteria/precios` | `drwxr-xr-x` | `r-x` | Pasa |
| `/srv/ferreteria/precios/lista.txt` | `-rw-r--r--` | `r--` | La lee: contesta `200` |

nginx traduce el error del kernel a un código para el navegador:

- `ENOENT`, no existe: contesta **404**.
- `EACCES`, sin permiso: contesta **403**.

Un 403 también aparece por otra causa: si se pide una carpeta, no hay una página de inicio y nginx no tiene permitido mostrar la lista. El código es el mismo; `/var/log/nginx/error.log` dice cuál de las dos fue.

## Para completar: una carpeta más arriba

Caso ficticio. Marta quiere que también se vea `stock.txt`. El sobrino cambia una línea: `root /srv/ferreteria;`. «No hay problema con los sueldos», dice, «porque `sueldos.txt` está en 600».

Con los permisos de la clase 9, completá qué contesta nginx a cada pedido y **por qué**:

| Pedido | Archivo | Permisos | Contesta |
| --- | --- | --- | --- |
| `/precios/lista.txt` | `lista.txt` | `-rw-r--r--` | 200 |
| `/stock.txt` | `stock.txt` | `-rw-rw-r--` | … |
| `/sueldos.txt` | `sueldos.txt` | `-rw-------` | … |
| `/pedidos/prueba.txt` | en `pedidos`, `drwxrwx---` | no importa | … |

El sobrino acierta con `sueldos.txt`. Pero ¿de qué depende ahora que los sueldos no se publiquen? Pensá en una copia como la `.sueldos.bak` de la clase 11, con permisos 644, en esa misma carpeta. El chequeo lo pregunta.

> **Fuente:** el propósito de cada carpeta, adaptado de §B.2, «Organización de la jerarquía del sistema de archivos», y el trato de los archivos de configuración, de §5.2.3, los dos de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.filesystem-hierarchy.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: selección, resumen y la columna de quién lo cambia. `listen` y `root`, de la documentación de nginx, módulo [ngx_http_core_module](https://nginx.org/en/docs/http/ngx_http_core_module.html), y `user`, de [ngx_core_module](https://nginx.org/en/docs/ngx_core_module.html#user); los códigos 403 y 404, de su código fuente, versión 1.26.3 ([ngx_http_static_module.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/modules/ngx_http_static_module.c) y [ngx_http_core_module.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http_core_module.c)); que Debian usa `www-data` y lee `sites-enabled`, del `nginx.conf` del [paquete](https://packages.debian.org/trixie/nginx). Todo eso solo se enlaza. El caso, las tablas y las respuestas de nginx son deducciones propias, no salidas observadas.
