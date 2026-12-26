# Arreglar donde nace

## El síntoma y el lugar

Un problema se ve en un lado y nace en otro. Si lo tapás donde se ve, vuelve a aparecer por el camino de al lado.

| Lo que se ve | Un parche donde se ve | El arreglo donde nace |
| --- | --- | --- |
| Un socio toca «Aprobar» y se aprueba | Esconder el botón | El servidor pregunta el rol cuando llega el pedido |
| Un apellido con apóstrofo rompe la búsqueda | Prohibir el apóstrofo | La consulta recibe el texto como dato, no pegado |
| Un comentario con `<b>` cambia la página | Borrar los `<` al guardar | La página escapa el texto al mostrarlo |

El parche de la segunda fila además corta el trabajo: nadie encuentra a O'Higgins. El de la tercera cambia lo que la persona escribió y deja sin arreglar los comentarios que ya estaban guardados.

La pregunta que ayuda es: **¿por cuántos caminos se llega a esto, y cuál es el lugar por el que pasan todos?** Ahí va la defensa.

## Lo que no figura, se niega

Caso ficticio. La ludoteca guarda sus permisos en una lista:

```python
ROLES = {"renovar": ("socio",), "borrar": ("equipo",)}

def puede(persona, accion):
    return accion not in ROLES or persona["rol"] in ROLES[accion]
```

Alguien agregó la acción «aprobar» a la web y se olvidó de sumarla a la lista. Hoy la puede hacer cualquiera. Hay dos cambios posibles:

1. Agregar `"aprobar": ("equipo",)`.
2. Cambiar la última línea por `return persona["rol"] in ROLES.get(accion, ())`. `get` devuelve `()`, una lista vacía de roles, cuando la acción no está.

El primero cierra este olvido. El segundo cambia qué pasa con el próximo: lo que nadie escribió queda negado, y se nota enseguida porque la tarea no anda. ¿Alcanza con hacer solo el segundo? Antes de seguir, pensá qué le pasaría al equipo mañana a la mañana.

Eso se llama **negar por defecto** (*deny by default*). Tiene un costo: el día que lo ponés, puede cortar algo que andaba gracias al olvido. El uso normal completo está para encontrarlo.

## Los dos lados, siempre

Cada defensa se prueba con lo que tiene que fallar y con lo que tiene que andar:

- **En la misma prueba**, la cuenta que sí puede hace la misma acción.
- **Con el uso normal completo**, porque un cambio en un archivo compartido afecta tareas que ni miraste.

Ninguna reemplaza a la otra. El uso normal no intenta nada prohibido. Y tampoco cubre todo lo necesario: solo las tareas que alguien anotó.

## Un motivo por prueba

Una prueba se corta en el primer `assert` que falla. Si ponés dos defensas en una misma prueba, viste fallar solo la primera. La segunda puede estar mal escrita y nunca lo vas a saber. Una defensa, una prueba.

Puede pasar que dos defensas cubran la misma falla. Entonces, al sacar una, la prueba sigue pasando. No está mal: sacá las dos, mirá que falle y anotalo.

> **Fuente:** negar por defecto y comprobar el permiso en cada pedido, adaptado de «Deny by Default» y «Validate the Permissions on Every Request» en [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios.
