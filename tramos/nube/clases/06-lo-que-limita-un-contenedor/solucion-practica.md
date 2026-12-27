# Solución: ocho configuraciones, un sitio y un agente

Tus palabras y tu orden pueden ser otros. Lo que se compara es qué límite se perdió, qué queda al alcance y qué dato lo muestra. Las salidas de Python son de una corrida real, con Python 3.14.4 en Linux, el 27 de diciembre de 2026.

## 1. Lo que ya venía

```text
boletin            root
conversor          sin hallazgos
etiquetas          root
indice             sin hallazgos
medidor            sin hallazgos
panel              socket
reloj              root
respaldo           root
```

No quiere decir que estén bien: el programa mira dos cosas y todavía le faltan seis.

## 2. Las lecturas

1. Sacar todas las capabilities, salvo las que el programa necesita de forma explícita.
2. Con darle acceso de root sin restricciones a la máquina.
3. Una carpeta de la máquina montada con escritura, una credencial expuesta y el acceso a la red que se permitió.
4. Ampliar la lista de llamadas al sistema permitidas, correr en modo privilegiado y montar carpetas delicadas de la máquina.

## 3. La tabla

| Configuración | Límite y campo | Qué queda al alcance | Qué se cambia |
| --- | --- | --- | --- |
| `boletin` | La cuenta: falta `User` | Es la cuenta 0 también para la máquina. En la carpeta montada escribe como root, y si una falla lo deja salir, sale como root | `--user` con otra cuenta, que pueda escribir en `/srv/radio/boletines` |
| `panel` | El socket: `Binds` | La máquina entera, a través de Docker | Sacar el montaje. Un programa de la máquina escribe la lista en un archivo, y ese se monta con `:ro` |
| `respaldo` | La cuenta: `User` es `0:0`. Una carpeta del sistema: `Binds` | Leer y cambiar la configuración y las cuentas de la máquina | `:ro` en `/etc`, o mejor solo la carpeta que se quiere copiar, y otra cuenta. También sirve que la copia la haga un programa de la máquina, sin contenedor. Si hay que copiar archivos que solo lee root, seguir como root con `:ro` también vale, con el motivo escrito |
| `medidor` | La red: `NetworkMode` es `host` | Lo que escucha en la máquina, también lo que solo se abre desde ella | Sacar `host`. Lee y escribe en una carpeta: le alcanza `none` |
| `etiquetas` | La cuenta: `User` es `root`. El modo: `Privileged` | Todos los dispositivos, todas las capabilities y las llamadas sin filtro: casi lo mismo que un programa de la máquina | Sacar `--privileged`, dar solo la impresora con `--device`, y otra cuenta que pueda usarla |
| `reloj` | La cuenta: `User` es `0`. Una capability: `CapAdd` | Cambiar la hora de toda la máquina | Sacar `SYS_TIME`: leer la hora no la pide. Otra cuenta |
| `conversor` | El filtro: `SecurityOpt` | Más llamadas al kernel que comparten todos. No abre archivos por sí solo | Sacar `seccomp=unconfined`. Si algo deja de andar, buscar qué llamada le falta |
| `indice` | La memoria: falta `Memory` | La memoria de la máquina: puede frenar a los otros programas. No muestra datos | `--memory`, con margen sobre lo que usa |

En `etiquetas`, si anotaste además el filtro y las capabilities, también está bien: el modo privilegiado los incluye. Un socket es también algo del sistema: si lo anotaste así en `panel`, vale.

**Las dos que faltan un campo** son `boletin` e `indice`.

**El socket.** `:ro` impide cambiar el archivo del socket. Un pedido no lo cambia: se conecta y pasa por él. La orden la cumple Docker, afuera del contenedor y con sus propios permisos. La cuenta de `panel` está en el grupo 988, así que se puede conectar.

**El orden.** Primero, `panel`, `respaldo` o `etiquetas`. Las tres dejan la máquina al alcance sin que haga falta otra falla, y cualquiera de las tres se defiende. Al final, `indice` o `conversor`: el primero no muestra datos, y el segundo necesita además una falla del kernel. Si pusiste otro orden, fijate que tu motivo diga qué queda al alcance y no solo cómo se llama la opción.

