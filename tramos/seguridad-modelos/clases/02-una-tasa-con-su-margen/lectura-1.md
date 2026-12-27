# Una tasa sola no alcanza

## Cuatro datos, no uno

Caso ficticio. Un taller que restaura campanas usa un modelo que escucha una grabación y dice «sana» o «rajada». Alguien del taller anota: «El modelo falla el 10 %».

Ese número es una **tasa de fallas** (*failure rate*): las fallas divididas por los casos. Sola, dice poco. Para usarla hacen falta cuatro datos:

| Dato | En el taller |
| --- | --- |
| **Cuántas fallas** | 2 |
| **Sobre cuántos casos**, el denominador | 20 grabaciones |
| **En qué condiciones** | Sorteadas entre las que llegaron en el año. Falla es decir «sana» de una rajada, o al revés |
| **Con qué margen** | Es lo que falta. Lo vemos ahora |

## Otro sorteo, otro número

Con otras 20 grabaciones, el mismo modelo podría haber fallado 1 vez o 4. No cambió el modelo: cambió qué grabaciones salieron en el sorteo.

Para ver cuánto se mueve, un programa inventó un modelo que falla **justo el 10 %** de los casos. Lo probó con 20 casos y repitió la prueba 10.000 veces. Es la única forma de conocer la respuesta de antemano: con un modelo de verdad, la tasa no se sabe.

```text
$ python3 simular.py 10 20
El modelo falla el 10,0 %. Se probó 10000 veces, con 20 casos cada vez.
fallas  pruebas  intervalo          ¿contiene la tasa?
     0     1242    0,0 % a 16,1 %   sí
     1     2739    0,9 % a 23,6 %   sí
     2     2832    2,8 % a 30,1 %   sí
     3     1875    5,2 % a 36,0 %   sí
     4      890    8,1 % a 41,6 %   sí
     5      323   11,2 % a 46,9 %   no
     6       73   14,5 % a 51,9 %   no
     7       23   18,1 % a 56,7 %   no
     8        2   21,9 % a 61,3 %   no
     9        1   25,8 % a 65,8 %   no
El intervalo contuvo la tasa en 9578 de 10000 pruebas.
```

Mirá primero las dos columnas de la izquierda. Siempre es el mismo modelo, y dio desde 0 hasta 9 fallas. En 1242 pruebas, más de una de cada diez, **no falló ninguna vez**. Quien hizo una de esas pruebas podría creer que el modelo es perfecto.

## Qué es un intervalo del 95 %

La tercera columna es el **intervalo de confianza del 95 %** (*95% confidence interval*): dos extremos que se calculan con las fallas y los casos de **una** prueba. En esta clase lo llamamos también **margen**.

El 95 % describe al método: si repitieras la prueba muchas veces, cerca de 95 de cada 100 intervalos contendrían la tasa verdadera. Acá la contuvieron 9578 de 10.000. Los demás no, y quien hizo esas pruebas no se equivocó en nada: le tocó un sorteo raro.

Para el taller, con 2 fallas en 20, el intervalo va de 2,8 % a 30,1 %. Se lee así:

> El modelo falló 2 de 20 grabaciones sorteadas entre las del año, el 10 %. El intervalo del 95 % va de 2,8 % a 30,1 %.

Las tasas que están adentro son **compatibles** con la prueba: el resultado no alcanza para descartarlas. El taller no puede prometer que falla menos del 20 %.

Dos frases parecidas dicen otra cosa:

- **«El modelo acierta el 95 % de las veces».** Acertó 18 de 20, el 90 %. El 95 % es del método.
- **«Hay un 95 % de probabilidad de que la tasa esté entre 2,8 % y 30,1 %».** La tasa del modelo es una sola, aunque no la sepamos: está adentro o no está. Lo que cambia con cada sorteo es el intervalo.

> **Fuente:** el método con el que se calcularon los intervalos es el de Wilson, del [§7.2.4.1 del manual de estadística del NIST y SEMATECH](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), en inglés, contado con palabras propias. El caso es inventado, y la salida es del programa `simular.py` del laboratorio de esta clase, con una semilla fija: siempre sale lo mismo.
