# Un umbral antes de mirar

## Ninguna semana da cero

La empresa de mudanzas (caso ficticio) midió las tres semanas que siguieron a la base. En esas también se comprobó que el modelo andaba bien:

| Semana | Distancia de las palabras |
| --- | --- |
| 4 | 0,05 |
| 5 | 0,09 |
| 6 | 0,07 |

No había cambiado nada importante, y ninguna da 0. Es el azar: una semana piden más heladeras y otra, más sillones. Con pocos pedidos se mueve más; con muchos, menos.

Hace falta un **umbral**: desde qué distancia vale la pena avisar.

## Elegirlo con las primeras semanas

- **Muy bajo**, como 0,06, habría avisado en la 5 y en la 6 sin motivo. Si avisa siempre, nadie le hace caso.
- **Muy alto**, como 0,60, casi no molesta. Tampoco habría avisado cuando empezaron las clases, con 0,40.

La empresa anotó esta regla: más que la distancia más grande de esas semanas, y como mucho el doble. O sea, más que 0,09 y hasta 0,18. Eligió 0,15.

El doble no es una ley: es una manera simple de dejar aire. Tres semanas son pocas para saber cuánto se mueve esto solo, así que el umbral se revisa cuando haya más semanas buenas.

## Por qué no se miran las últimas

Alguien propone abrir todas las semanas y elegir el número «que mejor separa». Parece más preciso, y arruina la prueba. Si elegís el umbral mirando la semana que tiene que detectar, siempre vas a poder decir que la detecta. No sabrías qué va a pasar con la próxima.

Es la misma idea que escribir la señal para volver atrás antes de ver los datos: se elige con lo que ya pasó, se anota y recién entonces se aplica a lo nuevo. Si hay que cambiarlo, vale para las semanas que vienen.

## Un aviso no es una falla

Cuando empezaron las clases la distancia dio 0,40 y sonó el aviso. Alguien escribió: «El modelo empeoró, hay que sacarlo».

¿Empeoró? La distancia dice que los pedidos son otros. No dice que las respuestas estén mal. «Dos valijas y una mochila» puede ser nuevo y, aun así, el modelo manda el camión chico, que es el correcto.

La empresa sorteó 50 pedidos de esa semana, y una persona anotó qué camión correspondía sin ver lo que dijo el modelo. Falló en 2: un 4 %, con un intervalo del 95 % de 1,1 % a 13,5 %. En la muestra de prueba, antes de usarlo, también había fallado 2 de 50.

Fue un **falso aviso**: algo cambió, y en la muestra no se ve que el modelo ande peor. No quiere decir que mirar haya sido un error. Leer unos pedidos cuesta poco, y esta vez encontró una causa: los estudiantes. Lo que habría sido un error es apagar el modelo solo por la distancia.

Por eso cada aviso lleva una acción de su tamaño. Un aviso de las entradas pide **revisar**: ver qué palabras cambiaron y buscar respuestas conocidas.

## Para completar

En otra ciudad, la misma empresa midió 0,04, 0,10 y 0,08 en sus semanas buenas. Completá en papel:

> Con la misma regla, el umbral tiene que ser más que ¿…? y como mucho ¿…?. La semana siguiente da 0,26, y la muestra tiene 1 falla de 50. Avisó ¿…?, y lo que puedo decir del modelo es ¿…?.

Guardá tu respuesta: la vas a comparar en el chequeo.

> **Fuentes:** que hay que fijar una línea de base y desde qué desvío se revisa o se corrige está en §3.2.1 de [NIST AI 800-4](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-4.pdf). Solo enlace; contado con palabras propias. La regla del doble, el caso y los números son propios. El intervalo es el de Wilson, del [manual de estadística de NIST/SEMATECH, §7.2.4.1](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).
