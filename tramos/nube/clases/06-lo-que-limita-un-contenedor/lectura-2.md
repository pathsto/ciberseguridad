# Qué queda al alcance (8 min)

Decir «falta un límite» no alcanza para decidir. Hay que decir **qué queda al alcance** y **qué opción se cambia**. No todas las opciones pesan lo mismo.

## Un caso resuelto: el socket en solo lectura

El **socket de Docker** es `/var/run/docker.sock`. Parece un archivo, y es un punto de conexión: los programas se conectan ahí para darle órdenes a Docker.

**Caso ficticio.** Un gimnasio tiene «tablero», un programa que muestra qué contenedores están corriendo. Le montaron el socket así: `/var/run/docker.sock:/var/run/docker.sock:ro`. Dicen: «Solo puede mirar, porque termina en `ro`».

1. **Qué frena `ro`.** Cambiar el archivo: borrarlo, o cambiar sus permisos.
2. **Qué no frena.** Conectarse y mandar un pedido. Un pedido no escribe en el archivo: pasa por él, como una llamada pasa por un teléfono atornillado a la mesa.
3. **Quién cumple la orden.** Docker, que suele correr como root, afuera del contenedor. Los límites de «tablero» no lo alcanzan.
4. **Qué queda al alcance.** La máquina entera. Se le puede pedir a Docker otro contenedor, con cualquier opción.
5. **Qué se cambia.** Se saca el montaje. Si «tablero» necesita la lista, un programa de la máquina la escribe en un archivo cada minuto, y ese archivo sí se monta en solo lectura.

La conclusión de `ro` es otra en una carpeta común: ahí, leer o escribir archivos es todo lo que se puede hacer, y `ro` saca la mitad.

## Las otras opciones

- **Modo privilegiado.** Da todas las capabilities, apaga el filtro y da acceso a los dispositivos de la máquina, como los discos. Docker lo dice sin vueltas: un contenedor así no está aislado de forma segura. Casi siempre se pidió por una sola cosa. Se da esa cosa: por ejemplo, un dispositivo, con `--device`.
- **La red de la máquina.** Hay programas que escuchan en `127.0.0.1`, la dirección que solo se alcanza desde la misma máquina, y por eso no piden contraseña. Con `host`, el contenedor cuenta como la misma máquina.
- **El filtro apagado.** Por sí solo no abre ningún archivo. Deja pedirle más cosas al kernel, que es el que comparten todos. Si el kernel tiene una falla, hay más formas de llegar a ella. El de Docker frena unas 44 llamadas de más de 300.
- **Sin tope de memoria.** No muestra datos de nadie. Puede frenar a los otros programas de la máquina.
- **Una carpeta del sistema.** `/etc` guarda la configuración y las cuentas. Si se puede escribir ahí, se puede cambiar quién entra. El NIST la nombra entre sus ejemplos de lugares que controlan el sistema. En solo lectura baja el riesgo, y todavía muestra cómo está armada la máquina.

**Las opciones se combinan.** Una carpeta del sistema con otra cuenta permite leer algunas cosas. Con root, permite cambiarlas: para el kernel, el root del contenedor es el mismo de la máquina, salvo que Docker esté configurado para separarlos.

## Uno para completar

**Caso ficticio.** En una radio, «hora» muestra la hora en una pantalla. Lo lanzaron como root y con `--cap-add SYS_TIME`, la capability que permite cambiar el reloj. La documentación de Docker aclara que la fecha y la hora no se separan por contenedor.

Completá en tu hoja:

- Si el programa cambia la hora, la cambia para…
- Para mostrar la hora, `SYS_TIME`…, porque leer el reloj…
- La opción que se cambia es… Y además…

Para comparar: la cambia para toda la máquina, y con eso confunde los registros y los vencimientos. No hace falta: leer la hora no pide ningún poder. Se saca `--cap-add`, y además se elige otra cuenta.

> **Fuentes:** que el socket en solo lectura sigue aceptando órdenes, adaptado de la regla 1 de [Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: traducción, resumen y ejemplo propio. Las carpetas del sistema, del §3.4.3 de la [SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), del NIST, dominio público de Estados Unidos. En inglés y solo enlazadas, de Docker: el modo privilegiado, de [docker container run](https://docs.docker.com/reference/cli/docker/container/run/); la red, de [Host network driver](https://docs.docker.com/engine/network/drivers/host/); el filtro y la hora, de [Seccomp security profiles for Docker](https://docs.docker.com/engine/security/seccomp/). Los casos son propios.
