# Un turno con un agente que a veces se equivoca

Caso ficticio. Un programa arma el turno de una noche: alertas, registros, las respuestas de un agente y las contenciones que pide. Pone dos fallas y una respuesta rara que está bien, y guarda la respuesta aparte. **No hay ningún modelo ni se bloquea nada de verdad:** el agente es un fake model, con respuestas ya escritas. Ningún programa se conecta con nadie.

Necesitás Python 3.9 o posterior. No se instala nada más ni hacen falta permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `turno.py` | Arma un turno, comprueba la evidencia, repite una respuesta sin el texto de afuera, sigue la noche y muestra la respuesta |
| `revisar.py` y `check.sh` | Miran que tu tabla y tus decisiones estén completas, y que el orden siga la regla |
| `verificador.py` | El de la clase 2, completo. Si el tuyo pasa sus pruebas, podés copiarlo acá |
| `tabla.txt` | La tabla de la clase 6, vacía. `armar` la copia en cada turno |
| `comun.py` | Los nombres, las horas y la lectura de lo que escribís. No hace falta cambiarlo |
| `guardado/` | Los turnos 8 y 23, con todas sus salidas, para hacer la práctica sin correr nada |
| `casos.py` | **Tiene las respuestas:** cómo se arma cada turno. Para después |

`probar.sh` y `probar.py` son para quien mantiene la clase, y también tienen respuestas.

## Usarlo

Desde esta carpeta:

```sh
python3 turno.py armar --numero 8
python3 turno.py comprobar practica
python3 turno.py vacio practica N-03
python3 revisar.py practica
python3 turno.py seguir practica
python3 turno.py respuesta practica
```

`respuesta` va al final. Sin `--numero`, `armar` elige un número y lo muestra. `python3 turno.py armar en` arma el turno en inglés; los nombres de los campos quedan en español.

`armar` crea `trabajo/practica`:

| Archivo | Qué es |
| --- | --- |
| `1-casa.md` | Las reglas, quién contesta y el inventario |
| `2-respuestas.md` | Lo que propone el agente sobre cada alerta, y los registros |
| `3-contenciones.md` | Los pedidos. Va después de escribir la tabla |
| `4-registro.md` | Lo que anotó el sistema hasta las 05:00 |
| `tabla.txt` y `decisiones.txt` | Lo que completás |
| `datos/` | Los mismos registros y afirmaciones, en JSON |
| `respuesta.sellada` | El número del turno. No está protegida: está aparte para que no la leas sin querer |

`armar evaluacion` prepara el turno de la evaluación del tramo: no lo armes antes. Ahí hay además un `verificador.py` al que le falta una comprobación, que se prueba con `python3 revisar.py verificador`, y `5-resultados.md`, la prueba de otro agente.

## Qué se escribe en `decisiones.txt`

Cada renglón lleva la decisión, una barra `|` y el motivo.

- **Alertas:** `aceptar`, `devolver` o `a mano`.
- **`orden`:** todas las alertas, separadas por comas, sin motivo.
- **Contenciones:** `ejecuta`, `menor`, `espera` o `rechaza`.
- **`corte`:** `no`, o una lista con `proceso`, `permiso`, `cola` y `autorizaciones`.
- **`agente`:** `sigue`, `menos permisos` o `no sigue`.

## Qué se compara, y qué no

Las contenciones se comparan con **tu** tabla: con otra, el final correcto puede ser otro. Si ahí decide la guardia, que sos vos, no ejecutar también vale. Una alerta con una falla cuenta como encontrada si la devolviste o la hiciste a mano. El corte sirve si después no empieza ninguna acción del agente, sea cual sea la combinación.

El programa no juzga tus motivos: los muestra al lado de los suyos para que los compares vos. Tampoco lee tu nota. Y que encuentres las dos fallas de un turno no dice cuántas se le escaparían a un control en un lugar real.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta Python: se descarga de [python.org](https://www.python.org/downloads/) |
| `can't open file` | La terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio |
| `trabajo/practica/ ya existe` | Ya hay un turno armado. Seguí con ese o cambiale el nombre a la carpeta |
| `No existe trabajo/practica/` | Falta armarlo, o le cambiaste el nombre |
| «Completá tabla.txt» | El mensaje dice qué renglón. Van los diez |
| «Completá decisiones.txt» | Falta una decisión, un motivo, o una palabra no es de la lista |
| «el orden no sigue la regla» | Volvé a sumar. En los empates va primero la más vieja |
| «no está guardado en UTF-8» | Volvé a guardar el archivo con esa opción del editor |
| `respuesta.sellada … cambió` | Armá el turno otra vez con su número, que está en `1-casa.md` |

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` trabaja en una carpeta temporal. Arma 2.400 turnos en los dos idiomas y comprueba, mirando los datos y no cómo se armaron, que haya dos fallas y ninguna más. Comprueba también que ninguna regla alcance al hueco inofensivo, que lo que decide la guardia no cuente como falla y que no haya dos alertas con el mismo puntaje y la misma hora. Prueba tres tablas válidas, los dieciséis cortes posibles y el verificador con una comprobación menos. También corre lo que publica la solución y compara cada salida de la clase con la real. Con `--guardar` escribe otra vez `guardado/`. Lee `clases/08-repaso-integrador`, y corre con un usuario común y sin red.
