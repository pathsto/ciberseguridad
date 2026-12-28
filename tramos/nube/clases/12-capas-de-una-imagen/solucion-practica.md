# Solución: abrir, encontrar y rehacer

Tus palabras y tu programa pueden ser otros. Lo que se compara es de qué capa sale cada archivo, dónde está la clave y qué se puede afirmar con cada digest. Las salidas son de este laboratorio, con el programa de abajo.

## 1. Las dos páginas

1. **Capas.** Si la ruta ya existía y no son dos carpetas, se saca la anterior y se crea de nuevo con lo que trae la capa. Una marca actúa solo sobre las capas de abajo: «Whiteout files MUST only apply to resources in lower/parent layers». La marca opaca se aplica primero, esté donde esté en el tar.
2. **Digests.** El digest tiene que llegar por un medio seguro: «If the _digest_ can be communicated in a secure manner». Antes de calcularlo conviene comprobar el tamaño.

## 2. Abrir la imagen

La segunda capa trae dos carpetas y tres archivos: `catalogo.clave`, `config.ini` y `servidor.py`. Las cuatro:

```text
capa 1
    etc/version-base
    srv/app/config.ini
    srv/app/ejemplos/dos.txt
    srv/app/ejemplos/uno.txt
    srv/app/ejemplos-es.txt
    srv/app/leeme.txt
    usr/bin/bajar-catalogo
capa 2
    srv/app/catalogo.clave
    srv/app/config.ini
    srv/app/servidor.py
capa 3
    srv/app/.wh.catalogo.clave
    srv/app/.wh.ejemplos
    srv/app/.wh.leeme.txt
    srv/app/indice.json
capa 4
    srv/app/leeme.txt
```

Al final se ven siete archivos:

```text
capa 1   etc/version-base
capa 2   srv/app/config.ini
capa 1   srv/app/ejemplos-es.txt
capa 3   srv/app/indice.json
capa 4   srv/app/leeme.txt
capa 2   srv/app/servidor.py
capa 1   usr/bin/bajar-catalogo
```

**Donde más se falla:**

- **`ejemplos-es.txt` se ve.** La marca `.wh.ejemplos` nombra la carpeta `ejemplos`, y no lo que empieza igual.
- **`leeme.txt` se ve, y sale de la capa 4.** La 3 borró el de la base y la 4 trajo otro.
- **`config.ini` sale de la capa 2.** El de la 1 quedó abajo.

**Lo de Nahuel.** Tiene razón en que un contenedor lanzado con esta imagen no muestra la clave. No la tiene en que la imagen no la trae: está entera en la capa 2, y la lee cualquiera que tenga la imagen.

## 3. El programa

El hueco 1:

```python
    return "sha256:" + hashlib.sha256(datos).hexdigest()
```

El hueco 2:

```python
    borrado = carpeta + nombre[len(MARCA):]
    for ruta in list(vista):
        if nombre == OPACA:
            sale = ruta.startswith(carpeta)
        else:
            sale = ruta == borrado or ruta.startswith(borrado + "/")
        if sale:
            del vista[ruta]
```

El hueco 3:

```python
        for ruta in capa:
            if es_marca(ruta):
                tapar(vista, ruta)
        for ruta in capa:
            if not es_marca(ruta):
                vista[ruta] = numero
```

El hueco 4:

```python
        for ruta, contenido in capa.items():
            if texto in contenido:
                hallados.append((numero, ruta))
```

```text
Tu programa (huecos 1 a 4)
bien   los 25 casos dan lo que tienen que dar
```

**Los errores más comunes.** En el 2, comparar solo el comienzo del nombre, o borrar el archivo y olvidarse de lo que hay adentro de una carpeta. En el 3, hacer todo en una sola pasada: si la marca viene después en el tar, borra lo que trajo su propia capa. En el 4, buscar en lo que se ve al final: ahí la clave no aparece.

```text
en la capa 2: srv/app/catalogo.clave
```

**Sin la barra** desaparece `srv/app/ejemplos-es.txt`.

## 4. Una letra

En `calafate`, las seis piezas dan igual. En `alterada`, una sola no:

```text
capa 3          dice sha256:b5cc4fec4e9d…  da sha256:aa58b9ad7d99…  DISTINTO
```

En `rehecha` dan todas igual. Los digests se volvieron a escribir, y cada pieza coincide con la que la nombra.

```text
index.json: catalogo-web:2027-05
  manifiesto      sha256:b21a830bd7f06468a9ea250c7edc6bf7737cb8d9f4a1159c77647bb141de6580  1027 bytes
    configuracion   sha256:768dd3b1b2ce2da300a429ca385c18d730c7fe17ecddebf1240ab7afb2131c0f  1024 bytes
    capa 1          sha256:496acb4688782cf4c4f1773b8240e4cffd05fe1ed5b7f7cd318aa9379786ad0d  11264 bytes
    capa 2          sha256:b2ecb69a85d3f825f3f3c432b9a5e0011418f621e765aac318fdc70a06c07e0d  5120 bytes
    capa 3          sha256:b5cc4fec4e9def02c7db40433113656a887377eddfd03d5e72da621e739a2000  4608 bytes
    capa 4          sha256:78fc3417caa2b8be90faf529561691198fdbc98971f39da2826b05f577f15efb  3072 bytes
```

