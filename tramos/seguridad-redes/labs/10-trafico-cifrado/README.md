# Qué se puede afirmar de cuatro conexiones cifradas

Caso ficticio. Un taller repara acordeones y guarda registros de lo que pasa por su red: flujos, consultas de nombres, el comienzo de TLS, los pedidos al proxy y lo que anota un programa de copias. El contenido va cifrado. Con esas líneas se practica a decir qué está probado, qué es una pista y qué no se sabe. Todo es inventado: ningún registro salió de una red, y los programas solo leen archivos. No capturan, no descifran y no abren conexiones.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/` | Los registros de las cuatro conexiones de la práctica, en CSV, y `equipos.txt`, con la dirección de cada equipo |
| `registros.py` | `mostrar` escribe un registro como tabla y `buscar` trae las líneas que tienen un dato |
| `preparar.sh` | Crea `trabajo/`, con la hoja de respuestas y una ronda nueva |
| `check.sh` | Revisa lo que escribiste y dice qué afirmación mirar |

`rondas.py` arma las rondas y `revisar.py` las corrige: abrilos después de la parte 4. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 registros.py mostrar datos/tls.csv
python3 registros.py buscar datos 10.12.1.22
nano trabajo/respuestas.txt
bash check.sh doce
python3 registros.py mostrar trabajo/ronda/flujos.csv
bash check.sh ronda
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 3` arma siempre la ronda 3. Para empezar otra, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las dos partes.

`buscar` compara datos enteros: `10.12.1.9` no trae `10.12.1.90`.

## Cómo se escribe una respuesta

```text
número | categoría | líneas | qué dato falta
```

- La categoría es `probada`, `compatible` o `sin evidencia`. También se aceptan en inglés: `proven`, `compatible` y `without evidence`.
- Las líneas van con su `id`, separadas por espacios o comas. Alcanza con una que lo muestre. Podés sumar otras de la misma conexión.
- En las probadas, el dato que falta queda vacío. En las otras dos, escribilo.

## Qué revisa y qué no

`check.sh` revisa la categoría, que alguna línea alcance y que ninguna sea de otra conexión. **No juzga el dato que falta:** solo mira que haya algo escrito. Compará ese con la solución de la práctica.

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No entiendo este renglón»**: faltan las barras `|` o el número.
- **«revisá la categoría»**: volvé a las dos preguntas de la primera lectura.
- **«esa línea no alcanza»**: es de la conexión correcta y habla de otra cosa. Buscá la que tenga lo que dice la frase.
- **«es de otra conexión»**: compará direcciones, puertos y hora.
- **«no hay ningún registro»**: el `id` no existe. Los de la ronda empiezan en 101.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto: comprueba que los registros sean coherentes entre sí, prueba respuestas buenas y malas, resuelve 41 rondas leyendo solo sus archivos y revisa que las tablas y la solución publicadas en la clase sean las del laboratorio.

Los registros se escribieron para la clase. `tls.csv` usa algunos nombres de campo de `ssl.log`, de Zeek, y no lo escribió Zeek. `proxy.csv` y `equipo.csv` tienen un formato propio. Los nombres terminan en `.example` y las direcciones de internet son de los bloques reservados para documentación.
