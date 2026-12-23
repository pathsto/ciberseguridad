# Solución: la guía de permisos del vivero

Las equivocadas son la **2**, la **7** y la **8**.

## Las tres equivocadas

**2. Es al revés: sin argumentos en la regla, pasa cualquiera.** **Evidencia:** `sudoers(5)` dice que, si no se especifican argumentos, la persona puede correr el comando con los que quiera. **Prueba mínima:** en `trabajo/turnos-teo`, sin instalarlo, una regla que termine en `/usr/bin/systemctl`, y `bash check.sh`: aparecen como permitidos los pedidos de parar `turnos` y de reiniciar `ssh`. **Qué hacía falta:** escribir los argumentos, o `""` si no lleva ninguno.

**7. Las reglas se suman.** La regla exacta no le saca nada a quien ya puede todo. **Evidencia y prueba mínima:** `sudo -l -U teo` muestra las dos reglas, y un pedido que la exacta no nombra, como parar `turnos`, coincide con la del grupo. **Qué hacía falta:** sacar a Teo del grupo `sudo`, además de darle su regla.

**8. Son dos permisos separados.** Un programa setuid no consulta las reglas de sudo: el permiso está en el archivo. **Evidencia:** la `s` y la `x` del final en `ls -l /usr/bin/passwd`. **Prueba mínima:** una cuenta sin ninguna regla de sudo cambia su propia contraseña con `passwd`: tiene que poder. **Qué hacía falta:** decidir cada programa setuid por su cuenta, con `chmod u-s` si sobra.

## Las correctas que se les parecen

- **1** es correcta con la configuración que trae Debian: la regla de Teo no lleva nada que cambie eso.
- **3** es correcta y es la pareja de la 2: lo que cierra los argumentos es escribir `""`, no dejarlos afuera.
- **4** es correcta: `visudo` revisa cómo está escrita la regla. `teo ALL=(ALL:ALL) ALL` está bien escrita.
- **5** es correcta: lo viste en la parte 3, con el editor abierto.
- **6** es correcta. Se parece a la 5 en que las dos hablan de quién puede cambiar algo. Si Teo escribe en la carpeta, elige qué se ejecuta como root.
- **9** es correcta: el paquete contesta de dónde vino. El para qué lo contesta quien usa el equipo.

Los atajos no sirven acá: la 5 y la 6 son correctas las dos, la 7 está sola, y las equivocadas no son las más largas.
