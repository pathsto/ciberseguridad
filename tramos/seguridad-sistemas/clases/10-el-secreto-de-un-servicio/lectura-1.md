# Por dónde se ve una clave

## Un programa que también tiene que identificarse

Caso ficticio. En un equipo de Vivero Quintral, el servicio `turnos` muestra en una página los turnos de riego y la humedad del suelo. La humedad se la pide a otro programa, `humedad`, que contesta solo si el pedido trae una **clave**: un texto largo, hecho al azar, que se manda en cada pedido. Quien tiene la clave puede pedir como si fuera `turnos`. No hay segundo factor ni nadie que pregunte. Eso la hace un **secreto**.

Los dos programas corren de fondo y los arranca **systemd**, que lee en un archivo de texto, la **unidad** (*unit file*), qué programa correr, con qué cuenta y con qué límites. `turnos` ya tiene su propia cuenta y no puede escribir donde no le toca. Pero alguien tuvo que darle la clave, y eligió el camino más corto:

```ini
[Service]
User=turnos
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py --detalle --clave viv_3f…
```

`ExecStart` es el comando que arranca el programa. Lo que va después del nombre del programa son sus **argumentos**. Funciona. La pregunta de esta clase es quién más la ve.

## Cinco lugares

La clave se escribió una vez y quedó en varios lados. Cada uno tiene sus propias reglas sobre quién lo lee:

| Lugar | Por qué llega ahí | Quién lo puede leer en Debian, si nadie cambió nada |
| --- | --- | --- |
| **Argumentos** del proceso | Son parte de su comando | Cualquier cuenta, con `ps` |
| **Entorno** del proceso | Alguien la puso en una variable | La misma cuenta y root |
| **Unidad** | Se escribió en el archivo | Cualquier cuenta |
| **Registro** | El programa anotó de más | root y los grupos que leen el registro, como `systemd-journal` y `adm` |
| **Historial de Git** | Se guardó una versión con la clave | Quien pueda leer el repositorio, o tenga una copia |

El **entorno** es una lista de variables, `NOMBRE=valor`, que cada programa recibe al arrancar y les pasa a los que él arranca. **Git** guarda las versiones de una carpeta: cada versión guardada es un *commit*, y el conjunto es el **historial**.

## La trampa del entorno

En la tabla, el entorno parece un buen lugar: las demás cuentas no lo leen. Por eso es el arreglo más común. Pero la variable hay que escribirla en alguna parte, y con systemd se suele escribir así:

```ini
Environment=TURNOS_CLAVE=viv_3f…
```

Esa línea está en la unidad, que cualquiera lee. Y si se cierra el archivo, queda otra puerta: systemd les contesta a todas las cuentas cómo está configurado un servicio. `systemctl show turnos -p Environment` muestra la variable **sin abrir el archivo**. Su manual lo dice sin vueltas: las variables de entorno no son un lugar para secretos.

Hay un segundo motivo. El entorno pasa de un programa a los que él arranca. Si `turnos` llamara a otro programa, ese también recibiría la clave, la necesite o no.

## Un caso resuelto: el faro

Caso ficticio. En un faro, un servicio manda el estado de la lámpara a una central. La clave está en `Environment=`, y el archivo de la unidad tiene permisos para que lo lea solo root. Alguien dice que así está bien. Se revisa en orden:

1. **¿Dónde está escrita?** En la unidad. `ls -l` confirma que las demás cuentas no la abren.
2. **¿Quién más tiene ese dato?** systemd, que leyó el archivo. Con una cuenta común, `systemctl show faro -p Environment` muestra la clave.
3. **¿Qué arranca ese programa?** Llama a `gzip` para comprimir. `gzip` la recibe en su entorno.
4. **¿Dónde quedó antes?** Se pregunta si la unidad estuvo en un repositorio y si el programa anota sus pedidos.

El permiso del archivo estaba bien. Lo que faltó fue seguir el dato: **la pregunta no es dónde la guardé, sino por dónde pasa**.

## Buscar sin mostrarla

Para buscar una clave hay que saber cómo es. En el vivero todas empiezan con `viv_`, así que alcanza con buscar ese comienzo.

La búsqueda se hace con la cuenta que te preocupa, no con la tuya. `sudo -u visita comando` corre un comando con la cuenta `visita`. Si buscás como root, vas a encontrarla en todos lados y no vas a saber quién más la ve.

> **Fuente:** que el entorno se expone por systemd y se hereda, de `Environment=` en [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html) y de la introducción de [System and Service Credentials](https://systemd.io/CREDENTIALS/); quién lee el registro, de [journalctl(1)](https://manpages.debian.org/trixie/systemd/journalctl.1.en.html). Son páginas que solo se enlazan. Qué cuenta ve cada lugar salió de una prueba propia en Debian 13. Los casos son propios.
