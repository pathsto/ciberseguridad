# Dónde está la diferencia

## Las que decidieron igual no comparan nada

En el astillero, la misma persona decidió las 50 alertas dos veces: sola y con un agente. Sola acertó 38; con el agente, 45. Para saber de dónde salen esos 7 de diferencia se arma otra tabla, que mira las dos decisiones juntas:

| | Con el agente acierta | Con el agente se equivoca |
| --- | --- | --- |
| **Sola acierta** | 36 | **2** |
| **Sola se equivoca** | **9** | 3 |

En 36 aciertan las dos formas, y en 3 se equivocan las dos. Esas 39 no ayudan a elegir: con una forma o con la otra, salía lo mismo. Toda la diferencia está en las otras 11, donde **decidieron distinto**: 9 a favor del agente y 2 a favor de la persona sola. Y 9 − 2 = 7.

Como solo se puede cerrar o escalar, cuando deciden distinto una acierta y la otra no.

Esta idea es la base de la **prueba de McNemar**, que compara dos formas de decidir sobre los mismos casos. Mira solo esas dos casillas. Si las dos formas fueran igual de buenas, las diferencias tenderían a repartirse mitad y mitad.

## Leer esas once, una por una

La ventaja de quedarse con once es que se pueden abrir. Fijate de qué tipo son y qué error hay en cada una. En el astillero:

- las 9 a favor del agente son de **accesos**: 8 escaladas de más que evitó y 1 problema que la persona sola había cerrado;
- las 2 a favor de la persona sola son 2 problemas de **pagos** que con el agente se cerraron.

## Uno para completar

El criterio del astillero era «hasta 1 perdido, ninguno de pagos y hasta 10 de más». Sola, la persona perdió 1 y escaló 11 de más. Con el agente perdió 2 y escaló 3 de más.

Completá en tus notas: «Con el agente acierta… más. No cumple el criterio porque… Sola tampoco lo cumple, porque… Para los avisos de accesos, yo…».

## Pocas diferencias dicen poco

Con dos pagos perdidos alcanza para decir que no se cumplió «ninguno de pagos». No alcanza para saber qué parte de los pagos va a perder el agente. Son dos preguntas distintas: la primera la contesta el criterio, y la segunda pide más casos.

La página de Wikipedia que vas a leer da una referencia: con menos de seis casos en que decidieron distinto, ni siquiera todos a favor de la misma forma alcanzan para descartar el azar con la vara más usada. «Juntar más casos» también es una decisión.

## Con otra mezcla, otro orden

Un estudio de 2026 comparó cinco maneras de trabajar con tres modelos en dos redes con ataques distintos. Cada combinación recibió una nota de 0 a 1, F1, que junta qué parte de lo escalado era un ataque y qué parte de los ataques se escaló. Con uno de los modelos, la misma manera fue la mejor en la primera red, con 0,744, y la peor en la segunda, con 0,400.

El resultado de una comparación habla de esas alertas. Si el mes que viene llegan más de un tipo que el agente ve mal, el orden puede darse vuelta **sin que nadie haya cambiado nada**. Los resultados por tipo ayudan a preverlo; el total, no.

Antes del chequeo, tapá la tabla y decí cuáles de las cuatro casillas importan para elegir, y por qué.

> **Fuentes:** que se miran las dos casillas donde las pruebas difieren, y lo de menos de seis, adaptados de «Definition» en [McNemar’s test](https://en.wikipedia.org/wiki/McNemar%27s_test), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Los resultados del estudio, de los §§3.4, 4 y 5.1 de [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), de Tsegai y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y aplicación a una persona con y sin agente. El caso es propio.
