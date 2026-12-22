# La carpeta que se monta

El programa de etiquetas tiene que leer la lista de precios, que está en la máquina virtual, en `/srv/ferreteria` de la clase 9. Este bloque te da cuatro opciones de `docker run` y tres datos, y te deja decidir cómo correrlo.

## Cuatro opciones de `docker run`

| Opción | Qué hace |
| --- | --- |
| `-v <origen>:<destino>` | **Monta** (*bind mount*) una carpeta de la máquina dentro del contenedor: lo que el contenedor lee o escribe en `<destino>` es lo que está en `<origen>`, y los cambios quedan en la máquina |
| `-v <origen>:<destino>:ro` | Lo mismo, pero en solo lectura (*read-only*): el contenedor no puede cambiar nada ahí |
| `--user <uid>:<gid>` | Corre el programa con ese número de cuenta y ese número de grupo, en lugar de root |
| `--group-add <gid>` | Le suma al programa otro grupo |

## Tres datos

- **El núcleo compara números.** En la clase 9 viste que el inodo guarda la dueña y el grupo; lo que guarda son números. Los nombres salen de `/etc/passwd` y `/etc/group`, y cada contenedor tiene los de su imagen. Por eso, en la prueba propia, `ls -ln` de la carpeta montada mostró los mismos números adentro y afuera, y un programa con `--user 1001:1001` no tenía nombre:

  ```text
  $ ls -ln /srv/ferreteria
  total 16
  drwxrwx--- 2 1000 1003 4096 Dec 19 03:58 pedidos
  drwxr-xr-x 2 1000 1003 4096 Dec 19 03:58 precios
  -rw-rw-r-- 1 1000 1003   24 Dec 19 03:58 stock.txt
  -rw------- 1 1000 1003   26 Dec 19 03:58 sueldos.txt
  $ docker run --rm --network none --user 1001:1001 alpine:3.22 id
  uid=1001 gid=1001 groups=1001
  ```

  (En la prueba, la carpeta estaba en otra ruta de la computadora; se muestra con la ruta de la máquina virtual.) En la máquina virtual de la clase 9, 1000 es `marta`, 1001 es `tomas`, 1002 es `lucia` y 1003 es el grupo `ferreteria`. Adentro de Alpine, esos números no tienen nombre, pero el núcleo los trata igual.
- **Root en el contenedor conserva parte de sus poderes.** Si no se le pide otra cosa, Docker corre el programa como root y le deja una lista de **capacidades** (*capabilities*), los pedazos en que Linux divide los poderes de root. Entre las que deja está `CAP_DAC_OVERRIDE`, que saltea los controles de permisos de lectura, escritura y ejecución.
- **Usar Docker es casi ser root.** La documentación de Docker lo advierte dos veces: el grupo `docker` le da a una cuenta privilegios de nivel root, y solo las cuentas de confianza deberían poder darle órdenes a Docker, porque se puede correr un contenedor que monte la carpeta `/` de la máquina y la modifique sin restricciones.

## Un caso para decidir

Caso ficticio. El programa de etiquetas solo necesita leer `precios/lista.txt`. El sobrino lo quiere dejar corriendo así:

```sh
docker run -d --name etiquetas -v /srv/ferreteria:/datos etiquetas:1.0
```

La imagen `etiquetas:1.0` no dice con qué cuenta corre, así que corre como root. Marta, que no se lleva bien con la terminal, pide además que Tomás pueda reiniciar el contenedor sin llamarla. Hay tres propuestas:

1. Dejar el comando como está.
2. Montar solo lo que necesita, en solo lectura, y correrlo con la cuenta de Tomás: `docker run -d --name etiquetas --user 1001:1001 -v /srv/ferreteria/precios:/datos:ro etiquetas:1.0`.
3. Cualquiera de las dos, y además sumar a Tomás al grupo `docker` (`sudo adduser tomas docker`) para que pueda reiniciarlo sin `sudo`.

En papel, sin seguir leyendo, anotá:

- con la propuesta 1, si el programa podría leer `sueldos.txt` y modificar `stock.txt`, y qué dato lo decide;
- con la propuesta 2, qué archivos puede leer, qué pasa si intenta escribir y qué cuenta de la máquina virtual le toca para cada permiso;
- qué podría hacer Tomás con la propuesta 3, además de reiniciar el contenedor;
- cómo comprobarías tu respuesta y qué no probarían esas comprobaciones.

Decidilo solo, sin ayuda: el chequeo pregunta por estos puntos.

## Para llevarte

- Un contenedor es un proceso de la máquina: lo atiende su núcleo. La imagen pone los archivos y la parte del sistema que corre en modo usuario; el núcleo no viene en la imagen. Una máquina virtual, en cambio, arranca su propio núcleo.
- Los espacios de nombres cambian lo que el proceso ve (sus procesos, sus archivos, su nombre, su red); los grupos de control limitan lo que puede gastar. Por eso un tope se lee en `/sys/fs/cgroup` y no en `nproc` ni en `free`.
- Para el núcleo, una cuenta es un número: root en un contenedor es el 0 de la máquina, salvo que se reasignen las cuentas, y lo que se monta con `-v` queda sujeto a esos números.
- La separación de una máquina virtual la pone el hipervisor; la de un contenedor, el núcleo que comparte con los demás.

> **Fuente:** las opciones `-v` y `ro`, de «Options for --volume» y «Use a read-only bind mount» en [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/); `--user` y `--group-add`, de las secciones «User» y «Additional groups» de [Running containers](https://docs.docker.com/engine/containers/run/), y la lista de capacidades que Docker deja por defecto, con `DAC_OVERRIDE`, de la sección «Runtime privilege and Linux capabilities» de la misma página; que el grupo `docker` da privilegios de nivel root, del aviso de «Manage Docker as a non-root user» en [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/); que solo las cuentas de confianza deberían controlar Docker y que un contenedor puede montar `/`, de «Docker daemon attack surface» en [Docker Engine security](https://docs.docker.com/engine/security/). La documentación de Docker solo se enlaza (Apache 2.0). Qué son las capacidades y qué saltea `CAP_DAC_OVERRIDE`, de [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html), sección «Capabilities list», que solo se enlaza. La separación de cada una, de «Containers versus virtual machines» en [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), de Docker. El caso, la imagen `etiquetas:1.0` y las propuestas son propios y ficticios; las salidas son de pruebas propias.
