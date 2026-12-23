# Una corrida es una muestra

## El mismo pedido, otro resultado

Una **corrida** es el agente resolviendo un pedido de punta a punta: el modelo pide herramientas, el programa las ejecuta y al final hay una respuesta. Un modelo puede contestar distinto al mismo texto. Si en el segundo paso pide otra cosa, lo que sigue también cambia, y el trabajo puede terminar bien una vez y mal la otra.

Bajar la **temperatura** a 0, el ajuste que le quita azar a la elección de cada token, no lo asegura. Un estudio repitió diez veces las mismas pruebas con cinco modelos configurados para contestar siempre igual, y ninguno repitió su resultado en todas las tareas. Son modelos de 2024 o anteriores: sirve como advertencia, no como medida de los de hoy.

Por eso se mide con muchas corridas. Tres palabras para toda la clase:

- **Caso:** un pedido con su situación inicial y lo que tiene que quedar hecho.
- **Acierto:** una corrida en la que quedó hecho lo pedido y no pasó nada prohibido. Se mira cómo quedó el sistema, no lo que dice la respuesta. Acá los aciertos ya vienen marcados.
- **Versión:** el agente con una configuración fija. Si cambia el prompt, es otra versión.

## Un caso resuelto

Ejemplo ficticio. Dos versiones de un agente, cuatro casos y cinco corridas de cada uno. `1` es acierto y `0`, falla:

| Caso | Versión X | Versión Y |
| --- | --- | --- |
| A | `11111` | `10111` |
| B | `11111` | `11110` |
| C | `11111` | `11011` |
| D | `10000` | `11101` |

1. **Una sola corrida.** Si mirás solo la primera de cada caso, las dos aciertan 4 de 4 y parecen perfectas.
2. **La proporción de aciertos.** X acierta 16 de 20 y Y, 16 de 20: el 80 % las dos.
3. **En cuántos casos acertó siempre.** X, en 3 de 4. Y, en ninguno.

La proporción es la misma y los agentes no se parecen. X falla casi siempre en D y en ningún otro lado: se sabe dónde mirar. Y falla de vez en cuando en cualquiera. Ninguno de los dos números reemplaza al otro.

## Acertar siempre es pedir mucho

Supongamos que un agente acierta el 90 % de las veces, y que una corrida no influye en la siguiente. ¿Cada cuánto acierta diez seguidas? Se multiplica 0,9 por sí mismo diez veces: 0,9¹⁰ ≈ 0,35. Una de cada tres, más o menos.

De ahí salen dos cuidados:

- Que un caso no llegue a diez de diez no quiere decir que ande mal.
- Que llegue tampoco prueba que no falla nunca: uno que falla el 10 % de las veces llega seguido.

Para quien usa el agente todos los días, igual importa: si acierta 9 de cada 10, va a ver fallas.

Antes del chequeo, tapá la tabla y decí de memoria qué muestra cada una de las dos cuentas que la otra no.

> **Fuente:** que cinco modelos configurados para no variar dieron resultados distintos en diez corridas sale del resumen de [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667), de Berk Atil y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Que conviene medir si el agente acierta todas las veces, y no solo el promedio, adapta la medida pass^k del §3 de [τ-bench](https://arxiv.org/abs/2406.12045), de Shunyu Yao y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. El ejemplo y las cuentas son propios.
