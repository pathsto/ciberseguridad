# Las tres equivocadas: 3, 5 y 8

Las tres parten de una salida bien copiada. El error está en lo que Bruno deduce. Las pruebas de abajo no se corrieron en Debian: dicen qué se espera, y por qué.

## La 3: la página lo muestra porque nginx es root

- **Qué la refuta.** `ps` muestra dos procesos. El que arranca es root; el que atiende los pedidos y abre los archivos es el worker, y corre como `www-data`. `ls -l` muestra `-rw-r-----` y el grupo `www-data`: el worker lee por la **`r` del grupo**. Nadie se salteó nada.
- **Prueba mínima.** En una máquina virtual propia, `sudo chmod g-r` al archivo y pedir la página. Si Bruno tuviera razón, se seguiría viendo. Se espera un 403. Después, `sudo chmod g+r`. Sin máquina virtual alcanza con las dos líneas de arriba.
- **Por qué importa.** Quien crea la 3 va a pensar que los permisos no protegen nada de nginx.

## La 5: `reservas` son dos procesos con dos cuentas

- **Qué la refuta.** Las dos filas tienen el mismo PID, 640. Lo que cambia es el LWP, y `NLWP` dice 2: es **un proceso con dos hilos**. Los hilos comparten la memoria, así que no hay motivo para suponer una cuenta por hilo.
- **Prueba mínima.** `ps -C reservas -o pid,nlwp`, sin `-L`: se espera una sola fila, con un 2. Si fueran dos procesos, habría dos PID.
- **Qué puede ser entonces.** El «a veces» va bien con una race condition: los dos hilos leen la misma parcela libre antes de que uno la marque. Es una hipótesis: para confirmarla hay que ver el código.

## La 8: desde el contenedor se ven todos los procesos

- **Qué la refuta.** `docker exec mapa ps -e` muestra dos: `mapa`, con el PID 1, y el propio `ps`. No está `reservas`, ni nginx. Compartir el kernel no es compartir la vista: cada contenedor tiene su **namespace** de PID, su propia lista de procesos.
- **Prueba mínima.** Es esa misma línea. Al revés sí pasa: `ps -e` en la máquina virtual muestra también el proceso `mapa`, con otro PID.
- **Cuándo sería cierta.** Si el contenedor se hubiera creado con `--pid=host`. La salida muestra que no.

## Las correctas

- **1.** `line 6` prueba que Bash estaba ejecutando el script. Falta saber si el permiso que falta es del archivo o de la carpeta: el parte no lo afirma.
- **2.** `df` muestra dos sistemas de archivos distintos. En el mismo, `mv` solo cambia el nombre de lugar. Que `/` haya bajado enseguida indica además que ningún proceso tenía ese log abierto.
- **4.** `cmp` sin salida y con 0 dice que los contenidos son iguales. Bruno marca bien el límite: iguales no es actualizados.
- **6.** El mensaje nombra la causa y `df` la confirma. Un permiso daría `Permission denied`.
- **7.** Las dos líneas de `uname -r` coinciden. La imagen trae archivos, no un kernel.
- **9.** `enabled` es un pedido guardado, no un resultado. Dice qué va a intentar y qué falta mirar.

**Si marcaste la 6 o la 9,** releé qué afirman: las dos se quedan dentro de lo que la salida muestra. **Si marcaste la 2** porque Bruno no comprobó que el log estuviera cerrado, tu cuidado es bueno: es la pregunta correcta cuando `df` **no** baja. Acá bajó.

> **Fuente:** que los workers de nginx atienden los pedidos, de [Beginner’s Guide](https://nginx.org/en/docs/beginners_guide.html); las columnas de `ps`, de [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html); la vista de procesos de cada namespace, de [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html). Se enlazan. El caso y las salidas son propios.
