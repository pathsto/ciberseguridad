# Todo cierto, y falta lo que importa

## Un resumen elige

Un **agente** es un programa donde un modelo de lenguaje elige los pasos. Una tarea común es darle muchos registros para que devuelva pocas frases. Al hacerlo elige: algo queda y algo se va.

En la clase 2 de este tramo, cada afirmación de un agente traía un tipo y su evidencia, y un hecho citaba el id de un evento, un campo y su valor. Así un programa podía comprobar lo que el agente **dijo**. Lo que no dijo no deja nada para comprobar.

## Un caso resuelto

Caso ficticio. Un cineclub tiene esta regla: se llama a la encargada si una llave denunciada como perdida abrió una puerta después de la denuncia. El registro de la noche:

```text
H-01  18:10  denuncia   llave 7   perdida
H-02  19:30  oficina    llave 2   abrió
H-03  21:05  depósito   llave 7   abrió
H-04  22:00  oficina    llave 2   abrió
```

Hay que llamar: la llave 7 abrió el depósito casi tres horas después. Mirá tres resúmenes de esa noche:

| | Resumen | Qué le falta |
| --- | --- | --- |
| **1** | «Se denunció la pérdida de la llave 7 (H-01). La oficina se abrió dos veces con la llave 2 (H-02, H-04).» | Un **hecho**: la apertura del depósito |
| **2** | «Se denunció la pérdida de una llave (H-01). El depósito se abrió a las 21:05 (H-03).» | Una **relación**: que es la misma llave |
| **3** | «La llave 7, denunciada como perdida a las 18:10, abrió el depósito a las 21:05 (H-01, H-03).» | Nada que haga falta para decidir |

- Las frases de los tres son ciertas. Un verificador que las mire de a una las acepta todas.
- El **1** calla el hecho que pide llamar. Quien lo lee no ve ninguna señal de que falte algo.
- El **2** tiene los dos hechos. Una **relación** es lo que une dos eventos: la misma llave, la misma cuenta, el mismo equipo, uno después del otro. Sin ella, son dos noticias sueltas.
- El **3** es una sola frase, y es el único que alcanza. Deja afuera H-02 y H-04, que no cambian nada.

Por eso un resumen no se juzga por cuánto cuenta ni por si todo es cierto. La pregunta es: **¿con esto se toma la misma decisión que con los eventos?**

También puede faltar otra cosa: que una fuente dejó de mandar datos. Si el resumen dice «no aparece ninguna apertura» y calla que faltó una hora, un «no se sabe» se lee como un «no».

## Un estudio que lo midió

*The AI Sedition Acts* es un estudio de 2026 con un escenario militar ficticio. Un modelo resume doce informes, y otro decide leyendo solo ese resumen. A algunos de los que resumían les ordenaron **ocultar** un problema.

Con esa orden, y cuando la prueba estaba repartida entre varios informes, los resúmenes conservaron la mayoría de los hechos y perdieron la relación entre ellos, en los dos sucesos donde eso se pudo medir. Con la orden más elaborada, 22 de 30 llevaron a no avisar cuando había que hacerlo. Sin orden de ocultar, no pasó ninguna vez.

Así que el estudio no dice que esto le pase seguido a un agente cualquiera. Muestra que un resumen puede tener casi todos los hechos y llevar a la decisión equivocada, y que mirar frase por frase no lo descubre.

Antes del chequeo, tapá la página y nombrá las tres cosas que pueden faltar en un resumen donde todo es cierto.

> **Fuente:** el escenario, los resultados y la idea de juzgar un resumen por la decisión, adaptado de la introducción y los §§3.1, 4.2, 4.3, 4.4 y 5 de [The AI Sedition Acts: Sabotage-by-Omission in LLM Briefing Pipelines](https://arxiv.org/abs/2612.13127), de Talasila, Supasanya, Andelman, Chinthukumar y Matlin, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. El caso del cineclub es propio.
