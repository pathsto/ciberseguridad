# Una ficha que no sorprende

## La asociación y su modelo

Caso ficticio. Una asociación de inquilinos entrenó un modelo con las fichas de las personas que la consultaron. Cada ficha tiene el barrio, los años que lleva en el alquiler, el motivo de la consulta y qué ayuda hizo falta: un trámite, una carta o una abogada.

El modelo recibe una ficha nueva, sin la última parte, y contesta cuánta **confianza** le da a cada tipo de ayuda: «trámite 70 %, carta 20 %, abogada 10 %». Nunca muestra una ficha de otra persona.

El dueño del departamento de Rosa conoce su barrio, sus años y su problema: la mancha verde del pasillo. También sabe que terminó con una abogada. Pone esos datos en el modelo, y el modelo contesta «abogada 98 %».

¿Rosa consultó a la asociación? Averiguarlo así se llama **inferencia de pertenencia** (*membership inference*): decidir si una ficha estuvo en los datos con los que se entrenó un modelo.

Fijate qué tenía y qué busca. **La ficha ya la tenía.** No le falta ningún dato de Rosa, salvo uno: si estuvo ahí.

## Por qué puede funcionar

Un modelo se ajusta a los ejemplos que vio. Si una ficha era rara, el modelo tuvo muy poco más que esa ficha para aprender qué contestar, y contesta con más seguridad que ante una parecida que nunca vio.

Esa seguridad se puede escribir como **sorpresa**, en bits: cuánto sorprende al modelo la respuesta verdadera.

| Confianza en la respuesta verdadera | Sorpresa |
| --- | --- |
| 100 % | 0 |
| 50 % | 1 |
| 25 % | 2 |

Cuanta más confianza, menos sorpresa. Las fichas que estuvieron suelen sorprender menos. «Suelen»: no siempre.

## Un número solo no alcanza

El 98 % de Rosa puede salir de haber visto su ficha. También puede salir de un caso muy común, en el que cualquiera acertaría. Hay que comparar con fichas que **seguro no estaban**.

La asociación puede hacer esa prueba con su propio modelo, porque sabe cuáles usó. Midió 8 que estaban y 10 que no:

| | Sorpresas, de menor a mayor |
| --- | --- |
| Estaban | 0,1 · 0,1 · 0,2 · 0,7 · 0,9 · 1,2 · 1,5 · 1,8 |
| No estaban | 0,3 · 0,6 · 0,8 · 1,0 · 1,1 · 1,4 · 1,6 · 1,9 · 2,2 · 2,6 |

## Elegir desde dónde se acusa

La regla es simple: se **acusa** a cada ficha con una sorpresa menor o igual que un **umbral**. Acusar es decir «esta estaba». Falta elegir el umbral, y se elige por los errores que se aceptan:

1. **Decidir cuántos errores.** La asociación acepta acusar por error a 1 de las 10 que no estaban.
2. **Ordenar las que no estaban** y contar hasta ahí. La primera es 0,3. Ese es el umbral: con 0,6 ya serían dos.
3. **Contar las que sí estaban** con 0,3 o menos: 0,1, 0,1 y 0,2. Son 3 de 8.

> Con un umbral que acusa por error a 1 de 10, se descubre a 3 de 8.

Los dos números van juntos. Con un umbral de 3 descubriría a las 8, y acusaría también a las 10 que no estaban.

En la práctica vas a pedir mucho más: 1 error cada 100.

> **Fuentes:** qué es la inferencia de pertenencia, y que se puede acusar cuando la pérdida, que acá llamamos sorpresa, queda por debajo de un umbral, están en §2.4.2 de [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), de Apostol Vassilev y otros. Solo enlace; contado con palabras propias. La asociación, Rosa y los números son inventados.
