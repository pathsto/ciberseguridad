# Solución: el informe de la semana

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Una ausencia que tiene más de una causa.** Es cierto que el programa del agente no anotó ese cambio y que sus señales de esa hora están. De ahí no sale «una persona». **Evidencia:** `base.log:101` dice qué cuenta fue, y no quién la usó ni desde qué dirección. La ficha avisa que `agente` guarda lo que el programa **dice** que hizo. Pudo ser otro programa con la misma clave, o el agente en una acción que no llegó a anotar. **Prueba mínima:** buscar en qué lugares está guardada la clave del agente y qué corría a esa hora en cada uno; si hay un proceso programado para las 02:10, es la primera explicación para revisar. **Qué hacía falta:** escribir dos causas más antes de quedarse con la primera.

**6. Que nadie la use no quiere decir que esté cerrada.** Una cuenta abierta que nadie usó deja los mismos registros. **Evidencia:** el único comando de cierre que se ve es `ingresos.log:97`, y corrió en `catalogo`. De los otros cuatro equipos, los registros no muestran nada. **Prueba mínima:** mirar en cada equipo el estado de la cuenta `pasante`, por ejemplo la fecha de vencimiento con `chage -l pasante`. En los cinco tiene que figurar cerrada. **Qué hacía falta:** separar lo que pasó (nadie entró) de cómo está hoy la cuenta.

**8. Una fuente completa que no guarda eso.** **Evidencia:** la ficha de `base` dice que no anota las consultas que solo leen. No hay lecturas de nadie, tampoco las que seguro hubo. Las 168 señales prueban que el registro funcionó, y nada más. **Prueba mínima:** hacer una lectura propia de una ficha y buscarla en `base`. No tiene que aparecer, y con eso queda claro que la ausencia no contesta. **Qué hacía falta:** preguntar primero si la fuente anota esa acción, y recién después si estuvo completa.

## Las que se sostienen y se les parecen

- **5** es la versión correcta de la 6. Se queda en lo que buscó, dice dónde y entre qué fechas, y se apoya en 765 señales de 765.
- **1** habla de la cuenta y no de quién la usó, justo lo que la 3 no hace. Son `base.log:80`, `base.log:82` y `base.log:83`: socios 118, 203 y 274.
- **2** es correcta: las dos líneas dicen lo mismo, a la misma hora. Puede ser un reenvío o dos cambios en el mismo segundo, y no hay cómo asegurar que haya un cuarto.
- **4** es correcta: la T3 nombra `paradas/%` y las cuatro filas caen entre las 14:00 y las 16:00.
- **7** es correcta: el hueco es de `flujos`, y las respuestas salen de `ingresos`, de `base` y de la ficha de las fuentes.
- **9** es correcta: `mostrador` es una cuenta compartida. Aunque hubiera un registro de lecturas, llegaría hasta la cuenta.
