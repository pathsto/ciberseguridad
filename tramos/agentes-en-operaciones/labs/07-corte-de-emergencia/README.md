# Corte de emergencia: frenar y saber qué quedó

Caso ficticio. En las Termas del Tatú Azul, tres agentes atienden alertas y piden bloqueos temporales. Acá está el sistema simulado, con su cola, sus permisos y su registro, y el archivo donde escribís los cortes y el inventario. **No hay ningún modelo ni se bloquea nada de verdad:** los agentes son fake models, funciones con respuestas ya escritas. Ningún programa se conecta con nadie. Con el mismo corte en el mismo minuto, el registro es siempre el mismo.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `cortes.py` | El programa que completás: tres cortes, la cuenta, la combinación y el inventario |
| `prediccion.txt` | Cuántas acciones esperás después de cada corte |
| `correr.py` | Corre el turno con un corte y muestra lo que anotó el sistema. Sin nada al lado, explica las opciones |
| `revisar.py` y `check.sh` | Prueban `cortes.py` con otro turno y en todos los minutos. Con `3`, `4` o `5` al lado, solo esa parte |
| `turno.json` | Las alertas del turno. También dice qué hace cada agente si le piden que pare: no lo abras hasta terminar la parte 3 |
| `simulador.py` | Los agentes, la cola, el programa que ejecuta y el registro. No hace falta cambiarlo |
| `comun.py` | Lee los datos, muestra el registro y dice qué abre y qué cierra cada pendiente. No hace falta cambiarlo |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tienen que hacer tus funciones

- **`terminar_procesos`, `retirar_permisos` y `frenar_la_cola`:** cada una, solo lo suyo. Las dos primeras, con los tres agentes.
- **`empezaron(registro, minuto)`:** un número. Cuenta los renglones con evento `empieza`, pedidos por un agente, en ese minuto o después.
- **`abiertos(registro, abre, cierra)`:** la lista de renglones, enteros, que se abrieron y no se cerraron.
- **`corte(sistema)`:** con el corte en cualquier minuto, no empieza ninguna acción de un agente y no queda ninguna autorización sin usar. Los bloqueos que vencen se siguen levantando, y las personas pueden seguir trabajando. Sirve cualquier combinación que cumpla eso.
- **`inventario(registro)`:** una fila por pendiente, en cualquier orden, con `tipo`, `id` y `responsable`; los bloqueos, además, con `vence`. Entran también los bloqueos que puso una persona. El responsable es el nombre de una persona: no vale vacío, «nadie», un agente ni el programa. El programa no puede saber si esa persona existe ni si va a estar: eso lo mirás vos.

## Los eventos del registro

`autoriza`, `usa` y `anula`, de una autorización; `llega` y `atiende`, de una alerta; `entra`, `empieza`, `rechaza` y `termina`, de un pedido; `bloquea` y `levanta`, de un bloqueo. `mensaje`, `proceso`, `permiso`, `cola` y `apagado` anotan lo que hizo un corte.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Antes de correr, completá prediccion.txt»**: falta algún número o no guardaste el archivo.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida. Adentro de una función van cuatro espacios; adentro de un `for`, ocho.
- **«dio None»**: la función no llega a un `return`.
- **«además hace otra cosa»**: juntaste dos cortes en una función de la parte 3. La combinación va en `corte`.
- **«no es un agente»**: hay un nombre mal escrito. Usá `for agente in AGENTES:`.
- **«no es una autorización sin usar»**: anulaste una que ya se había usado, o escribiste su número a mano.
- **`string indices must be integers`**: `abiertos` devolvió los ids. Tiene que devolver los renglones enteros.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara las salidas con las de la práctica. También prueba `revisar.py` con otras versiones correctas y con versiones que tienen un error. Lee `clases/07-corte-de-emergencia`. Corre con un usuario común y sin red.
