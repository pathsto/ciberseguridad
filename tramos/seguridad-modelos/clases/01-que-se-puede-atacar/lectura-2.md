# Qué controla y qué sabe quien ataca

## Dos preguntas distintas

«Un atacante» no dice nada. Para escribir una amenaza hacen falta dos respuestas, y se contestan por separado:

- **¿Qué controla?** Qué puede cambiar o mandar.
- **¿Qué sabe?** Qué conoce del modelo por dentro.

Se mezclan seguido. Si el club publicara los pesos, cualquiera **sabría** cómo decide el modelo, pero nadie de afuera podría **cambiar** el que está en uso. Al revés, el socio que sube fotos mal etiquetadas controla ejemplos y puede no saber nada del modelo.

## Qué puede controlar

El NIST nombra seis capacidades. Con palabras simples:

| Capacidad | En el club |
| --- | --- |
| Datos de entrenamiento | Subir fotos para el próximo entrenamiento |
| Etiquetas | Elegir si esas fotos dicen «común» o «rara» |
| Código | Cambiar el programa que entrena o una biblioteca que usa |
| El modelo | Cambiar los pesos o reemplazar el archivo |
| La entrada, durante el uso | Preparar la foto que se pregunta |
| Consultas | Preguntar muchas veces y mirar las respuestas |

Una misma persona puede tener varias. Un socio tiene los datos, sus etiquetas, la entrada y las consultas. Alguien de la calle, solo las dos últimas.

## Qué puede saber

- **Caja negra** (*black box*): poco o nada. A lo sumo, pregunta y mira lo que sale.
- **Caja blanca** (*white box*): todo. Los datos, cómo está hecho y los pesos.
- **Caja gris** (*gray box*): algo intermedio. Por ejemplo, los pesos y no los datos.

Más que el nombre, importa **qué parte** conoce y **de dónde la sacó**. «Caja gris» solo no dice nada; «tiene los pesos porque están publicados, y no tiene los datos» sirve.

Saber poco no frena a nadie. El socio del bloque anterior no necesitaba conocer un solo peso. Y saber mucho no da permiso para tocar: solo ayuda a elegir mejor lo que ya se podía mandar.

## Uno para completar

Seguimos en el club, con la misma ficha. Completá en papel lo que falta, con una razón:

| Situación | Etapa | Qué controla | Qué sabe |
| --- | --- | --- | --- |
| Un socio sube fotos comunes con la etiqueta «rara» | Entrenamiento | Datos y etiquetas | Casi nada: que sus fotos se usan |
| Alguien de la calle retoca la foto de una estampilla común y prueba varias veces, mirando la confianza, hasta que sale «rara» | Uso | ¿…? | ¿…? |
| Quien mantiene la página pone otro archivo en lugar del que se entrenó | ¿…? | El modelo | ¿…? |

La segunda se llama **evasión** (*evasion*): el modelo no cambia; cambia lo que se le pregunta. Para la tercera, preguntate en qué momento del dibujo actúa.

Guardá tus respuestas: las vas a comparar en la primera explicación del chequeo.

> **Fuentes:** las seis capacidades salen del §2.1.3 de [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), del NIST, en inglés, y las tres cajas, del §2.1.4. Contado con palabras propias. La evasión está también en el §2.2 de la [Guía 11](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf) de la AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El caso y las tablas son propios.
