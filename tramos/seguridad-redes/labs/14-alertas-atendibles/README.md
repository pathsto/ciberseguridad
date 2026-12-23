# Una cola de ocho avisos y dos fichas

Caso ficticio. Un taller que construye y repara órganos de tubos tiene ocho avisos y veinte minutos. Se practica a decidir cuáles van primero, a escribir dos fichas que otra persona pueda seguir y a no obedecer un texto que llegó adentro de un aviso. Los programas leen archivos: ninguno captura tráfico ni usa la red.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `mirar.py` | `cola` lista los avisos, `aviso` muestra uno, `buscar` encuentra los registros que nombran algo y `recorrer` muestra una ficha con lo que cita. |
| `datos/avisos.jsonl` | Los ocho avisos, un objeto JSON por renglón. |
| `datos/*.csv` | Flujos, consultas, préstamos, pedidos web, archivos, equipos, calendario, pasos y contactos. |
| `datos/resumen-agente.txt` | Lo que escribió el agente a las 15:00. |
| `preparar.sh` | Crea `trabajo/`, con el archivo para la cola y dos fichas vacías. |
| `check.sh` | Revisa lo que escribiste y dice qué mirar. |

Los que terminan en `.en` son los mismos datos con los textos en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase y traen las respuestas: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 mirar.py cola
python3 mirar.py aviso A7
python3 mirar.py buscar 10.7.2.20
nano trabajo/respuestas.txt
bash check.sh cola
nano trabajo/ficha-1.txt
bash check.sh fichas
python3 mirar.py recorrer 1
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `buscar` acepta una dirección, un nombre o un identificador. `bash check.sh`, sin nada más, revisa las dos partes. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

En las fichas, el texto va después de los dos puntos y puede seguir en los renglones de abajo. Los registros se citan uno por uno o como rango: `R03-R05`.

## Qué revisa y qué no

`check.sh cola` acepta que un aviso que se podía cerrar quede en espera, y lo avisa. `check.sh fichas` mira que no falten partes, que los identificadores existan, que el dueño sea el de la lista, que algún renglón muestre lo observado y que el primer paso se pueda deshacer y tenga que ver con el aviso. No entiende lo que escribiste: una ficha confusa puede pasar. Eso lo comprobás vos al recorrerla.

## Si algo falla

- **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No encuentro trabajo/respuestas.txt»**: falta `bash preparar.sh`.
- **«Ya existe trabajo»**: `preparar.sh` no pisa lo que escribiste. Cambiale el nombre a esa carpeta.
- **«falta la decisión»**: el renglón tiene que quedar como `A0 espera`, sin `#` adelante.
- **«lo que citaste existe, pero no explica este aviso»**: compará equipo, puerto, día y hora del registro con los del aviso.
- **«no empieza con un identificador de pasos.csv»**: el primer paso empieza con uno, como `P00`, y después va el motivo.
- **«no existe en datos/»**: hay un identificador mal copiado o un rango que se pasa del último.

## Mantenimiento

`bash probar.sh` corre en unos segundos, en una carpeta temporal. Comprueba que cada aviso tenga su flujo y su pedido web, que las dos versiones de los textos tengan los mismos identificadores, que el verificador acepte más de veinte formas válidas y rechace más de treinta que no lo son, y que los archivos publicados en la clase sean los que salen.

Los datos son inventados. `avisos.jsonl` usa los campos que documenta Suricata 7.0.10 para `eve.json`, pero **no salió de correr Suricata**, y las reglas no existen. Las direcciones de internet son de los bloques para documentación. En `revisar.py`, las respuestas van como huellas para no leerlas sin querer.
