# Tres umbrales, escritos antes

Para comparar con lo que dijiste al final de la lectura 1: sorteadas, porque si no queda afuera lo que falla con aspecto normal; y sin ver la respuesta, porque si no la persona deja de ser una comparación aparte.

## Tres niveles

Un agente no está solo prendido o apagado. En esta clase, cada tarea tiene un **nivel**:

| Nivel | Qué hace el agente | Quién decide |
| --- | --- | --- |
| **solo** | Contesta, y su respuesta se aplica | El agente |
| **propone** | Contesta, y no se aplica nada hasta que alguien lo acepte | Una persona, en cada alerta |
| **a mano** | Contesta aparte, y nadie usa esa respuesta | Una persona, sin él |

Cambiar de nivel es cambiar lo que el programa le deja hacer, no pedirle que tenga más cuidado.

En «a mano» el agente sigue contestando aparte. Si se lo apagara del todo, no habría con qué saber si ya se puede volver a usar. La muestra sigue en los tres niveles.

## Tres umbrales

- **Quitar**: desde cuántas distintas pasa de «solo» a «propone».
- **Dejar**: desde cuántas pasa a «a mano».
- **Volver**: qué tiene que mostrar para **subir un escalón**. Por ejemplo, dos semanas seguidas con hasta 3 distintas.

Volver pide más que no estar mal: una semana buena puede salir por suerte. Y se sube de a un escalón: de «a mano» a «propone», no directo a «solo».

## Dónde poner el número

Se elige entre dos errores. Con un umbral bajo, salta en semanas en que no pasó nada. Con uno alto, deja pasar una semana mala. Una cuenta aproximada, para una muestra de 40:

| Avisa desde | Si nada cambió y salen distintas 1 de cada 20: algún aviso en ocho semanas | Si algo se rompió y salen distintas 1 de cada 4: avisa esa misma semana |
| --- | --- | --- |
| 3 | 96 % | casi siempre |
| 4 | 70 % | casi siempre |
| 6 | 11 % | 96 % |
| 10 | menos de 1 % | 56 % |

No hay un número justo. Depende de cuánto cuesta cada error. Si lo que se escapa no se puede deshacer, conviene avisar de más y revisar. Si cada aviso falso le saca un día a un equipo de dos personas, van a terminar por no hacerle caso.

## Por qué antes

Con la semana mala delante, siempre hay una explicación para esperar una más. Escrito antes, el umbral contesta solo: saltó o no saltó. Si después se ve que estaba mal puesto, se cambia **para las semanas que vienen**, y queda anotado por qué.

## Uno para completar

Caso ficticio. En una estación de trenes a vapor, un agente propone el tipo de cada aviso. En la muestra de 40 suelen salir 2 distintas. Sus umbrales: quitar desde 6, dejar desde 10, volver con dos semanas seguidas de hasta 2. Está en «solo». Las semanas dan 2, 7, 1, 3, 2, 1.

Completá en tus notas: «Al cerrar la segunda semana pasa a…, porque…. Después de la tercera sigue en…, porque…. Recién vuelve a… al cerrar la semana…».

> **Fuente:** dar más autonomía de a poco, evaluar en forma continua y retroceder cuando falla, adaptado de «Progressive deployment», en [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), de Australian Signals Directorate y otros organismos, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Los tres niveles, los umbrales, la tabla y el caso son propios. La cuenta supone que cada alerta de la muestra sale distinta por separado, siempre con la misma probabilidad.
