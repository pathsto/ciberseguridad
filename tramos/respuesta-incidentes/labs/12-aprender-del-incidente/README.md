# Aprender del incidente y dejar listo el próximo

Caso ficticio. En la Radio Comunitaria Totoral, un agente conectó una aplicación ajena a la tienda, y la carpeta preparada para un incidente no sirvió. Acá están la línea de tiempo resuelta y la carpeta. Se calculan las esperas, se pasan ocho propuestas por la línea y se eligen tres cambios, cada uno con una prueba que se corre antes y después.

Hace falta Python 3.9 o posterior y un editor de texto. **No hace falta** instalar nada, ser root ni tener cuentas. No usa la red. Ningún agente corre: todo son textos.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `preparar.py` | Crea `trabajo/`, con el expediente, la carpeta y los archivos para completar. |
| `revisar.py` | Rehace las cuentas y corre las pruebas. |
| `comun.py` | Cómo se lee cada archivo y cómo se corre una prueba. |
| `textos/` | El expediente y la carpeta como estaban, en español y en inglés (`.en`). |
| `solucion/` | Todo resuelto, en los dos idiomas. **Miralo después de probar.** |

`probar.py` y `probar.sh` son para quien mantiene la clase.

Dentro de `trabajo/`:

| Archivo | Para qué |
| --- | --- |
| `expediente/` | Se lee y no se cambia: la línea de tiempo, los carteles, las propuestas, los teléfonos y las situaciones. |
| `carpeta/` | La carpeta de la radio. Se corrige en la parte 6. |
| `informe.txt` | Tiempos, momentos, situaciones y lo que no se sabe. |
| `fallas.csv`, `pasadas.csv`, `cambios.csv` | Las cuatro fallas, las ocho propuestas y tus tres cambios. |
| `bitacora.csv` | Las decisiones y lo que queda abierto. |

## Usarlo

```sh
python3 preparar.py
python3 revisar.py tiempos
python3 revisar.py momentos
python3 revisar.py fallas
python3 revisar.py propuestas
python3 revisar.py cambios
python3 revisar.py carpeta
python3 revisar.py situaciones
python3 revisar.py cierre
python3 revisar.py
```

Con `python3 preparar.py en`, los textos y los mensajes salen en inglés. Con Bash también sirven `bash preparar.sh` y `bash check.sh`.

## Cómo se escribe una prueba

`archivo | fila | columna | condición`. El archivo es uno de `carpeta/`. La fila es lo que dice su primera columna.

| Condición | Pasa si la celda… |
| --- | --- |
| `>= 90`, `<= 5` | tiene un número que cumple eso |
| `= texto` | dice exactamente eso |
| `tiene texto` | contiene eso |
| `no tiene texto` | no está vacía y no contiene eso |
| `tiene algo` | no está vacía |

No importan las mayúsculas ni los acentos. Una fila que no existe hace fallar la prueba. Un archivo o una columna que no existen son un error de la prueba, y el programa lo dice.

## Qué revisa `revisar.py`, y qué no

- **`cambios`** corre tus pruebas sobre `textos/carpeta/`, la de antes. **`carpeta`** corre las mismas sobre la tuya, y además busca las cuatro fallas.
- **`propuestas`** acepta el primer renglón que cambia. Si pusiste uno de más adelante que también cambia, te lo pregunta y no lo cuenta como error.
- **`situaciones`** calcula las respuestas con tu carpeta: no hay un nombre fijo.
- **No lee si tus frases son justas** ni si una propuesta tuya vale la pena. Eso lo comparás con la solución.
- **Solo lee papeles.** Que la carpeta diga algo no muestra que un teléfono atienda ni que un registro se guarde.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar.

## Si algo falla

- **«Ya existe trabajo/»**: para empezar otra vez, cambiale el nombre a esa carpeta.
- **«se supo recién el…»**: ese renglón pasó antes de la decisión y se supo después. Mirá la columna `hora_se_supo`.
- **«la prueba ya pasa con la carpeta de antes»**: no muestra ningún cambio. Preguntá por algo que hoy no esté.
- **«no tiene la columna»** o **«no entiendo la condición»**: la prueba está mal escrita. Mirá la tabla de arriba.
- **«la prueba sigue fallando»**: te dice qué encontró en tu carpeta. Corregí la carpeta, no la prueba.
- **«un número no es de los de telefonos.txt»**: copiaste mal un teléfono o es de otra persona.
- **«con tu carpeta, Omar no encuentra a nadie»**: esa decisión no tiene reemplazo, o falta la fila.
- **Un renglón tiene más columnas de las que van**: hay una coma suelta en un texto. Ponelo entre comillas dobles.
- **«no está guardado en UTF-8»**: suele pasar al guardar desde una planilla. Volvé a guardarlo con un editor de texto.

Al terminar podés borrar `trabajo/`.

## Mantenimiento

`bash probar.sh` corre con un usuario común, sin `sudo`, en menos de un minuto. Compara lo que publica la clase con los archivos y las salidas reales, prueba entregas válidas distintas en los dos idiomas y rechaza las que tienen errores previsibles. No se probó en Windows.
