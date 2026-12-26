# El rastro y las tres respuestas

## Empezar por lo que querés ver

Es común empezar por los registros que hay y preguntarse qué reglas se les pueden poner. Sale una lista de reglas fáciles, y no necesariamente las que importan. Conviene ir al revés: elegís un **escenario**, algo que podría pasar y haría daño, y te preguntás qué dejaría escrito y dónde.

Hay tres resultados posibles:

- **Deja rastro en un registro.** Una regla puede buscarlo ahí.
- **Deja rastro solo si se juntan dos.** Cada renglón, por separado, parece normal.
- **No deja rastro en ninguno.** Ninguna regla lo va a ver. Se anota, para que nadie crea que está cubierto.

Con un agente, el segundo es muy común. Su registro cuenta lo que dijo que hizo. La base cuenta lo que cambió. El problema aparece cuando las dos cosas no coinciden.

## Lo permitido que se le parece

Antes de escribir la regla, pensá quién dejaría casi el mismo rastro sin hacer nada malo. Quien se olvidó la clave también falla varias veces. Quien cierra el mes también baja toda la lista.

Ese caso es el que más enseña: si tu regla no lo separa del problema, vas a recibir avisos por gente que trabaja. A veces se separa con otro dato del renglón. A veces no se puede con los registros que hay, y también eso se escribe.

## Un caso resuelto

Caso ficticio. Una biblioteca de herramientas presta taladros y escaleras. Un agente lee mensajes y anota devoluciones. El escenario es: «el agente dice que anotó una devolución y la herramienta sigue prestada».

El rastro está en dos lugares: el registro del agente, con `devolver` y `bien`, y el de la base, sin el cambio. Cada pedido lleva una **traza**, un código que se repite en todos los registros por los que pasa. La regla dice: por cada devolución que el agente anotó con `bien`, buscar en la base un cambio con la misma traza.

Estos son cuatro renglones del agente en un día:

| Hora | El agente anotó | En la base | La regla contesta |
| --- | --- | --- | --- |
| 10:02 | `devolver`, `bien`, traza 71 | Un cambio con la traza 71 | Nada |
| 11:30 | `devolver`, `bien`, traza 88 | Ningún cambio con la 88. Hay otros renglones de esa hora | `avisa` |
| 15:10 | `devolver`, `bien`, traza 95 | Ningún renglón entre las 14 y las 18 | `no se sabe` |
| 16:40 | `devolver`, `mal`, traza 97 | Lo mismo: ningún renglón de esas horas | Nada |

Mirá las decisiones:

1. **La segunda fila avisa porque la base estaba anotando.** Otros cambios de esa hora sí están. Falta este.
2. **La tercera no avisa.** El cambio puede no existir, o puede faltar su renglón. Los dos dejan lo mismo a la vista. Avisar sería acusar al agente por un registro que se perdió. No contestar nada sería decir que todo está bien.
3. **La cuarta no necesita la base.** El agente dijo que no pudo. No hay ninguna promesa que comprobar.
4. **Se busca por la traza y no por la hora.** Si alguien aprueba el pedido al otro día, el cambio llega mucho después y sigue siendo el mismo.

Que la segunda fila avise tampoco dice qué pasó. Dice que dos registros no cierran. Puede haber fallado el programa, el modelo o el guardado de ese renglón. Averiguarlo es el trabajo de quien recibe el aviso.

> **Fuente:** juntar lo que dicen varias fuentes sale de DE.AE-03, en la tabla 3 de [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), del National Institute of Standards and Technology, dominio público en Estados Unidos. Cambios: resumen, traducción propia y ejemplo.
