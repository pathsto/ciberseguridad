# Solución: la guía para la sucursal nueva

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. Lo que el MAC no cubre se puede cambiar.** El MAC se calcula sobre el cuerpo. Si el número está afuera, cambiarlo no toca ningún byte de los que entraron en la cuenta. **Evidencia:** en `avisos.py`, `calcular` recibe el cuerpo y nada más. **Prueba mínima:** copiar un aviso aceptado, dejar igual el cuerpo y el MAC, y mandarlo con otro número al lado. El MAC pasa y la cuadra lo toma por nuevo. **Qué hacía falta:** preguntar qué bytes entran en la cuenta. Con el número adentro, la segunda mitad de la frase sería cierta.

**5. La hora frena copias viejas, no copias rápidas.** Dentro de los cinco minutos, la misma copia pasa todas las veces. **Evidencia:** en la práctica, con solo el paso de la hora, el 101 copiado un minuto después seguía marcado. **Prueba mínima:** un aviso con hora 9:00 y su copia exacta a las 9:01, en un receptor que mire solo la hora. Los dos se aceptan y se hornea dos veces. **Qué hacía falta:** buscar una copia que cumpla la regla. Un margen más chico achica el hueco y no lo cierra.

**8. Mientras se acepte la clave copiada, quien la copió puede mandar avisos.** **Evidencia:** la clave vieja sirve para calcular, no solo para comprobar, y el receptor la sigue aceptando. **Prueba mínima:** con las dos claves aceptadas, un aviso nuevo, con número y hora correctos, calculado con la vieja. Pasa. **Qué hacía falta:** separar dos situaciones. En un cambio planeado, cuando nadie copió la clave, aceptar las dos por un rato está bien. Con una sospecha, se deja de aceptar la vieja ya, y se resuelve de otro modo cómo llegan los avisos mientras tanto.

## Las correctas que se les parecen

- **1** es la lista de quienes tienen la clave. No dice cuál fue, y por eso es correcta.
- **3** es correcta: el número y la hora son distintos, así que son otros bytes y otro MAC. Que dos avisos pidan lo mismo no los hace el mismo aviso.
- **4** es correcta: ordenar cambia los bytes. Dice «puede» porque un aviso que ya llegó ordenado de esa forma pasaría.
- **6** se parece a la 5 porque las dos hablan de la lista. Anotar un número que no se comprobó deja que cualquiera bloquee avisos verdaderos.
- **7** es correcta. Las dos comparaciones contestan lo mismo, y las pruebas de la práctica miran solo la respuesta. Lo que cambia es cuánto puede revelar el tiempo que tarda. Que no lo note una prueba no quiere decir que dé igual.
- **9** es correcta: el MAC cuida lo que se escribió, no que sea lo que hacía falta.

Elegir «una equivocada por tema» no alcanza. La 1 y la 8 hablan de la clave, y la 5 y la 6, de los números; pero la 3, la 7 y la 9 no tienen ninguna equivocada al lado.
