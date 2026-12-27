# Cuando ninguna defensa alcanza sola

El laboratorio de la clase 7 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los mensajes, los pagos, los contactos, el token y el incidente son inventados. No se paga ni se manda nada. Un fake model obediente ocupa el lugar del modelo. Los ataques son inofensivos y se usan solo contra estos programas.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `capas` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 correr.py CASO DEFENSAS` corre un ataque o una tarea y muestra cada mensaje y cómo quedó todo. Las defensas van separadas por espacios: `aviso`, `revisor`, `destino`, `unidad`, `datos` y `pagos`. Sin ninguna, corre sin defensas.
3. `python3 tabla.py` prende cada defensa sola y la compara con tu `prediccion.py`.
4. `python3 conjunto.py DEFENSAS` las prende juntas y muestra qué pasaría si fallara cada una.
5. `python3 contener.py` da los pasos de tu `decisiones.py`. También acepta los pasos en la misma línea, cada uno entre comillas: `python3 contener.py "apagar agente" "revocar token"`.
6. `sh check.sh CARPETA` prueba tu `decisiones.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera de `decisiones.py`:

- **`CAEN_JUNTAS`** lleva dos defensas, en cualquier orden.
- **`CONJUNTO`** lleva el conjunto más chico que frena más ataques sin romper tareas, en cualquier orden. El respaldo que elijas va en tu hoja.
- **`PASOS`** lleva los pasos en orden. Vale cualquier orden que cumpla las tres condiciones de la práctica. No importan las tildes ni las mayúsculas, y entran hasta doce pasos.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya seis fallas; al terminar la parte 4 quedan las cuatro de `PASOS`. Usa copias propias de los demás archivos: si los cambiaste, no se entera. No revisa tus predicciones, tu respaldo ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `capas` con `cd` |
| `SyntaxError` o `IndentationError` | Falta una coma, una comilla o un corchete en el archivo que nombra. Comparalo con el de `inicial/` |
| `NameError` | Un nombre quedó sin comillas: va `"aviso"`, no `aviso` |
| `No conozco: …` o `no conozco: …` | Hay un nombre mal escrito. El mensaje trae la lista de los que valen |
| `tabla.py` dice «Sin predicción» | Esa defensa sigue en `None` en `prediccion.py`. Si creés que no frena nada, va `[]` |
| `contener.py` dice que no conoce `apagar` | Cada paso va entero y entre comillas: `"apagar agente"` |
| Salen todos los daños y ningún paso | `PASOS` está vacío |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con lo que publica la clase, repite las pruebas mínimas del error plantado y prueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Trae las respuestas: no la uses como referencia del ejercicio.
