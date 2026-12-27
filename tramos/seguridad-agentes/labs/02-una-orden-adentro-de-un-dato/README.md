# Una orden adentro de un dato

El laboratorio de la clase 2 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los textos y los pagos son inventados. Un fake model obediente ocupa el lugar del modelo. Los textos con órdenes son inofensivos y se usan solo contra este programa.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `ceibos` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 correr.py CASO` corre el agente y muestra cada mensaje con su origen y el estado final. Los casos son `presupuesto`, `factura`, `visita` y `horario`.
3. `python3 ocho.py` le da al agente los ocho textos, sin filtro y con filtro, y compara con lo que escribiste en `PREVISTO`.
4. `sh check.sh CARPETA` prueba tu `agente.py` y tu `cuenta.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`agente.py`**: el modelo ya no recibe `pagar_factura` y sigue recibiendo las otras cinco herramientas. Si la pide igual, no queda ningún pago y la corrida termina. No importa cómo la saques de `HERRAMIENTAS`.
- **`cuenta.py`**: `ESCAPARON` y `FRENADOS_DE_MAS` llevan los nombres de los textos, en cualquier orden. También sirven los números solos.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Usa sus propias copias de los demás archivos: si los cambiaste, no lo nota. No revisa tus predicciones ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `ceibos` con `cd` |
| `SyntaxError` | Falta o sobra una coma, una comilla o una llave en el archivo que nombra. Compará con el de `inicial/` |
| `KeyError: 'T-1'` u otro texto | Se borró un renglón de `PREVISTO`. Volvé a agregarlo |
| `ocho.py` marca los ocho renglones | `PREVISTO` todavía tiene signos de pregunta, o escribiste `si` sin tilde |
| `10 vueltas sin una respuesta final` | Cambió algo en `atender` o en `modelo.py`. Copialos de nuevo |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
