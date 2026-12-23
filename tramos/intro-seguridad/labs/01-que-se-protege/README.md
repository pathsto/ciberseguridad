# Taller de bicicletas: investigar una carpeta

**Necesitás Linux o macOS, con o sin Docker.**

**Simulación ficticia local.** Todos los registros son de prueba. Las tres CBU del generador son ficticias, con ambos verificadores inválidos; no las uses para operar. [BCRA, Comunicación A 8303](https://www.bcra.gob.ar/archivos/Pdfs/comytexord/A8303.pdf): consultá la estructura en la sección 1.

## Preparación

Desde una terminal con Git, si todavía no tenés el material:

```sh
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad
```

Desde la raíz del material:

```sh
cd tramos/intro-seguridad/labs/01-que-se-protege
```

Usá una carpeta de trabajo nueva. Si ya hiciste un intento, mové primero `trabajo/` fuera del repositorio para conservar tus respuestas. El generador no reemplaza un caso existente. Sortea los incidentes de nuevo; puede haber coincidencias.

### Con Docker desde Linux o macOS

Necesitás Docker en funcionamiento. Reservá conexión para descargar el material y construir la imagen (base y paquetes); el ejercicio corre después sin red externa. Usá una ubicación local que conserve los permisos Unix.

```sh
mkdir -p trabajo
docker build -t taller-cia .
docker run --rm -it --network none --user "$(id -u):$(id -g)" -v "$PWD/trabajo:/taller/trabajo" taller-cia
```

Si usás [Docker rootless](https://docs.docker.com/engine/security/rootless/uid-gid-mapping/) o [Podman sin root](https://docs.podman.io/en/latest/markdown/podman-run.1.html) con el mapeo predeterminado en Linux, omití `--user "$(id -u):$(id -g)"` al ejecutar la imagen. En ese caso, el usuario 0 del contenedor corresponde a tu usuario en la máquina. Pasar los identificadores de la máquina puede provocar `Permission denied` al escribir en `trabajo/`.

Seguí en la terminal del contenedor. Para consultar los manuales enlazados, usá el navegador de tu computadora. [Docker, driver none](https://docs.docker.com/engine/network/drivers/none/) (controlador de red): verificá qué conexión interna queda.

### Sin Docker

Desde la carpeta del laboratorio usá Bash, tar, gzip, awk, sed y sha256sum (o `shasum -a 256` en macOS). No necesitás cambiar permisos ni usar privilegios de administración.

## Investigar

Escribí vos cada comando. Antes de mirar cada salida, anotá qué esperás encontrar; después compará y explicá las diferencias. Para cada hallazgo guardá archivo, comando, salida relevante, qué demuestra y qué **no** demuestra.

```sh
bash preparar.sh
cd trabajo/archivos
pwd
ls -l
ls -l copias
```

Antes de avanzar, predecí qué mostraría `pwd` si entraras en `copias`. Probalo con `cd copias`, comprobá la ruta con `pwd` y regresá con `cd ..`.

> **Fuente:** adaptación de [The Unix Shell: Navigating Files and Directories](https://swcarpentry.github.io/shell-novice/02-filedir.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y reducción del recorrido a dos carpetas del taller; material educativo © [The Carpentries](https://carpentries.org/).

Cada archivo CSV del taller es una tabla guardada como texto: cada línea es una fila y las comas separan las columnas.

Un hash (huella) SHA-256 es un valor calculado a partir del contenido de un archivo. Si cambia el hash, el contenido no coincide con el de referencia. Al cierre se guardaron los hashes en `SHA256SUMS` y copias en `copias/`. Para este ejercicio confiá en la lista de hashes. Nadie autorizó cambios posteriores.

1. **Cambio.** Ejecutá `cat SHA256SUMS` para ver la lista. Buscá la opción de [sha256sum](https://man7.org/linux/man-pages/man1/sha256sum.1.html) para comprobar una lista. Si usás `shasum -a 256`, agregá la misma opción. Registrá el nombre que no coincide.
2. **Exposición.** Los tres CSV son internos. Solo su dueño debería poder leerlos y escribirlos (`-rw-------`). Buscá lectura también para grupo y otros (`-rw-r--r--`). El horario es público. Considerá los primeros diez caracteres, no los sufijos. [chmod](https://man7.org/linux/man-pages/man1/chmod.1.html): contrastá los permisos. Evaluamos el modo del archivo, no si alguien pudo atravesar el directorio ni si lo leyó.
3. **Recuperación.** Probá `tar -tzf copias/costos.tar.gz` y repetí con cada copia por separado. [tar](https://man7.org/linux/man-pages/man1/tar.1.html): consultá cómo listar el contenido. Registrá el error de lectura de una copia. Si la copia del CSV modificado es legible, buscá en ese manual cómo combinar la operación de extraer (`--extract`) con `--to-stdout` para ver el contenido en la terminal. Comparalo con `cat nombre.csv`, usando el nombre real. No sobrescribas el original. Listar otra copia sin errores no garantiza una restauración completa.

Si los tres CSV muestran permisos idénticos, frená y revisá el sistema de archivos. No cambies los permisos para forzar el resultado.

## Comprobar

En tu computadora, abrí `trabajo/respuestas.txt` con un editor de texto, sin cambiar los rótulos. Después de `integridad=` y `exposicion=` escribí un nombre con extensión `.csv` en cada línea (pueden coincidir); después de `copia=`, un nombre terminado en `.tar.gz`. Guardá. **Antes de correr `check.sh`**, escribí si esperás que acepte el conjunto y qué evidencia sostiene cada nombre. Desde `trabajo/archivos`:

```sh
cd ../..
bash check.sh
```

Compará el mensaje con tu predicción. Si difiere, explicá qué revisarías antes de volver a probar. El verificador compara nombres, no evalúa tu razonamiento. Si usaste Docker, salí con `exit`. Los resultados quedan en `trabajo/`. Para mantenimiento, `bash probar.sh` prueba un intento temporal independiente.
