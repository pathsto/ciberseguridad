# Una regla ruidosa

Caso ficticio. En una fábrica de caleidoscopios, la regla 1000013 avisa cada vez que un pedido HTTP sin cifrar al servidor `pedidos` lleva el texto `admin` en la ruta. Acá están sus avisos de dos semanas, ya etiquetados, y un programa que les aplica un cambio y cuenta qué queda. Todo son archivos de texto con datos inventados: el programa no mira ninguna red ni usa Suricata.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/semana-1.csv` | Los avisos del 9 al 13 de noviembre de 2026 |
| `datos/semana-1-problemas.csv` | Los problemas de esa semana, también los que no tuvieron aviso |
| `datos/permitido.txt` | Quién puede pedir la administración, y cuándo |
| `datos/semana-2.csv` y `datos/semana-2-problemas.csv` | La semana siguiente. Abrilos recién en la parte 5 |
| `cambios/` | Los cuatro cambios que se comparan |
| `contar.py` | El programa que aplica un cambio y cuenta |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `revisar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                                                     # arma trabajo/; no pisa una que ya esté
python3 contar.py ver datos/semana-1.csv                             # un aviso por renglón
python3 contar.py aplicar cambios/a-precisa.txt datos/semana-1.csv   # los tres números, antes y después
bash check.sh ronda                                                  # revisa trabajo/respuestas.txt
bash check.sh cambio                                                 # revisa trabajo/cambio.txt
```

`bash preparar.sh 5` arma siempre la misma ronda, la de las salidas guardadas. `check.sh` sin nada más revisa las dos cosas.

## Cómo se escribe un cambio

```text
# Lo que sigue a un numeral es un comentario
cambio: ruta empieza /admin/
cambio: ruta contiene /admin/
cambio: excepto respaldos
cambio: excepto respaldos ruta /admin/respaldo
cambio: excepto gestion desde 11:00 hasta 20:00
cambio: limite 1 cada 60
cambio: apagar
```

- `ruta`: el aviso queda solo si la ruta empieza con ese texto, o si lo contiene.
- `excepto EQUIPO`: calla a ese equipo. Con `ruta`, solo si la ruta es exactamente esa. Con `desde` y `hasta`, solo en ese horario, en UTC; la hora de `hasta` queda afuera. Se pueden combinar. El equipo va por nombre o por dirección.
- `limite 1 cada N`: después de un aviso, calla a ese equipo hasta que pasen N minutos. A los N justos ya puede avisar.
- `apagar`: no avisa nunca.

Podés poner varios renglones. El orden no importa: siempre se aplica primero `ruta`, después `excepto` y al final `limite`. Es la manera de contar de este laboratorio; un IDS de verdad puede hacerlo distinto, y hay que mirar su manual.

## Qué revisa y qué no

`check.sh ronda` rehace la cuenta con los avisos de tu ronda. `check.sh cambio` pide que, en cada una de las dos semanas, queden 12 avisos o menos y que no se pierda ningún problema que la regla ya veía. También compara tus números de la semana 1 y mira que la fecha esté entre el 24 de noviembre de 2026 y el 23 de mayo de 2027.

No sabe si el motivo es bueno, si el alcance es el más chico posible ni si hay problemas que nadie encontró.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una ronda en trabajo»:** ahí están tus respuestas. Si querés empezar de nuevo, cambiale el nombre a esa carpeta.
- **«no entiendo…»:** compará ese renglón con las formas de arriba. El mensaje dice el archivo y la línea.
- **«FALTA»:** ese renglón está vacío o no tiene los tres números.
- **«REVISAR B: perdidos»:** contá otra vez qué problemas de la lista se quedaron sin ningún aviso, incluidos los que ya no tenían.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba cambios que sirven y cambios que no, y rehace la cuenta de trescientas rondas de otra manera. No corre Suricata.
