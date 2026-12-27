# El recorrido de un modelo

## Un modelo se puede tocar en varios lugares

Caso ficticio. Un club filatélico tiene un modelo que mira la foto de una estampilla y dice «común» o «rara». Alguien del club dice: «Corre en un servidor con clave, así que nadie lo puede tocar».

La clave cuida un solo lugar. Un modelo se hace con ejemplos: durante el **entrenamiento**, un programa los recorre y va ajustando números, los **pesos**. Los pesos se guardan en un archivo. Después, otro programa carga ese archivo y contesta. Quien cambia los ejemplos cambia lo que el modelo aprende, sin entrar al servidor.

El **modelo de amenazas** (*threat model*) de un modelo es una tabla que dice qué hay que cuidar, dónde lo pueden tocar, quién y con qué daño. Ojo con la palabra: acá «modelo» quiere decir dos cosas. Uno es el programa que clasifica estampillas; el otro, la descripción de lo que puede salir mal.

## Tres etapas

Para ordenar la tabla, esta clase usa tres etapas:

| Etapa | Qué hay | Qué se puede tocar |
| --- | --- | --- |
| **Entrenamiento** | Los ejemplos, sus etiquetas y el programa que entrena | Lo que el modelo aprende |
| **Guardado** | El archivo con los pesos, desde que termina el entrenamiento hasta que se carga | Qué modelo se usa |
| **Uso** | Las preguntas que llegan y las respuestas que salen | Lo que contesta en ese momento |

El NIST, el instituto de estándares de Estados Unidos, usa dos: entrenamiento y despliegue, que es el uso. Acá sumamos el guardado porque suele cuidarlo otra persona y con otro control.

## Un caso resuelto

La ficha del club dice:

- **Datos.** Cualquier socio sube fotos y elige la etiqueta.
- **Entrenamiento.** Una vez por mes, con todas las fotos nuevas. Nadie las revisa.
- **Archivo.** Está en el servidor. Solo lo puede leer y cambiar quien mantiene la página. El club no lo publica y no quiere que se copie.
- **Uso.** Cualquiera sube una foto en la página, las veces que quiera, y ve la categoría y la confianza, un número que dice cuán segura es la respuesta para el modelo.
- **Después.** Si la respuesta es «rara», la página reserva una cita con la tasadora, que el club paga.

1. **Dibujo el recorrido**, desde los datos hasta lo que pasa con la respuesta:

   ```text
   fotos con etiqueta → entrenamiento → archivo → modelo en uso → categoría → cita con la tasadora
                                                        ↑
                                             foto de quien pregunta
   ```

2. **En cada paso anoto quién puede tocarlo.** Las fotos con etiqueta: cualquier socio. El archivo: quien mantiene la página. La foto de la pregunta: cualquiera.
3. **Sigo la respuesta hasta el final.** Un «rara» equivocado no es solo una palabra mal puesta: el club paga una cita de más.
4. **Escribo la primera amenaza.** Un socio sube fotos de estampillas comunes con la etiqueta «rara». Etapa: entrenamiento. Desde el mes que viene, el modelo puede dar por raras estampillas comunes.

La frase del club hablaba del servidor. El socio nunca lo tocó: le alcanzó con el primer paso del dibujo. Cambiar los ejemplos para que el modelo aprenda mal se llama **envenenar los datos** (*data poisoning*).

## Dos cuidados

- **El ataque y el daño pueden caer en etapas distintas.** El socio actuó en el entrenamiento y el error se ve en el uso, semanas después. En la tabla va la etapa donde actuó.
- **Que un modelo reciba algo no quiere decir que aprenda de eso.** La foto que alguien sube para preguntar entra en el uso. Solo llega al entrenamiento si el programa la guarda y la suma a los ejemplos. Eso lo dice la ficha.

Antes del chequeo, tapá la tabla y nombrá de memoria las tres etapas.

> **Fuentes:** que el envenenamiento ocurre en el entrenamiento y sus efectos suelen verse en el uso sale del §2.2 de la [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), versión 2.0, de la AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen y ejemplos propios. Las dos etapas del NIST, del §2.1.1 de [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), en inglés, contado con palabras propias. La etapa de guardado, el caso y el dibujo son propios.
