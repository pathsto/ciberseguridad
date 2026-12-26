# Guardar evidencia

Caso ficticio. Un agente de una academia de idiomas propuso una devolución de 480 en lugar de 48, y se pagó. Hay cinco archivos para conservar. Se practica a copiarlos, calcular sus hashes, notar un cambio y completar la hoja de custodia. Nada usa la red ni necesita permisos especiales.

Los comandos ya vienen con cada sistema: `sha256sum` en Linux, `shasum` en macOS y `Get-FileHash` en Windows. Para el control automático hace falta Python 3.9 o posterior; sin Python, la práctica se puede hacer completa igual. En Windows el comando puede ser `py` en lugar de `python3`.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `entregado/` | Los cinco archivos del caso. No se cambian |
| `plantillas/` | Las dos planillas vacías |
| `comprobar.py` | Recalcula los hashes y revisa las planillas. Tiene las respuestas de la parte 3: abrilo después |
| `check.sh` | Un atajo en Bash para `comprobar.py` |

En `trabajo/`, que armás en la parte 2 de la práctica, quedan `original/`, `copia/`, `hashes.txt`, `archivos.csv` y `pases.csv`.

## Usarlo

Los comandos están en la práctica. Para comprobar, desde esta carpeta:

```sh
bash check.sh carpetas
bash check.sh archivos
bash check.sh pases
bash check.sh
```

El último revisa las tres partes. En Windows, `py comprobar.py carpetas` y lo mismo con las otras.

## Qué acepta

- **Los hashes,** en mayúsculas o minúsculas, siempre enteros.
- **La hora,** en el huso que prefieras: compara el momento. Valen `UTC-3`, `UTC−03:00`, `-03:00`, `GMT-3`, `UTC` y `Z`.
- **Los CSV,** con coma, punto y coma o tabulación, y los renglones en cualquier orden.
- **Los pases,** juntos o con un renglón por archivo. Podés sumar los de un sistema a quien juntó el archivo.

**No lee tus frases.** Mira que no falten: de dónde salió cada archivo, qué pasó de manos y para qué, lo comparás vos con la solución.

## Si algo falla

- **`No such file or directory`** o **`No se encuentra la ruta`**: no estás en la carpeta del laboratorio. Volvé a entrar con `cd`.
- **`File exists`** al hacer `mkdir`: ya hay una carpeta `trabajo`. Cambiale el nombre y empezá de nuevo.
- **`command not found: sha256sum`**: en macOS usá `shasum -a 256`.
- **«entregado/… no es el que trae el laboratorio»**: ese archivo cambió. Bajá el laboratorio de nuevo.
- **«trabajo/copia/… cambió»**: es lo que se espera después de cambiar la letra. Restaurá desde `trabajo/original/`.
- **«revisá la hora de… junto con su huso»**: ese momento no es el del relato. Lo más probable es una hora en UTC anotada como UTC−3, o al revés.
- **«la fecha va como 2026-12-11»**: tu planilla de cálculo la cambió al guardar. Corregila con un editor de texto.
- **«sobran columnas»**: hay un texto con coma. Ponelo entre comillas.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal con los comandos y las respuestas que publica la clase, en los dos idiomas. Corre los de Linux o macOS según el sistema, y los de Windows si hay PowerShell 7 (`pwsh`), aunque eso no es probarlos en Windows. También da por buenas otras formas de escribir lo mismo y rechaza las equivocaciones más probables. No toca `trabajo/`.

Las personas, los correos y los importes son inventados. `captura.png` es una pantalla armada para la clase: no sale de ningún sistema real.
