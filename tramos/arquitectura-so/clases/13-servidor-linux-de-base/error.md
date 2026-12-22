# La guía del registro

Caso ficticio. El sobrino le dejó a Marta esta guía para que otra persona pueda mantener el servidor de la ferretería, un Debian 13 con nginx instalado de los paquetes. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando, qué esperás que dé y, si tenés la máquina virtual, qué dio. Para las correctas, escribí qué la sostiene.

> **Guía para mantener el servidor**
>
> 1. Que `paquetes.txt` dé igual antes y después no prueba que nadie haya tocado la configuración: cambiar una línea de `nginx.conf` no agrega ni saca paquetes.
> 2. Que `etc-contenido.txt` dé igual tampoco prueba que en `/etc` esté todo como antes: un `chmod` no cambia la huella de un archivo.
> 3. Para retirar el servidor alcanza con `sudo apt remove nginx`: lo que entró con un solo comando sale con un solo comando, y la máquina queda como estaba.
> 4. Si `sudo nginx -t` dice «test is successful», los pedidos que lleguen desde ese momento ya se contestan con la configuración nueva.
> 5. Si un `reload` falla porque el archivo tiene un error, el sitio se sigue viendo, pero hay que arreglarlo antes de que la máquina se reinicie.
> 6. nginx puede entregar cualquier archivo de `/srv`, tenga los permisos que tenga, porque su proceso principal corre como root.
> 7. Después de `sudo systemctl disable nginx` el sitio se puede seguir viendo: `disable` cambia lo que pasa al encender, no lo que está andando.
> 8. Un script propio va en `/usr/local/bin` y no en `/usr/bin`: ahí ningún paquete de Debian lo va a pisar al actualizarse.
> 9. Restaurar una snapshot devuelve la máquina al estado guardado, pero también borra el registro si estaba guardado solo adentro.

Marta va a darle esta guía a quien contrate: lo que no corrijas, lo va a creer.