## 4. La comprobación

Desde `for montaje`, `revisar.py` queda así:

```python
    for montaje in config["Binds"]:
        origen = origen_de(montaje)
        # Hecho: también cuenta si el montaje termina en :ro.
        if origen in SOCKETS:
            hallazgos.append("socket")
        elif es_del_sistema(origen):
            hallazgos.append("carpeta")

    if config["NetworkMode"] == "host":
        hallazgos.append("red")

    if config["Privileged"]:
        hallazgos.append("privilegiado")

    if config["CapAdd"]:
        hallazgos.append("capability")

    if "seccomp=unconfined" in config["SecurityOpt"]:
        hallazgos.append("filtro")

    if config["Memory"] == 0:
        hallazgos.append("memoria")

    return hallazgos
```

```text
boletin            root
conversor          filtro
etiquetas          root, privilegiado
indice             memoria
medidor            red
panel              socket
reloj              root, capability
respaldo           root, carpeta
```

Si usaste `if` en lugar de `elif`, `panel` da `socket, carpeta`. También vale: el socket está adentro de `/var/run`. Lo que no vale es encadenar los controles de abajo con `elif`: el primero que acierta saltea a los demás.

```text
camaras            no lo puedo evaluar: Devices
cartelera          sin hallazgos
```

`Devices` da un dispositivo de la máquina, y esta comprobación no lo mira. «Sin hallazgos» sería una respuesta sobre algo que no se miró.

**Algo que señala y puede estar bien:** montar `/etc/localtime:ro` para que el contenedor use la hora local. O la copia de `/etc/nginx`, si esa es la tarea. Se escribe el motivo al lado del hallazgo, y no se borra el control.

## 5. Mirarlo de verdad

Los números son de `salidas-docker.txt`: Docker 28.0.4 en una máquina de GitHub, el 27 de diciembre de 2026.

1. No puede cambiar los permisos: «Read-only file system». Y sí crea el contenedor. Son las dos mitades de la misma idea.
2. Con su propia red no la ve, «Connection refused»: `127.0.0.1` es el contenedor mismo. Con `host`, sí.
3. Como root, sí, en su propia red. Con otra cuenta no, aunque la capability figure en `CapAdd`. Igual se saca: la configuración pide un poder que la tarea no usa, y alcanza con que alguien cambie la cuenta para que valga.
4. El privilegiado: 194, contra 15.

En la sección 1, el contenedor con lo justo muestra `CapEff` en ceros, `NoNewPrivs` en 1 y `Seccomp` en 2. El privilegiado, `Seccomp` en 0.

**Qué no muestra.** Por ejemplo, la del socket muestra que se aceptó una orden, y no que un programa de verdad la haya dado. La de la memoria muestra el tope, y no qué pasa al llegar. Y todo eso vale para esa versión de Docker, con su configuración de fábrica.

## 6. El sitio

```text
catalogo-anterior  root, red, capability, memoria
```

**Lo que no señala:** monta `/srv/calafate` entera. No es una carpeta del sistema, así que la comprobación calla. Adentro está `prestamos`, y S2 dice que el sitio no lo usa. Es el hallazgo más grave de todos, y solo se ve con la ficha.

Una configuración posible:

```json
{
  "Name": "catalogo-web",
  "User": "10001:10001",
  "Binds": [
    "/srv/calafate/publicado:/datos:ro"
  ],
  "NetworkMode": "red-sitio",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": [
    "ALL"
  ],
  "SecurityOpt": [
    "no-new-privileges"
  ],
  "ReadonlyRootfs": true,
  "Tmpfs": {
    "/tmp": "size=64m"
  },
  "Memory": 402653184,
  "PidsLimit": 60
}
```

