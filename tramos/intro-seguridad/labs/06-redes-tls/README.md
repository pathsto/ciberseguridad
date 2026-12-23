# Mesa de rotulación · práctica local

Usá solo una copia personal en un entorno **sin red**, como usuario común. Para ejecución nativa necesitás shell POSIX, Python 3.9 o superior con TLS 1.3 y el comando openssl de OpenSSL 3. Wireshark es opcional. Si no podés garantizar el aislamiento, usá la ronda en papel de la práctica. No instales drivers (controladores) ni inicies una captura.

## Con Docker

Preparación previa, fuera de la práctica: desde una copia limpia de esta carpeta, `docker build -t mesa-06 .` obtiene la imagen y las dependencias, para lo que puede necesitar red. No incluye Wireshark. Con la imagen ya disponible, desconectá el equipo y, como usuario común, ejecutá:

```sh
mkdir trabajo
docker run --rm -it --pull=never --network none --user "$(id -u):$(id -g)" \
  -v "$PWD/trabajo:/mesa/trabajo" mesa-06
```

Ejecutá los comandos de la ronda dentro del contenedor. Abrí y editá los archivos desde la carpeta `trabajo` del equipo. Para cerrar la sesión usá `exit`.

## Ronda local

1. Anotá las predicciones de la práctica. Desde esta carpeta, sin trabajo previo, ejecutá `sh preparar.sh`. Cada ronda varía los puertos y el orden. No reemplaza una ronda existente.
2. Abrí únicamente `trabajo/mesa.pcap` como archivo, con la resolución de nombres desactivada, o leé `trabajo/mesa.txt`. La tabla muestra el mismo payload sin cabeceras. Para comprobar el filtro de pantalla usá `tcp.len > 4` y luego limpialo.
3. Después de predecir la recepción, cruzá con `trabajo/extremos.txt` por puerto de origen. Completá `trabajo/respuestas.txt` según la práctica. Anotá qué esperás y ejecutá `sh check.sh`. El control compara hashes (huellas) de archivos y respuestas, no demuestra autoría ni califica el razonamiento.
4. Cerrá el visor y descartá la copia local con su carpeta de trabajo al terminar. Para otra ronda usá una copia limpia.

La simulación no abre sockets. Usa dos extremos TLS en memoria, un certificado efímero validado solo por el cliente de prueba para mesa.invalid y ningún dato personal. El material temporal de prueba se retira tras configurar los extremos. No se exportan claves de sesión. El PCAP incluye una muestra por envío con cabeceras IPv4/TCP sintéticas de 40 bytes, sin establecimiento ni cierre de conexión. No representa segmentación ni tiempos reales. No hay que forzar un decodificador.

Mantenimiento: `sh probar.sh` en el mismo aislamiento, sin privilegios. En directorios temporales cruza el PCAP con la tabla y el registro de recepción, resuelve dos rondas y comprueba rechazos. No edites las muestras para resolver la práctica.