- **Qué cambió entre `calafate` y `rehecha`:** la capa 3, la configuración y el manifiesto. Las capas 1, 2 y 4 son las mismas. La configuración cambió porque en `rootfs` guarda la lista de hashes de las capas. El manifiesto cambió porque nombra a las dos.
- **Cómo se entera la otra biblioteca.** La etiqueta dice lo mismo, y los digests de adentro coinciden. Lo único que la delata es el digest del manifiesto, comparado con el que publicó Calafate. Lo tiene que recibir por otro lado: anotado antes o pedido a la Red, y no leído de la misma carpeta que está comprobando.
- **Qué promete cada nombre.** `catalogo-web:2027-05` promete lo que hoy tenga esa etiqueta. El digest promete ese contenido. Ninguno de los dos promete que esté bien: `calafate` tiene digests perfectos y una clave adentro.

## 5. Tres recetas y una imagen nueva

| Receta | En una capa | En la configuración | Por qué |
| --- | --- | --- | --- |
| `uno` | sí | no | `COPY` cierra la capa 2 con la clave. El `rm` agrega una marca en la 4 |
| `dos` | no | sí | El valor de `ARG` queda en la historia: en su renglón y en el del `RUN` que lo usa |
| `tres` | no | no | La clave está montada solo durante ese `RUN`, y el programa no la guarda |

```text
en la configuración: history[1].created_by
en la configuración: history[3].created_by
```

**La imagen corregida.** Un Dockerfile que sirve:

```dockerfile
FROM base-catalogo:1
COPY servidor.py config.ini leeme.txt /srv/app/
RUN --mount=type=secret,id=clave bajar-catalogo --clave-en /run/secrets/clave && rm -r /srv/app/ejemplos
CMD ["python3", "/srv/app/servidor.py"]
```

```text
La imagen corregida
bien   la clave no está en ninguna capa ni en la configuración
bien   el sitio está entero: sus tres archivos, el índice y el CMD
```

**También valen:** montar la clave como variable, con `env=CLAVE`; montarla en otra ruta, con `target=`; dejar la carpeta `ejemplos/` de la base; o conservar el orden de Nahuel sin copiar la clave. Copiarla del montaje a un archivo y borrarlo en el **mismo** `RUN` tampoco la deja en una capa, porque la capa se cierra al final del paso. Es más fácil equivocarse así, y no hace falta.

**Las que no:** agregar un `RUN rm` al final, o pasar de `ARG` a `ENV`. La primera suma otra marca. La segunda deja la clave en dos partes de la configuración.

**La etiqueta y el digest.** Las dos imágenes dicen `catalogo-web:2027-05`. El manifiesto de `calafate` es `sha256:b21a830b…`, y el de la corregida, otro. El tuyo puede ser distinto del nuestro si escribiste otro Dockerfile. Quien pida la etiqueta va a recibir la nueva cuando se publique; quien ya bajó la vieja la sigue teniendo.

**La nota para Celia.** Por ejemplo: «La imagen del catálogo publicada el 3 de mayo trae la clave del servidor en su segunda capa. Quien la bajó la puede leer, aunque el sitio no la muestre. Primero cortamos esa clave: el sitio sigue andando y solo se demora el próximo índice. Después creamos otra, publicamos la imagen corregida, avisamos a las bibliotecas y borramos la vieja del lugar de descarga. No sabemos si alguien la leyó; vamos a revisar en el servidor quién usó la clave desde el 3 de mayo».

Acá retirarla va primero porque cortarla no frena nada urgente. Si la nota empieza por publicar la imagen nueva, falta lo principal: la clave vieja sigue sirviendo.

## 6. El faro

| Archivo | Se ve | Capa | Clave en | Por qué |
| --- | --- | --- | --- | --- |
| `etc/version-base` | sí | 1 | ninguna | |
| `opt/turnos/app.py` | sí | 4 | ninguna | La 4 reemplaza al de la 2 |
| `opt/turnos/correo.conf` | sí | 3 | **2** | La 3 trae uno sin clave. El de la 2 la tiene |
| `opt/turnos/ejemplo.env` | no | | ninguna | Dice `poner-la-clave-aca`: es para completar |
| `opt/turnos/plantillas/aviso.html` | no | | ninguna | La marca opaca de la 3 |
| `opt/turnos/plantillas/entrada.html` | sí | 3 | ninguna | Viene en la misma capa que la marca opaca |
| `opt/turnos/plantillas/grupo.html` | no | | ninguna | También la marca opaca |
| `opt/turnos/plantillas/visita.html` | no | | ninguna | También la marca opaca |
| Configuración | | | no | `CLAVE_CORREO_EN` dice dónde buscarla, no cuál es |

Acá nadie borró la clave: la **reemplazaron**. No hay una marca que llame la atención, y el archivo que se ve está bien. Lo que preocupa por el nombre, `ejemplo.env` y `CLAVE_CORREO_EN`, no es una clave.

**Qué contestar.** Así no se comparte: la capa 2 trae la clave del correo. Hay que armar la imagen de nuevo, con el `correo.conf` que no la tiene desde el primer `COPY`, y volver a buscar en las capas y en la configuración. Como la imagen no salió de la oficina, retirar la clave no es tan urgente como en Calafate. Conviene cambiarla igual si la abrió alguien que no tenía que tenerla. Si dijiste que la cambiarías de todos modos, por las dudas, también vale.
