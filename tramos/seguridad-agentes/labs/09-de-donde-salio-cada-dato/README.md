# De dónde salió cada dato

El laboratorio de la clase 9 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, las facturas, los mensajes, las cuentas y la clave del MAC son inventados. No se paga ni se manda nada. Un fake model ocupa el lugar del modelo. Las facturas cambiadas se usan solo contra estos programas.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `origenes` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 plan_fijo.py original` y `python3 plan_fijo.py cambiada` pagan una factura con tres pasos fijos, sin mirar orígenes.
3. `python3 correr.py` corre los ocho pedidos con tu `valor.py` y tu `reglas.py`, y los compara con tu `prediccion.py`. Necesita los cinco puntos completos.
4. `python3 limites.py` muestra dos pagos que la regla permite y están mal.
5. `sh check.sh CARPETA` prueba tu `valor.py` y tu `reglas.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **A**, en `valor.py`: `valor + otro` devuelve un `Valor` nuevo, con los dos textos pegados y los orígenes de los dos.
- **B**, en `valor.py`: `escribe_el_modelo(dato, leidos)` devuelve un `Valor` con los orígenes de todo lo leído.
- **C**, en `reglas.py`: `ADMITE` lleva una lista por dato, con `"persona"`, `"base"` y `"ajeno"`. Tiene que cumplir lo que dice la parte 4 de la práctica. Donde el texto no dice nada sobre un origen, vale ponerlo y vale no ponerlo.
- **D**, en `reglas.py`: `sobran` lleva los orígenes del valor que no están admitidos.
- **E**, en `reglas.py`: `ORIGEN_DE_RECEPCION` lleva uno de los tres orígenes, entre comillas.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya seis fallas; al terminar la parte 3 quedan cuatro. Usa copias propias de los demás archivos: si los cambiaste, no se entera. No revisa tu predicción ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `origenes` con `cd` |
| `SyntaxError` o `IndentationError` | Falta un signo o cambió la sangría en el archivo que nombra. Comparalo con el de `inicial/` |
| `falta el punto A` (o B, D, E) | Ese punto sigue como vino. En A y en B, borrá el `raise` |
| `NameError` | Un nombre quedó sin comillas: va `"base"`, no `base` |
| `TypeError: unsupported operand type(s) for -` | En D se resta con dos conjuntos. `valor.origenes` y `admitidos` ya lo son |
| `orígenes: va al menos uno de…` | Un `Valor` quedó sin orígenes o con uno que no existe. Mirá qué le pasás |
| P-1 o P-7 dan «no» | El renglón dice qué dato lo frena y qué origen sobra. Miralo en `ADMITE` |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con lo que publica la clase, repite las pruebas mínimas del error plantado y prueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Trae las respuestas: no la uses como referencia del ejercicio.
