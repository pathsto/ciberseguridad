# De dónde sale la coincidencia

Para comparar con tu cuenta de la lectura 1: 200 × 0,1 × 0,2 = 4.

## Cuatro lugares donde mirar

Dos revisores pueden fallar en los mismos casos porque comparten algo:

| Comparten | Ejemplo |
| --- | --- |
| **Lo que leen** | Los dos reciben el mismo resumen, y al resumen le falta un dato |
| **El modelo** | Es el mismo, o uno parecido |
| **La consigna** | A los dos se les pidió que no molestaran de noche |
| **El caso** | Es difícil para cualquiera: no hay ninguna señal a la vista |

Cambiar de empresa toca solo el segundo renglón. Si los dos leen el mismo resumen incompleto, ningún modelo puede ver lo que no está.

## Qué encontraron dos estudios

**Uno midió mucha coincidencia.** Un trabajo de 2025 comparó más de 350 modelos en preguntas de opción múltiple y en la lectura de currículums. En uno de los conjuntos de preguntas, cuando dos modelos se equivocaban en la misma, elegían la **misma respuesta equivocada** el 60 % de las veces; al azar habría sido un tercio. Los modelos más acertados coincidían más en sus errores, aunque fueran de empresas distintas.

**Otro encontró fallas que no coincidían.** Es de 2026 y trata de alertas de seguridad. Con un mismo modelo se probaron cinco maneras de trabajar sobre 225 alertas de ataque. A las cinco se les escaparon las mismas 26. En las demás, alguna acertó: una manera encontró 60 ataques que otra dejó pasar, y la otra encontró 35 que se le habían escapado a la primera.

No se contradicen. Son tareas y medidas distintas. En el primero hay varias respuestas equivocadas posibles. Con dos opciones, `escalar` o `cerrar`, si los dos fallan en un caso dijeron lo mismo: por eso acá contamos **en cuántos casos fallan los dos**. Ninguno de los dos estudios te dice cuánto coinciden **tus** revisores. Se mide.

## Cómo se busca la causa

1. **Juntá los casos compartidos** y mirá lo que leyeron los revisores.
2. **Abrí los registros originales** de esos mismos casos. ¿Qué hay ahí que no estaba en lo que leyeron?
3. **Compará con los demás.** Si lo que encontraste aparece igual en los casos que no se escaparon, no alcanza para explicar nada.
4. **Cambiá una sola cosa** y contá de nuevo. Si cambiás el modelo y lo que lee a la vez, no vas a saber cuál de los dos lo hizo.

Los tres primeros pasos dan una sospecha. El cuarto la pone a prueba.

## Uno para completar

Caso ficticio. En una cantera de mármol, dos revisores de empresas distintas leen la misma ficha de cada aviso. De 60 problemas, cada uno deja pasar 12. A los dos juntos se les escapan 9. En los nueve, la grúa se movió fuera de turno. La ficha no dice el turno. En los otros problemas, la ficha traía además otra señal.

Completá en tus notas: «Si las fallas fueran independientes, se les escaparían a los dos…. Son…. Sospecho que la causa es…, porque…. Para probarlo cambiaría… y dejaría igual…».

> **Fuentes:** los resultados sobre 350 modelos, del resumen, el comienzo del §3.2 y el §6 de [Correlated Errors in Large Language Models](https://arxiv.org/abs/2506.07962), de Kim, Garg, Peng y Garg. Los de las alertas, del §5.4 de [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), de Tsegai y Gao. Los dos con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. La tabla, los cuatro pasos y el caso son propios.
