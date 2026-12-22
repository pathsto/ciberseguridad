# Solución: la guía del registro

Las equivocadas son la **3**, la **4** y la **6**. Las pruebas de acá son deducciones a partir de la documentación y de los paquetes: no se corrieron en una máquina virtual.

## Las tres equivocadas

**3. `apt remove nginx` no deja la máquina como estaba.** `remove` saca los archivos del paquete y deja su configuración. Además, el comando de instalación trajo dos paquetes, y este nombra uno: `nginx-common`, con todo `/etc/nginx`, sigue instalado. **Evidencia:** la comparación de fotos de la lectura 1, con dos líneas en `paquetes.txt`. **Prueba mínima:** `apt-get -s remove nginx` muestra qué haría sin hacerlo; esperás ver `nginx` en la lista de lo que se saca y `nginx-common`, a lo sumo, entre lo que «ya no es necesario». **Qué hacía falta para darse cuenta:** pasar de «un comando» a «qué cambió». Que se haya instalado con un comando no dice cuántas cosas entraron.

**4. `nginx -t` no carga nada.** Lee los archivos, dice si los entiende y termina. El servicio que atiende los pedidos es otro proceso y sigue con lo que leyó al arrancar o en el último `reload`. **Evidencia:** en el tramo 3, después de un `-t` exitoso y antes del `reload`, el 8080 no aceptaba conexiones y el 80 seguía contestando. **Prueba mínima:** cambiar el puerto en el archivo, correr `sudo nginx -t` y pedir la página en los dos puertos: contesta el viejo. **Qué hacía falta:** separar escrito de cargado.

**6. Los permisos cuentan.** Es verdad que el proceso principal corre como root. Pero los pedidos los atienden los workers, que corren como `www-data`, y el archivo lo abre el worker. **Evidencia:** la línea `user www-data;` de `/etc/nginx/nginx.conf`. **Prueba mínima:** `ps -o user,args -C nginx` muestra las dos cuentas, y `sudo -u www-data cat /srv/ferreteria/sueldos.txt` da `Permission denied` (desde una terminal de root sin `sudo`, `runuser -u www-data -- cat /srv/ferreteria/sueldos.txt`). **Qué hacía falta:** preguntar qué proceso hace la operación, no cuál es el más poderoso. El dato es cierto; la conclusión, no.

## Las correctas que se les parecen

- **1 y 2** son las dos correctas, aunque forman un par. Cada una dice qué no ve una foto: la de paquetes no ve la configuración, y la de contenidos no ve los permisos. Ninguna promete lo contrario.
- **5** es correcta y se parece a la 4, pero distingue bien los estados: lo cargado sigue andando, lo escrito está roto y el arranque va a leer lo escrito.
- **7** es correcta por la misma razón: `enable` y `disable` cambian el arranque; `start` y `stop`, lo que anda ahora. Dice que «se puede seguir viendo», y es así mientras nadie pare el servicio.
- **8** es correcta: `/usr/bin` es de los paquetes y `/usr/local` está reservado para lo que se instala a mano. No tiene el defecto de la 3, porque no promete que el script quede en ningún registro.
- **9** es correcta: una snapshot devuelve el estado completo, y lo que se escribió después se pierde. Es la diferencia con la 3: volver al estado guardado sí deja la máquina como estaba, a cambio de perder todo lo posterior.

Los atajos no sirven acá: el primer par es de dos correctas, la 6 no tiene pareja, y las equivocadas no son ni las más largas ni las más cortas.
