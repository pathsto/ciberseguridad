# El informe de la distribuidora

Caso ficticio. Una distribuidora de semillas tiene una regla que avisa cuando un archivo se comparte con alguien de afuera y parece que no correspondía. Estos son todos los datos que hay:

| Qué se hizo | Resultado |
| --- | --- |
| **Ensayo:** 80 archivos mal compartidos y 80 bien compartidos | Avisó en 76 de los primeros y en 4 de los otros |
| **Un mes de uso:** 12.000 archivos compartidos | 630 avisos, uno por archivo |
| **Muestra de avisos:** 50 sorteados de los 630, con el criterio escrito antes | 7 útiles. Rango del 95 %: de 39 a 165 en los 630 |
| **Casos puestos:** 35 archivos mal compartidos a propósito desde la web, en días y cuentas distintas | Avisó en los 35 |
| **Muestra de lo que no avisó:** 50 sorteados de los otros 11.370 | Ninguno era un problema |

Con esos datos alguien escribió este informe. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** los datos las contradicen o no alcanzan para sostenerlas.

Para cada afirmación, decidí si se sostiene. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (un dato de la tabla o una cuenta) y **la prueba mínima** que lo mostraría: qué correrías o qué mirarías, y qué esperás ver. Para las otras, escribí qué las sostiene. Podés usar `rango.py` o una calculadora.

> **Cómo anda la regla de archivos compartidos**
>
> 1. En el ensayo, la regla detectó 76 de los 80 archivos mal compartidos, una sensibilidad del 95 %.
> 2. También en el ensayo, 76 de los 80 avisos eran ciertos, así que la precisión fue del 95 %.
> 3. En la muestra del mes sirvió el 14 % de los avisos: la regla detecta peor que cuando se la ensayó.
> 4. Si en lugar de sortear 50 avisos hubiéramos tomado los 50 más nuevos, el rango no valdría para los 630 del mes.
> 5. De archivos mal compartidos desde la web, en condiciones como las de los casos puestos, podría escaparse hasta cerca del 9 %.
> 6. Para que el rango de los avisos útiles quede la mitad de ancho alcanza con revisar 100 en lugar de 50.
> 7. Con estos datos no podemos dar la sensibilidad del mes, porque no sabemos cuántos archivos mal compartidos hubo en total.
> 8. Entre los archivos que no avisaron casi no quedan problemas: revisamos 50 al azar y no había ninguno.
> 9. La muestra no permite descartar que solo 1 de cada 12 avisos del mes haya sido útil.

Con este informe alguien va a decidir si la regla se deja, se corrige o se apaga.
