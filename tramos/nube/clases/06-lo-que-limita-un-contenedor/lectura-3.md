# Lo justo, y cuándo no alcanza (8 min)

Ya sabés qué límites no hay que sacar. Se puede ir más lejos: sacar también lo que Docker da y el programa no usa.

## Un contenedor con lo justo

| Qué se pide | Opción | Campo en `docker inspect` |
| --- | --- | --- |
| Otra cuenta, que no sea root | `--user 10001:10001` | `User` |
| Ninguna capability | `--cap-drop ALL` | `CapDrop` |
| Que no gane privilegios después, al ejecutar otro programa | `--security-opt no-new-privileges` | `SecurityOpt` |
| Que no pueda cambiar los archivos de su imagen | `--read-only` | `ReadonlyRootfs` |
| Una carpeta en memoria para lo temporal | `--tmpfs /tmp:size=64m` | `Tmpfs` |
| Un tope de memoria | `--memory 384m` | `Memory`, en bytes |
| Un tope de procesos | `--pids-limit 60` | `PidsLimit` |

El filtro de llamadas no está en la tabla porque ya viene puesto: alcanza con no apagarlo.

Se empieza sin nada y se suma lo que la tarea pide. Los topes salen de medir: el uso más alto que se vio, con margen. Un tope más bajo que lo que el programa necesita lo corta.

## Lo que sigue compartido

Aun con lo justo, el programa le hace sus pedidos al kernel de la máquina. Si ese kernel tiene una falla, un programa preparado para usarla puede salir del contenedor. Recortar poderes achica las formas de llegar. No separa el kernel.

Una **máquina virtual chica** (*microVM*) arranca uno propio. El programa le hace sus pedidos a ese kernel, y para llegar a la máquina tiene que romper además el **hipervisor**, el programa que crea las máquinas virtuales. Cuesta algo: tarda más en arrancar y ocupa más memoria.

¿Cuándo vale ese costo? Cuando no confiás en lo que va a correr. La guía de OWASP nombra tres casos: código en el que no se confía, código de varios clientes en la misma máquina, y código que escriben y corren agentes de IA.

## Lo que ninguna separación arregla

| | Contenedor común | Contenedor con lo justo | Máquina virtual chica |
| --- | --- | --- | --- |
| **De quién es el kernel** | De la máquina | De la máquina | Propio |
| **Con una carpeta montada** | La lee, y si se puede escribir, la cambia | Igual, con los permisos de su cuenta | Igual, con los permisos que se le dieron |
| **Con una clave adentro** | La puede usar y copiar | Igual | Igual |

Las dos filas de abajo dicen casi lo mismo en las tres columnas. **Lo que le das a un programa ya cruzó la separación.** No tuvo que romper nada.

Por eso son dos preguntas distintas, y se contestan las dos:

1. **¿Cuánto confío en este código?** Decide si alcanza un contenedor.
2. **¿Qué le estoy dando?** Carpetas, claves y red. Decide qué se pierde aunque la separación aguante.

## Uno para decidir

**Caso ficticio.** Una inmobiliaria tiene dos programas. «avisos» lo escribieron ellos, tiene pruebas y lee la carpeta de avisos ya publicados. «planillas» abre archivos que manda cualquiera por correo, con un programa viejo que nadie actualiza, y le montaron la carpeta de contratos «por si hace falta».

En papel, sin seguir leyendo, anotá para cada uno si alcanza un contenedor con lo justo y qué le sacarías. El chequeo pregunta por esto.

## Para llevarte

- Un contenedor es un proceso con límites. Algunos se pierden por una opción de más, y otros porque nadie los pidió.
- Un hallazgo se escribe con qué queda al alcance y qué opción se cambia.
- `ro` frena los cambios en una carpeta. No frena las órdenes que pasan por un socket.
- Una máquina virtual separa el kernel. No protege lo que le montás ni la clave que le das.

> **Fuentes:** cuándo conviene una máquina virtual, qué limita, qué no protege y qué cuesta, adaptado de «Stronger isolation with VM-based containers», en [Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: traducción, resumen y tabla propia. De la misma guía, las opciones para recortar: reglas 2, 3, 4, 7 y 8. El tope de procesos, de [docker container run](https://docs.docker.com/reference/cli/docker/container/run/), y que conviene sacar todas las capabilities menos las que hacen falta, de «Linux kernel capabilities» en [Docker Engine security](https://docs.docker.com/engine/security/): en inglés y solo enlazadas. La inmobiliaria y los números son inventados.
