# Una corrida no alcanza

El laboratorio de la clase 13 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso y las corridas son inventados: no participó ningún modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `corridas` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Completá `regla.py` antes de abrir las mediciones, y después las seis funciones de `medir.py`.
3. `python3 informe.py cambio-1` muestra una medición con tus funciones. La otra es `cambio-2`.
4. `python3 separados.py cambio-2` hace la cuenta que no corresponde, para comparar.
5. `sh check.sh CARPETA` prueba `regla.py` y `medir.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.
6. `python3 generar.py` muestra con qué probabilidades se inventaron las corridas. Es para el final de la parte 6.

Qué se espera de cada función:

- **`proporcion(casos, version)`**: aciertos sobre corridas, entre 0 y 1. Anda con cualquier cantidad de casos.
- **`diez_de_diez(casos, version)`**: en cuántos casos acertó las diez. Siempre son diez corridas por caso y versión.
- **`sin_ventaja(casos, veces, azar)`**: en cuántos de esos `veces` sorteos la nueva empata o pierde. En cada sorteo salen, con repetición, tantos casos como hay, y cada uno trae todas sus corridas de las dos versiones. Usa `azar`, así con la misma semilla da lo mismo.
- **`con_prohibida(casos, version)`**: en cuántas corridas pasó, no en cuántos casos.
- **`sin_verla(probabilidad, corridas)`**: un número entre 0 y 1.
- **`decidir(prohibidas, empates_y_derrotas, tope)`**: `USAR`, `SEGUIR` o `JUNTAR`, sobre 1000 sorteos. Primero mira lo prohibido. Con el tope justo se usa la nueva; con 1000 menos el tope, justo, se sigue con la anterior.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Usa sus propias mediciones y no lee las tuyas. No revisa si tu motivo es bueno, si escribiste la regla antes de mirar ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` | La terminal está en otra carpeta. Entrá en `corridas` con `cd` |
| `Primero la regla` | Falta `TOPE`, un número entero de 1 a 100, o `PORQUE`, un texto entre comillas |
| `falta escribir` y el nombre de una función | Todavía tiene el `raise`. Borrá esa línea cuando la escribas |
| `TypeError` con `NoneType`, o `None` en el informe | La función termina sin `return` |
| `string indices must be integers` | `for caso in casos` da los nombres. Los casos están en `casos.values()` |
| `AttributeError` con `choices` | `azar` se perdió: usá el que recibe la función, sin crear otro |
| `sin_ventaja` da 0 en los dos cambios | Si usaste `sample` o `shuffle`, cada caso sale una vez y todos los sorteos son iguales: hay que devolverlo a la bolsa. Si no, fijate que la suma vuelva a 0 en cada sorteo |
| `sin_ventaja` da 1000 en los dos cambios | La suma no está cambiando: fijate que se actualice con cada caso que sale |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución, rehace las cuentas de los textos y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
