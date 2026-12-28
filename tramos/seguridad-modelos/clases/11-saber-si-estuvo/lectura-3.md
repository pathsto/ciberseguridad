# Mostrar menos, guardar menos

## Suavizar

El modelo de la asociación de inquilinos (caso ficticio) cuenta fichas. «La mancha verde del pasillo» aparece una sola vez, y terminó en abogada. ¿Cuánto pesa esa única ficha? Depende de un número que se suma a todas las cuentas para que ninguna quede en cero:

| Se suma | Abogada | Trámite | Diferencia |
| --- | --- | --- | --- |
| 0,01 | 1 + 0,01 = 1,01 | 0 + 0,01 = 0,01 | 101 veces |
| 8 | 1 + 8 = 9 | 0 + 8 = 8 | 1,1 veces |

Con 0,01, una sola ficha decide casi todo. Con 8, casi no se nota. Sumar un número más grande se llama **suavizar** (*smoothing*). El costo: también pesan menos las pistas buenas, y el modelo puede acertar menos.

## Devolver solo la categoría

Otra idea es que el modelo conteste «abogada» y nada más. Ahí **no hay sorpresa para ordenar ni umbral que elegir**. Queda una regla más tosca: acusar a cada ficha que el modelo acierta.

En una prueba, esa regla descubrió a 300 de 500 que estaban y acusó por error a 240 de 500 que no. Se informan los dos números. «Descubrió a 300» suena peor que las 90 de Norte, y no lo es: con 240 errores, ser acusado dice poco.

Tampoco es una protección completa. El NIST nombra ataques que trabajan solo con las categorías. Y quien usa el modelo pierde algo: ya no ve cuándo duda.

## Frenar una cuenta no es frenar todas

Suavizar baja la confianza en general. Quien lo sabe puede hacer **otra cuenta**: preguntar por la ficha de Rosa, cambiar solo «la mancha verde del pasillo» por algo que nadie escribió nunca y mirar si la confianza cambia. Si cambia, el modelo conocía esa frase.

Es la idea de probar una defensa contra quien la conoce. «Esta cuenta ya no descubre a nadie» dice eso, y nada más.

## Dos caminos que van a la causa

**Que no entre.** La frase única es lo que deja el rastro. Si para elegir la ayuda alcanza con una lista de motivos, los escritos con palabras propias no hacen falta en el entrenamiento.

**Privacidad diferencial** (*differential privacy*). Es una forma de calcular, o de entrenar, que pone un tope: el resultado tiene que ser casi igual con la ficha de una persona y sin ella. Limita cuánto puede revelar esa ficha, también con cuentas que todavía no se inventaron. No es gratis: cuanto más estricto es el tope, más utilidad se pierde. Y no impide sacar conclusiones que saldrían igual sin los datos de esa persona. Acá solo la nombramos.

## Cuándo estar ya es el daño

El dueño no aprendió nada de la salud, la plata ni la familia de Rosa. Aprendió que consultó a una asociación de inquilinos. Con eso puede decidir no renovarle el contrato.

La pregunta que lo detecta: **¿qué tienen en común todas las personas de estos datos, y a quién no se lo contarían?** El NIST da un ejemplo médico: un estudio de pacientes con una enfermedad rara. Estar en esos datos ya dice que la persona la tiene.

## Ahora decidí vos

Sin ayuda. La asociación entrenó la versión 3, suavizada. Se probó con 500 fichas que estaban y 500 que no:

- con la primera cuenta y 5 errores, se descubre a 6 de 500;
- cambiando el motivo de la consulta, se descubre a 70 de 500 con 4 errores;
- acierta la ayuda en 402 de 500 fichas nuevas; la anterior, en 410.

Alguien escribe: «Con la versión 3 ya no se puede saber quién consultó. Hoy la ponemos en la página». Anotá qué escribirías vos: qué está probado, qué no, y qué harías antes. Lo vas a comparar en el chequeo.

## Para llevarte

- La confianza de un modelo puede revelar que una ficha estuvo en sus datos. Quien pregunta ya tiene la ficha.
- Se mide con pocos errores: a cuántas se descubre acusando por error a 1 de cada 100. El promedio puede esconder a esas personas.
- Suavizar o mostrar solo la categoría cambia lo que se ve. Que una cuenta falle no prueba que otra también.
- A veces, estar en los datos ya es el daño. Eso se decide antes de entrenar.

> **Fuentes:** el ejemplo de la enfermedad rara y los ataques con solo la categoría están en §2.4.2 de [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), de Apostol Vassilev y otros. Qué promete la privacidad diferencial, qué no impide y su costo están en §§2.1 y 2.2 de [NIST SP 800-226](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf), de Joseph P. Near y otros. Solo enlaces; contado con palabras propias. El caso y los números son inventados.
