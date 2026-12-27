# La señal, antes de mirar

## Por qué se elige antes

El taller de alfombras (caso ficticio) usa la 1.4. Cada semana sortea 40 fotos, una persona las revisa sin ver la respuesta del modelo y se cuentan las fallas. En las primeras tres semanas hubo 2, 5 y 6.

¿Es mucho? Si nadie lo escribió antes, cada persona elige el número que le da la razón. Quien quiere seguir dice que 6 es poco. Quien desconfiaba dice que 5 ya era demasiado. Los datos no resuelven esa discusión, porque la regla se está eligiendo después de verlos.

Por eso la **señal para volver atrás** se escribe en la ficha **antes** de empezar: qué se mide, cada cuánto, desde qué número y qué se hace.

## Tres pasos, de menor a mayor

| Paso | Qué se hace |
| --- | --- |
| **Revisar** | Leer las fallas y buscar la causa. El modelo sigue |
| **Volver** (*rollback*) | Poner la versión anterior |
| **Apagar** | Ningún modelo decide. Lo hace una persona, o se espera |

Volver necesita tres cosas que se preparan antes: tener guardado el archivo anterior, saber su hash y saber quién hace el cambio. Si no están, el plan dice «volver» y nadie puede.

Volver tampoco arregla todo. Si la versión nueva salió mal, la anterior ayuda. Si lo que cambió son las fotos que llegan, la anterior puede fallar igual o más. Se comprueba: se le dan las mismas 40 fotos a la anterior y se comparan las fallas. Si ninguna sirve, queda apagar.

## El azar también mueve el número

Una muestra chica sube y baja aunque el modelo no cambie. Supongamos que falla el 6 %, como en la prueba. Con 40 fotos por semana, por azar solo, pasa esto:

| Umbral | Si falla el 6 %: semanas con aviso | Si pasó a fallar el 20 % |
| --- | --- | --- |
| 3 de 40 o más | 43 de cada 100 | 99 de cada 100 |
| 5 de 40 o más | 9 de cada 100 | 92 de cada 100 |
| 8 de 40 o más | 0,2 de cada 100 | 56 de cada 100 |

Un umbral **bajo** avisa seguido sin motivo, y la gente deja de hacer caso. Uno **alto** casi no molesta y tarda más en ver un problema de verdad. No hay uno correcto: se elige según qué cuesta un aviso de más y qué cuesta una falla de más.

Por eso conviene que el primer paso sea barato. Leer cinco fotos se puede hacer nueve de cada cien semanas sin motivo. Apagar, no.

## Aplicarla

Cuando llega el número, se hace lo que dice la regla. Si al usarla se ve que estaba mal pensada, se cambia **para las semanas que vienen**, con el motivo escrito. Cambiarla para que la semana que ya pasó no cuente es no tener regla.

La señal tampoco lo ve todo. Mira 40 fotos: un problema raro puede no salir en ninguna, y el total puede esconder a la seda otra vez. Una falla grave conocida por otro lado, como una alfombra perdida, se atiende sin esperar al lunes.

## Ahora decidí vos

Sin ayuda. La regla escrita del taller dice: con 5 de 40 o más se revisa; con 8 o más se vuelve a la 1.3; con 12 o más se apaga. Las fallas de cuatro semanas fueron 3, 2, 5 y 8.

Alguien escribe el lunes: «8 es justo el borde, seguro fue mala suerte. Pasemos el umbral de volver a 10 y esperemos otra semana». Anotá qué hacés hoy, qué comprobás de la 1.3 y qué hacés con la propuesta. Lo vas a comparar en el chequeo.

## Para llevarte

- Una ficha une cada afirmación con su prueba: versión, casos, tasa y, si salieron de un sorteo, intervalo. En total y por grupo.
- Lo que no se probó va escrito, y sale de mirar qué quedó al lado de cada prueba.
- La decisión depende de qué pasa cuando falla. Un límite dice quién hace qué.
- La señal para revisar, volver o apagar se elige antes de ver los datos en uso. Si se cambia, vale para adelante.

> **Fuentes:** que se documente cómo se mide, se monitorea y se actualiza la seguridad del sistema está en el §5 de la [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), de la AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen. Los tres pasos y la regla son propios. Las tablas salen de calcular cuántas fallas da el azar en 40 casos independientes (distribución binomial). El taller es inventado.
