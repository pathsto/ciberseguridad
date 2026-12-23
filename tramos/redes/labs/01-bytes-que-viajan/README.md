# Marcar los límites de una trama

Un programa arma cuatro tramas y vos decís dónde termina cada parte. No hace falta red, ni cuentas, ni permisos especiales: el programa solo escribe archivos. No captura tráfico y no abre conexiones.

Hace falta Bash y Python 3.8 o posterior, en Linux o macOS. Sirve la máquina virtual de Arquitectura. `tcpdump` es opcional.

## Una ronda

Desde esta carpeta:

```sh
bash preparar.sh
```

Queda una carpeta `trabajo/` con tres archivos:

- `tramas.txt`: los bytes de cada trama, con la forma de `tcpdump -xx`.
- `captura.pcap`: las mismas tramas en un archivo de captura.
- `respuestas.txt`: una fila por trama, para completar con números de bytes en decimal.

Las columnas de `respuestas.txt` son `ethernet`, `ip`, `transporte`, `datos`, `relleno` y `datos_desde`. Las cinco primeras son medidas y tienen que sumar el largo de la trama. La última es la posición del primer byte de datos, contando desde 0. Si una trama no lleva datos, van `0` y `-`.

```sh
bash check.sh
```

Dice qué medida no coincide, sin decir cuál es la correcta. Compara solo los números: la razón de cada límite la revisás vos con la solución de la práctica.

Para otra ronda, cambiale el nombre a `trabajo/` y corré `bash preparar.sh` otra vez. Con un número, `bash preparar.sh 1` arma siempre la misma.

No abras `tramas.py` antes de terminar: adentro está la cuenta que hace el verificador.

## La captura de la clase

`clase/` guarda las nueve tramas que se ven en las lecturas, la práctica y el error plantado. Las armó `tramas.py`: no se capturaron en una red. Las direcciones están reservadas para ejemplos ([registro de IANA](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml) y [RFC 9542](https://www.rfc-editor.org/rfc/rfc9542.html), §2.1.4). Las longitudes y los checksums están calculados. Si tenés `tcpdump`, podés leerlas sin permisos especiales:

```sh
tcpdump -nn -t -e -v -r clase/captura.pcap
```

## Para quien mantiene la clase

`bash probar.sh` contrasta las medidas de 500 rondas con las que salen de leer los bytes, comprueba los checksums, resuelve una ronda y verifica que el relleno contado como datos se rechace. Si hay `tcpdump`, compara también los bytes que muestra. Trabaja en una carpeta temporal.
