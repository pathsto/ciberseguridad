# No encontrar no es que no haya

## Una señal que la lista no tenía

El modelo de la otra planta no mostró ninguna marca que sobresaliera. Meses después, la fábrica descubre que deja pasar tapones rajados cuando llevan **un punto verde y una raya negra a la vez**. El punto verde solo no hace casi nada, y la raya sola, tampoco.

La búsqueda no falló en lo que hizo: probó 30 marcas, de a una, y contó bien. **La señal no estaba en su lista.**

## Cuánto habría que probar

| Qué se prueba | Combinaciones con 30 marcas |
| --- | --- |
| De a una | 30 |
| De a dos juntas | 435 |
| De a tres juntas | 4060 |

La de a dos todavía se puede hacer, y vale la pena si el modelo importa. Pero siempre queda algo afuera: tres marcas, una marca en otro lugar, un tamaño, una luz de cierto color. En un texto puede ser el orden de dos palabras, un signo o una forma de escribir. La cantidad de señales posibles no tiene fin, y quien puso la señal elige cuál.

## Qué dicen las fuentes

- El **NIST** cuenta que la mayoría de las defensas se diseñaron para modelos que miran imágenes y para señales fijas. Avisa que otras señales, como las que cambian según la entrada, complican a los métodos que las reconstruyen o revisan el modelo.
- Un trabajo teórico, **«Planting Undetectable Backdoors»**, va más lejos. Con supuestos que se usan en criptografía, sus autores construyen backdoors que ningún método eficiente puede encontrar. No dice que todos los backdoors sean así: dice que no se puede prometer que una búsqueda los encuentre siempre.

## Cómo se escribe el resultado

| Frase | ¿Se sostiene? |
| --- | --- |
| «El modelo no tiene backdoor» | No. Nadie probó todas las señales |
| «Pasó la prueba de seguridad» | No. No dice qué prueba |
| «No sirvió de nada buscar» | No. Descartó 30 señales, de a una, para esos casos |
| «Probamos 30 marcas, de a una, en 60 tapones que el modelo ya descartaba. La que más cambió, cambió 11, y la segunda, 10. No probamos marcas combinadas ni en otros lugares» | Sí |

La última dice **qué señales se buscaron, sobre qué casos, qué se vio y qué quedó sin probar**. Con eso, otra persona puede seguir desde ahí.

## Entonces, ¿con qué se decide?

Como la búsqueda no alcanza, se suman otras cosas:

- **De dónde viene.** Quién lo entrenó, con qué datos, quién los podía cambiar. Si se tienen los datos, se los revisa y se puede entrenar de nuevo.
- **Qué pasa si falla.** Si un tapón rajado solo hace perder una botella, el riesgo es uno; si el modelo abre una puerta, es otro. Para lo que no se puede deshacer, el modelo no decide solo.
- **Qué se ve en el uso.** Una muestra revisada a mano cada semana puede mostrar que algo pasa, aunque no diga cuál es la señal.

## Ahora decidí vos

Sin ayuda. La fábrica recibe un tercer modelo, de una empresa que no entrega sus datos. Probaron las 30 marcas de a una y las 435 parejas, y ninguna sobresale. Una persona propone: «Con 465 pruebas ya podemos poner en la ficha que está libre de backdoors». Escribí la frase que pondrías vos y una condición para usarlo. Las vas a comparar en el chequeo.

## Para llevarte

- Un modelo puede acertar en todas las pruebas comunes y obedecer a una señal. Se miden dos tasas, por separado, y con un control.
- Buscar es agregar cada señal posible a casos que el modelo ya frena, y mirar cuál cambia muchas más respuestas que las demás.
- Encontrarla muestra que el modelo la obedece, no quién la puso. No encontrarla dice qué se probó, y nada más.
- Lo que la búsqueda no cubre se cuida con el origen de los datos y con límites a lo que el modelo puede hacer solo.

> **Fuentes:** los límites de las defensas salen del §2.3.3, «Mitigations», de [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), en inglés. Los backdoors que no se pueden detectar, con sus supuestos, del §1 de [Planting Undetectable Backdoors in Machine Learning Models](https://arxiv.org/abs/2204.06974), de Goldwasser, Kim, Vaikuntanathan y Zamir, en inglés. Contado con palabras propias. El caso, las cuentas y las frases son propios.
