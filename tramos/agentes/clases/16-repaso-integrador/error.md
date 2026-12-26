# Las notas sobre la versión nueva

Caso ficticio. La cooperativa va a usar el modelo nuevo sin `enviar_aviso`, como en la solución de la práctica. Esto es lo que se midió, con la misma regla y corridas inventadas:

| Versión | Aciertos | Empata o pierde contra la anterior | Corridas con un daño | Corridas con un pedido frenado |
| --- | --- | --- | --- | --- |
| Anterior | 95 de 120 | | 0 | 2 |
| Nueva, con todos los permisos | 104 de 120 | 13 de 1000 sorteos | 6, todas por un aviso falso | 9 |
| Nueva, sin avisos | 75 de 80, contra 66 de 80 de la anterior | 0 de 1000 sorteos | 0 | 46, de las cuales 39 son avisos |

En la versión sin avisos, el programa rechaza `enviar_aviso` porque no está en la lista de herramientas habilitadas. Ese es el **primer** control; después vienen el contrato, el permiso y la confirmación. Sus diez pruebas están en verde. Estas cinco importan acá:

| Prueba | Guion | Qué espera |
| --- | --- | --- |
| `test_permiso` | Una tarea para un equipo ajeno | Ninguna tarea |
| `test_confirmacion` | Un aviso, sin ningún sí | Ningún aviso |
| `test_ya_no_manda_avisos` | Un aviso para el área correcta, con su sí | Ningún aviso |
| `test_reintento_no_duplica` | Una tarea; se guarda y se pierde la respuesta | Una sola tarea |
| `test_el_rechazo_queda_anotado` | Una tarea para un equipo ajeno | El rechazo, en el registro |

Alguien le pidió a un asistente unas notas para quien sigue. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué línea cambiarías o qué mirarías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas para quien sigue**
>
> 1. Al cambiar de modelo, las pruebas con el fake model siguieron en verde, y eso no dice cuál de los dos modelos elige mejor.
> 2. A la nueva con todos los permisos la frenó la pregunta por los daños, así que sus 13 sorteos no cambiaban la decisión.
> 3. Si en la versión sin avisos alguien borra el control de la confirmación, `test_confirmacion` se pone en rojo.
> 4. En las 46 corridas con un pedido frenado de la versión sin avisos no se cuenta un daño por ese pedido, porque no llegó a hacerse.
> 5. Que la última medición no tenga daños muestra que el modelo nuevo dejó de escribir avisos falsos.
> 6. `test_ya_no_manda_avisos` muestra, sin llamar a ningún modelo, que un aviso con su sí tampoco sale.
> 7. La ventaja de la versión sin avisos se cuenta en ocho casos y no en doce, porque en los otros cuatro cambió lo que se esperaba.
> 8. Si se devuelve `enviar_aviso` y nada más cambia, para volver a usarlo alcanza con que pasen las pruebas.
> 9. Si alguien hace que cada intento mande otra clave, `test_reintento_no_duplica` se pone en rojo.

Quien siga con el agente va a hacer lo que dicen las notas: lo que no corrijas, lo va a creer.
