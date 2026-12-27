# Apartar no es borrar

## Cuánto apartar

El herbario ya sabe que en los helechos «enferma» de Bosque hay muchas etiquetas mal puestas. Puede apartar más o menos:

| Qué se aparta | Qué arregla | Qué cuesta |
| --- | --- | --- |
| Toda la carpeta de Bosque | Saca todas las etiquetas mal puestas de Bosque | Se van también sus robles y sauces, que estaban bien, y las plantas que solo crecen en Bosque |
| Los 70 helechos «enferma» de Bosque | Saca las mal puestas de esa celda | Se van también los que sí estaban enfermos |
| Los que alguien miró y estaban mal | Solo saca los malos que se miraron | Hay que mirar los 70 |

Las tres pueden servir. La primera parece la más segura y es la que más esconde: si había algo que solo mandaba Bosque, el modelo deja de verlo, y otro grupo se rompe. Por eso, después de apartar, **se vuelve a medir cada grupo**, no solo el que estaba mal.

## Guardar lo apartado con su motivo

Lo apartado va a otro archivo, con una columna más:

| Foto | Fuente | Grupo | Etiqueta | Motivo |
| --- | --- | --- | --- | --- |
| B-214 | Bosque | Helechos | enferma | Celda con 17 de 20 hojas miradas sin manchas |

- **Se puede volver atrás.** Si alguien revisa la foto y estaba enferma, vuelve.
- **El motivo dice qué se vio**, no quién tiene la culpa. «Ataque de Bosque» no es algo que se haya visto.
- **La planilla original no se toca.** Es la única forma de averiguar después qué pasó.

## Entrenar de nuevo y comparar

Se entrena sin lo apartado y se prueba con **los mismos casos** que antes. La tabla final tiene tres columnas: antes del problema, con el problema y después de la revisión.

La regla se decide mirando los datos de entrenamiento. Si se prueban veinte reglas y se elige la que mejor da en la prueba, la prueba ya no es una sorpresa y el número sale mejor de lo que es. Si cambiaste la regla después de ver el resultado, anotalo.

## Qué no ve esta revisión

Comparar fuentes encuentra una fuente distinta de las demás. Se le escapan cosas:

- etiquetas mal puestas **por igual** en todas las fuentes;
- pocas filas, repartidas;
- cambios de a pares: un sano marcado como enfermo y un enfermo marcado como sano dejan la cuenta igual;
- ejemplos con la etiqueta correcta, elegidos o retocados para que el modelo aprenda mal.

El NIST avisa que los ataques a casos elegidos son muy difíciles de frenar. Una revisión sin hallazgos dice «con estas miradas no encontramos nada», no «los datos están limpios».

Por eso hace falta también cuidar la puerta: que cada persona edite con su cuenta y solo donde le toca, y que quede un **historial** que diga quién cambió cada etiqueta y cuándo. El permiso baja la cantidad de gente que puede hacerlo; el historial permite averiguarlo.

## Ahora decidí vos

Sin ayuda. Cerro es la única carpeta con musgos: 45 fotos, todas «enferma». Se sortearon 10 y se miraron: 9 estaban enfermas y una, sana. Alguien propone apartar las 45, «porque ninguna otra fuente las confirma». Anotá qué harías. Lo vas a comparar en el chequeo.

## Para llevarte

- El total puede bajar poco mientras un grupo entero queda mal. Se mide cada grupo, con su margen.
- Una celda distinta es una pista. Antes de apartar, se lee.
- Se aparta lo justo, con su motivo, sin borrar nada. Después se vuelve a medir todo.
- La revisión encuentra algunas cosas. Los permisos y el historial cuidan lo que ella no ve.

> **Fuentes:** la dificultad de frenar los ataques a casos elegidos, los ejemplos con la etiqueta correcta y las medidas de acceso y de origen de los datos salen de los §§2.3.1 y 2.3.2 de [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), en inglés, contado con palabras propias. El control de versiones para saber quién cambió los datos está en el §4.3.1 de la [Guía 11](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf) de la AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El caso y las tablas son propios.
