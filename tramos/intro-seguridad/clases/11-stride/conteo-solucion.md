# Referencia: el recorrido

**Caso ficticio: La Hornalla.**

| Tipo | Cuántas hay | Preguntas por cada una | Total |
|---|---|---|---|
| Entidades externas | 5 | 2 | 10 |
| Procesos | 3 | 6 | 18 |
| Data stores | 3 | 3 | 9 |
| Flujos | 18 | 3 | 54 |
| **Total** | | | **91** |

De los 13 flujos que cruzan un límite salen 39 preguntas. Los otros cinco (F5, F6, F7, F17 y F18) suman 15.

**Qué se pierde al mirar solo los cruces.** Quedan sin preguntar los otros cinco flujos y todas las piezas: por ejemplo, qué pasa si D1 se pierde o quién puede cambiar D3. Empezar por los cruces es una forma razonable de recortar el trabajo. Hay que decir qué quedó sin mirar.

**91 preguntas no son 91 amenazas.** Muchas filas se repiten y otras no aplican. En los tramos que siguen vas a trabajar 18: las seis de P2, las tres de D1, las tres de F12 y seis sueltas. Es un recorte para esta clase, no una afirmación sobre qué importa más.

## Las seis frases

| Frase | Lugar | Categoría | Por qué |
|---|---|---|---|
| a | E3 | Spoofing | Usa la identidad del cocinero. Se anota en la pieza imitada, no en P2. |
| b | P1 | Denial of service | La página es P1. Los pedidos guardados siguen igual; falta el servicio. |
| c | — | No es una amenaza | Es una medida. Falta escribir qué podría pasar sin ella. |
| d | E4 | Repudiation | Falta con qué mostrar quién lo hizo. Va en quien podría negarlo. |
| e | F1 | Information disclosure | El dato viaja y lo conoce otra persona. C10 dice que ese camino usa TLS: la pregunta tiene respuesta, y la fila queda igual. |
| f | — | No es una amenaza de STRIDE | Ella tiene permiso para escribir su dirección. Es un error de carga: importa, y se atiende de otra manera, por ejemplo con una pantalla para confirmar. |

## Diferencias frecuentes

| Si te pasó esto | Mirá esto |
|---|---|
| Pusiste a en P2 | Es el programa que recibe la clave. La regla de la clase anota la pieza imitada. |
| Pusiste d como Tampering en D2 | Que alguien cambie un precio sin permiso es otra fila, y vale. Esta frase habla de no poder mostrar quién fue. |
| Sacaste e porque hay TLS | Un control responde la pregunta; no la borra. |
| Pusiste f como Tampering | Tampering es un cambio sin permiso. Si otra persona cambiara esa dirección, sí. |
