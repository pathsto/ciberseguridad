# El informe de las herramientas

**Caso ficticio.** Un club presta herramientas. Un programa marca los pedidos que parecen falsos y los frena un día, hasta que alguien los revisa. Si un pedido falso no se frena, la herramienta no vuelve. Los pedidos llegan por teléfono o por la web, y el programa no recibe por dónde llegó cada uno. Después se comprobaron los 300 pedidos, uno por uno, y ese resultado es seguro:

| Por teléfono | Frenado | No frenado | Total |
| --- | --- | --- | --- |
| Falso | 30 | 10 | 40 |
| Real | 6 | 54 | 60 |
| Total | 36 | 64 | 100 |

| Por la web | Frenado | No frenado | Total |
| --- | --- | --- | --- |
| Falso | 15 | 5 | 20 |
| Real | 18 | 162 | 180 |
| Total | 33 | 167 | 200 |

Alguien escribió este informe. Las tablas están bien. **Tres de las nueve afirmaciones están equivocadas:** los números las contradicen.

> **Cómo trató el programa a cada grupo**
>
> 1. De los pedidos falsos, el programa frenó la misma parte por teléfono y por la web.
> 2. Un pedido real corrió el mismo riesgo de que lo frenaran en los dos grupos: 10 %.
> 3. Por teléfono, 5 de cada 6 pedidos frenados eran falsos.
> 4. Por la web, 3 de cada 4 pedidos frenados eran falsos.
> 5. Aunque el riesgo sea el mismo, por la web hubo más pedidos reales frenados: 18 contra 6.
> 6. Por la web se escaparon 5 falsos y por teléfono, 10: por la web el programa los encuentra mejor.
> 7. El programa no sabe por dónde llegó cada pedido: que haya más o menos falsos no cambia cuánto vale una marca.
> 8. Las tablas muestran cuántos errores le tocaron a cada grupo, y no alcanzan para saber si alguien quiso perjudicar a uno.
> 9. En total, 24 pedidos reales esperaron un día por un error del programa: 6 por teléfono y 18 por la web.

Para cada afirmación, decidí si se sostiene. Para cada una equivocada, escribí **la evidencia que la refuta** (las celdas que usaste) y **la cuenta más corta** que lo muestra, con el resultado que esperás antes de hacerla. Para las otras, anotá qué celdas las sostienen.
