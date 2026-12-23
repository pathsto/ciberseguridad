# Tres comprobaciones con Python

Tres programas cortos para la práctica de la clase 1. No usan red, cuentas ni permisos especiales, y no hay que instalar ninguna biblioteca. Los datos son inventados.

Hace falta Python 3.8 o posterior, en Linux, macOS o Windows. En Windows, donde dice `python3` escribí `py`.

| Archivo | Qué hace |
| --- | --- |
| `codificar.py` | Pasa un texto a Base64 y lo recupera. Está completo |
| `huella.py` | Compara un peso con su hash. Falta una línea |
| `marca.py` | Acepta o rechaza un turno con un MAC. Falta una línea adentro de `marca` y otra al final |
| `revisar.py` | Prueba tu `huella.py` y tu `marca.py` con textos al azar |

La práctica muestra los tres primeros para que los crees en tu carpeta. Si preferís, copialos de acá. Guardá `revisar.py` en la misma carpeta y corré:

```sh
python3 revisar.py
```

Dice qué funciona y qué falta. No mira tu tabla de pedidos, tus predicciones ni la quinta línea de `marca.py`: eso lo comparás vos con la solución de la práctica. Con Bash también podés usar `bash check.sh ruta/a/tu/carpeta`, que copia ahí `revisar.py` y lo corre.

## Si algo falla

- *can't open file*: la terminal está en otra carpeta. Mirá con `pwd` y `ls`.
- «Hay un archivo tuyo llamado `hmac.py`»: cambiale el nombre. Python encuentra el tuyo en lugar del módulo.
- «no termina»: tu programa tiene un error. Correlo solo, por ejemplo `python3 marca.py`, y leé el último renglón.

## Para quien mantiene la clase

`bash probar.sh` comprueba que la práctica muestre estos mismos programas, en español y en inglés. Después los completa, compara las salidas con las de la solución y verifica que `revisar.py` rechace los errores comunes. Trabaja en una carpeta temporal.
