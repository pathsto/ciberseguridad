# Quién lo hace el lunes

Para comparar con tus notas de la lectura 2: al cerrar la segunda pasa a «propone», porque 7 llega a 6 y no a 10. Después de la tercera sigue en «propone», porque va una sola semana buena y hacen falta dos. La cuarta da 3 y corta la cuenta. Vuelve a «solo» al cerrar la sexta, con 2 y 1.

## Por tarea, no todo junto

Un mismo agente suele hacer varias cosas, y no todas se rompen a la vez. Si resume la alerta y además le pone prioridad, un dato mal interpretado puede dar vuelta la prioridad, mientras el resumen, que copia el dato tal como llegó, sigue bien.

Por eso cada tarea lleva su cuenta y sus umbrales. Apagar todo porque falló una parte tira trabajo que servía. Dejar todo porque el promedio da bien esconde la que falla.

## Lo que ya decidió

Cuando salta el umbral, el cambio rige para adelante. Queda lo de atrás: las decisiones que se aplicaron **entre que empezó la falla y el aviso**.

- **Si se sabe cuándo y dónde empezó**, se revisan las de esa fuente desde ese momento. Las de la muestra son unas pocas: las demás siguen sin mirar.
- **Si no se sabe**, se revisan por lo menos las posteriores al último recuento normal, y se prueban algunas anteriores: una muestra tranquila no asegura que no hubiera empezado ya.

Se empieza por las que más daño hacen si están mal. En una cola de alertas, las que quedaron abajo.

## La práctica se conserva

«Lo hacemos a mano» supone que hay alguien que puede. Un capítulo del libro de Google sobre operación de sistemas trata el problema de las guardias demasiado tranquilas: quien pasa mucho tiempo lejos de los sistemas puede confiarse de más o de menos, y lo que no sabe aparece recién en un incidente. Proponen que cada persona haga guardia al menos una o dos veces por trimestre, y ejercicios.

¿Usar IA hace perder la práctica? Dos estudios sobre endoscopistas, quienes hacen las colonoscopias, dan resultados distintos:

| | Budzyń y otros (2025) | Pedersen y otros (2026) |
| --- | --- | --- |
| Qué comparó | Colonoscopias hechas sin IA, antes y después de empezar a usarla | Antes de usarla, durante y después de sacarla |
| Qué contó | En cuántas se detectó un adenoma | En cuántas se detectó un pólipo de 5 mm o más |
| Resultado sin IA | Bajó de 28,4 % a 22,4 % | Sin cambio significativo |

Un pólipo es un bulto en la pared del intestino; un adenoma, un tipo de pólipo que puede volverse cáncer.

No son de seguridad, y miden cosas distintas. El primero es observacional: también pudo cambiar otra cosa. El segundo siguió a 13 endoscopistas, y **no encontrar un cambio significativo no prueba que no lo haya**. No cierran la discusión. Alcanzan para no dar por hecho ni que la práctica se pierde ni que se conserva sola: se comprueba con un ensayo.

## Un plan para seguir a mano

Un plan sirve si contesta cuatro cosas:

1. **Quién** puede hacer la tarea, con nombre, y quién si esa persona falta.
2. **Cuántas entran** en las horas que hay, y qué se hace primero.
3. **Qué pasa con las que no entran**: quedan anotadas como «sin mirar». No vuelven al agente que se acaba de frenar.
4. **Cada cuánto se ensaya**: unas pocas alertas, sin ayuda y con reloj, aunque el agente ande bien.

## Para decidir sin ayuda

Caso ficticio. En un parque eólico, un agente traduce los avisos de las turbinas y les pone urgencia. El lunes, el recuento de la semana da: traducción, 1 distinta de 40; urgencia, 12. Los umbrales de las dos tareas son 6 y 10. Un cuaderno dice que el miércoles a las 9 una marca de turbinas cambió sus códigos, y las doce distintas son de esa marca. Llegan 100 avisos por semana. A mano, la urgencia lleva 6 minutos por aviso, y hay 8 horas. Anotá:

- **a)** qué nivel lleva cada tarea;
- **b)** qué decisiones hay que volver a mirar;
- **c)** cuántos avisos entran a mano y qué hacés con el resto.

## Para llevarte

- La seguridad que declara un agente no avisa que falla. Una muestra sorteada y resuelta sin ver su respuesta puede mostrarlo.
- Los tres umbrales se escriben antes: quitar permisos, dejar la tarea y volver, de a un escalón.
- Se decide por tarea, y se revisa lo que quedó decidido entre la falla y el aviso.
- Volver a mano pide gente que lo siga haciendo: se ensaya con el agente andando.

> **Fuentes:** las guardias demasiado tranquilas, en «A Treacherous Enemy: Operational Underload», del [capítulo 11 de Site Reliability Engineering](https://sre.google/sre-book/being-on-call/), de Google, CC BY-NC-ND 4.0: solo enlace y paráfrasis. [Budzyń y otros](https://doi.org/10.1016/S2468-1253(25)00133-5), sin licencia abierta: solo enlace y paráfrasis del resumen. [Pedersen y otros](https://doi.org/10.1055/a-2858-7084), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y síntesis del resumen. De los dos estudios leímos solo el resumen. El plan y el caso son propios.