| Campo | Línea |
| --- | --- |
| `User` | S1. También vale `catalogo` |
| `Binds` | S2: solo lo publicado, en solo lectura |
| `NetworkMode` y `CapAdd` | S3: ya no hace falta la red de la máquina ni la capability del puerto 80 |
| `ReadonlyRootfs` y `Tmpfs` | S4 |
| `Memory` y `PidsLimit` | S5. 384 MB es el doble de lo que usó, y un poco más. Otro tope vale si es más de 180 MB y no pasa de 1 GB |
| `CapDrop` y `SecurityOpt` | S6 |

```sh
docker run -d --name catalogo-web --user 10001:10001 -v /srv/calafate/publicado:/datos:ro --network red-sitio --cap-drop ALL --security-opt no-new-privileges --read-only --tmpfs /tmp:size=64m --memory 384m --pids-limit 60 calafate/catalogo:7
```

`-d` lo deja corriendo solo. El orden de las opciones no importa, y la imagen va al final.

**Dos pruebas.** Tiene que andar: pedir la página de un libro, por la red del sitio. Tiene que fallar: desde adentro, crear un archivo en `/datos`, o abrir `prestamos`. Si solo probás que la página abre, la configuración anterior también pasa.

## 7. El agente

| | Contenedor común | Contenedor con lo justo | Máquina virtual chica |
| --- | --- | --- | --- |
| De quién es el kernel | De la máquina | De la máquina | Propio |
| Si el código aprovecha una falla del kernel | Puede salir a la máquina, donde están los préstamos | Igual, con menos formas de llegar | Toma el kernel de adentro. Para salir necesita otra falla, en el hipervisor |
| Si se le monta `prestamos` | Los lee | Los lee, si su cuenta puede | Los lee |
| Si se le da la clave del modelo | La usa y la puede copiar | Igual | Igual |

**La decisión: una máquina virtual chica.** G1 dice que nadie lee el programa, y G2, que cualquiera puede influir en él: es código en el que no se confía. G5 dice qué hay al lado. El costo son dos segundos más por cuenta, unos siete minutos repartidos en el día (G6), y más memoria. Es también lo que recomienda OWASP para código que escriben y corren agentes.

**Qué recibe:** una copia de `libros.json`, en solo lectura. **Qué no:** `prestamos`, la clave ni la red. El programa del agente conserva la clave y corre afuera. Le pasa el código a la máquina virtual y recibe un texto, que tampoco es de confianza: se muestra como dato, y no se ejecuta ni se obedece.

**Qué haría cambiar de opinión:** que el agente deje de escribir código y elija entre cuentas ya escritas y probadas. Ahí un contenedor con lo justo alcanza.

**¿Y si elegiste el contenedor con lo justo?** La decisión se sostiene si escribiste qué aceptás: que una falla del kernel deje los préstamos al alcance de quien mande la pregunta. Con tres segundos por cuenta, el ahorro es poco para ese riesgo. El contenedor común no se sostiene: es el mismo riesgo, con más formas de llegar.

**¿Root adentro?** No hace falta y no conviene. La máquina virtual limita lo que pasa si alguien sale. No reemplaza los otros límites: con otra cuenta, solo lectura y topes, el código que falla hace menos daño adentro también.

## 8. La escuela

**Mañana, la B.** La A parece más segura, porque separa el kernel. Pero lo que decide es qué recibe cada programa. En la A, el código de un estudiante puede escribir en `notas` y cambiar la suya o la de otro, y puede mandar correos en nombre de la escuela. No tiene que romper ninguna separación: se lo dieron.

En la B, el programa recibe los casos de prueba y devuelve texto. **Lo que queda en riesgo:** comparte el kernel con la máquina donde están las notas, así que una falla del kernel las dejaría al alcance. Y puede devolver un texto que no sea un resultado: el programa de la docente tiene que aceptar solo la forma que espera.

**Lo mejor de las dos:** la máquina virtual de la A con lo que recibe la B. Si elegiste eso para mañana, o la A sin la carpeta y sin la clave, también está bien. Lo que no se sostiene es la A como está escrita, con el motivo de que «una máquina virtual es más segura».

**Lo que no cambia ninguna:** el programa puede dar bien los casos de prueba y estar mal hecho.
