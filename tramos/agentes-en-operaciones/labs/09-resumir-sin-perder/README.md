# Resumir sin perder el dato que cambia la decisión

Caso ficticio. En las Termas del Tatú Azul, un agente deja un resumen por cada aviso de la noche, y la guardia decide si llama a Elsa Barrios. Hay seis casos de doce eventos. Vas a decidir con el resumen, decidir otra vez con los eventos y completar un control que busca lo que no puede faltar. **No hay ningún modelo:** los resúmenes los devuelve un fake model, una función con textos escritos de antes. Ningún programa se conecta con nadie. Las direcciones de afuera son de rangos reservados para ejemplos.

Necesitás Python 3.9 o posterior. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

Se abren en este orden:

| Archivo | Cuándo | Qué es |
| --- | --- | --- |
| `es/1-reglas.md` | Parte 2 | Las reglas para decidir |
| `lista.txt` | Partes 2 y 4 | Tu lista: los hechos y las relaciones que no pueden faltar |
| `es/2-resumenes.md` | Parte 3 | Los seis resúmenes |
| `decisiones.txt` | Partes 3 y 4 | Tus decisiones, antes y después |
| `es/3-eventos.md` | Parte 4 | Los doce eventos de cada caso |
| `control.py` | Parte 5 | Las dos funciones que completás |
| `revisar.py` y `check.sh` | Parte 5 | Prueban tu control con frases de otro lugar |
| `correr.py` | Partes 5 y 6 | Pasa los resúmenes por tu control |
| `mio.txt` | Parte 6 | Los resúmenes que escribís con tu plantilla |

`comun.py` lee los archivos y trae `nombra`: no hace falta cambiarlo. `es/referencia.b64` es la lista de referencia, guardada para que no la leas sin querer; la muestra `python3 correr.py referencia`. `probar.sh` y `probar.py` son para quien mantiene la clase. La carpeta `en` trae lo mismo en inglés, y `python3 correr.py en` la usa.

## Cómo se escribe `lista.txt`

```text
caso 1
hecho    | id | dato | qué es
relacion | id id | dato que comparten | qué es
+hecho   | id | dato | algo que agregaste después de ver los eventos
hecho    | - | | una ausencia: no hay un evento que la muestre
# un renglón que el programa saltea
```

El dato va como está en el registro: `correcto`, `812`, `reservas`. No importan las mayúsculas ni los acentos. Si va vacío, alcanza con los ids. Siempre hay tres barras `|` por renglón.

En `decisiones.txt`, la primera columna acepta `escalar`, `no escalar` o `falta`; la segunda, `escalar` o `no escalar`.

## Qué muestra `correr.py`

- **falta:** un renglón de tu lista que ninguna frase cumple. Dice dónde mirar; puede ser una falsa alarma.
- **a mano:** una ausencia, que el control no busca.
- **eventos que no nombra:** los ids que no aparecen en el resumen. Muchos no hacen falta.
- **Decisiones:** `igual`, `cambió` (de escalar a no escalar, o al revés) o `no alcanzaba` (habías puesto `falta`).

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«no entiendo estos renglones»**: falta o sobra una barra `|`, o el renglón no empieza con `hecho` o `relacion`. El número es el del renglón.
- **«revisá estos ids»**: quedó un `?`, el id es de otro caso, un hecho tiene más de un id o una relación tiene uno solo.
- **«Completá decisiones.txt»**: falta una decisión, no se entiende o no guardaste el archivo. En la segunda columna no va `falta`.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida. Adentro de una función van cuatro espacios; adentro de un `for`, ocho.
- **Todo sale como `falta`**: corré antes `python3 revisar.py`. Si dice «Todo bien», mirá que el dato esté escrito como en el registro.
- **«No hay ninguna frase»**: en `mio.txt`, cada frase va en un renglón que empieza con un guion, debajo de `caso 1` o `caso 6`.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal lo que publica la solución, en los dos idiomas, y compara las salidas. También prueba el control con otras versiones correctas y con versiones que tienen un error, y revisa que los eventos sean los mismos en español y en inglés. Lee `clases/09-resumir-sin-perder`. Corre con un usuario común y sin red.
