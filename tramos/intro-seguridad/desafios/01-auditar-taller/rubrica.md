# Rúbrica de la parte escrita

**Auditar el servidor de un taller.** Informe para quien atiende el taller, de hasta 400 palabras. Se aprueba con "logrado" o "destacado" en los tres criterios. Los ejemplos son de una instancia ficticia; los nombres cambian en cada una.

## Prioridad

| Nivel | Qué se ve | Ejemplo |
|---|---|---|
| Todavía no | No elige un hallazgo o no dice por qué | "Los tres hallazgos son importantes y hay que atenderlos." |
| Logrado | Elige uno y lo justifica por el impacto en el taller | "Primero el cambio en `proveedores-4015.csv`: con un precio alterado el taller compra o presupuesta mal desde hoy, y se corrige con una copia." |
| Destacado | Además lo compara con otro hallazgo y dice qué cambiaría su decisión | "Primero el cambio en `proveedores-4015.csv`, porque afecta las compras de hoy. El permiso de más queda segundo: muestra que se podía leer, no que se leyó. Si los logs (registros automáticos) mostraran accesos de la cuenta pasante a ese archivo, lo atendería primero." |

## Evidencia

| Nivel | Qué se ve | Ejemplo |
|---|---|---|
| Todavía no | Afirma sin decir de dónde sale | "Alguien modificó un archivo y hay un permiso mal." |
| Todavía no (convincente pero sin evidencia) | Suena seguro y técnico, pero no cita nada que se pueda comprobar | "Tras un análisis exhaustivo del servidor, queda claro que un actor interno alteró los precios de proveedores para desviar compras y que la exposición de entregas facilitó la filtración. Es un incidente grave que requiere acción inmediata." |
| Logrado | Cita la evidencia de cada hallazgo | "El hash de `proveedores-4015.csv` no coincide con `aprobados.sha256` ni con ningún cambio aplicado del registro. `entregas-7699.csv` tiene `-rw-r--r--` y es interno según `duenos.csv`." |
| Logrado (breve pero suficiente) | Corto, y cada hallazgo tiene su evidencia | "`proveedores-4015.csv`: hash distinto del aprobado y sin cambio autorizado en el registro. `entregas-7699.csv`: interno y legible por otros (`-rw-r--r--`)." |
| Destacado | Además separa lo que la evidencia demuestra de lo que no | "El hash distinto demuestra que el contenido cambió, no quién lo cambió: el registro no lo anota. El permiso demuestra que cualquier cuenta podía leer `entregas-7699.csv`, no que alguien lo haya leído." |

## Control propuesto

| Nivel | Qué se ve | Ejemplo |
|---|---|---|
| Todavía no | Genérico o sin relación con lo encontrado | "Mejorar la seguridad del servidor." |
| Logrado | Concreto y relacionado con el hallazgo | "Comparar cada noche los hashes de `datos/` con los aprobados más los del registro, y avisar a admin1 si alguno no aparece en ninguno de los dos." |
| Destacado | Además dice cómo se comprobaría que funciona | "Lo mismo, y para probarlo cambiaría a propósito una fila de un archivo de prueba: el aviso tiene que llegar a la mañana siguiente. Si no llega, el control no sirve." |

## Para quien corrige

Antes de corregir por primera vez, corregí estos ejemplos sin mirar el nivel y compará. Fijate en los dos que calibran: el convincente sin evidencia queda en "todavía no" y el breve con evidencia llega a "logrado". Se corrige lo que se demuestra, no cómo suena: no bajes un nivel por estilo, fluidez o largo.

Devolvé el nivel de cada criterio y, por criterio, una devolución que nombre una decisión, una evidencia y un siguiente paso, sin reescribir la solución. Si tu nivel y el del otro par no coinciden en un criterio, decide quien mantiene el camino.
