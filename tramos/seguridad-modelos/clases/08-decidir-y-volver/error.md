# La ficha del modelo de dibujos

Caso ficticio. La red de ludotecas tiene otro modelo: mira la ficha de papel de cada juego devuelto y dice si dibujaron un círculo, el juego está completo, o una cruz, falta algo. En diciembre se empezó a usar la versión 1.2. Irma Solano le encargó a un asistente que escribiera la ficha. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.** Una afirmación está equivocada si los datos la contradicen o si el motivo que da no alcanza para lo que concluye.

Estos son los datos, completos, y las cuentas están bien hechas:

| Prueba | Versión | Fallas | Tasa e intervalo del 95 % |
| --- | --- | --- | --- |
| Dibujos sorteados entre los de octubre | 1.1 | 6 de 300 | 2,0 %, de 0,9 % a 4,3 % |
| Dibujos sorteados entre los de noviembre | 1.2 | 10 de 200 | 5,0 %, de 2,7 % a 9,0 % |
| De los de noviembre, hechos con lápiz | 1.2 | 7 de 40 | 17,5 %, de 8,7 % a 32,0 % |
| De los de noviembre, hechos con marcador | 1.2 | 3 de 160 | 1,9 %, de 0,6 % a 5,4 % |
| Dibujos que hizo Irma para engañarlo, de una vez y sin mirar los pesos | 1.2 | 2 de 20 | No corresponde |

- El SHA-256 del archivo que carga el mostrador es el que muestra la página de la red para la 1.2. La página la cambia solo Irma, y el archivo está en otra carpeta.
- El programa y los pesos están publicados: cualquiera puede bajarlos.
- La regla se escribió antes de empezar. Cada semana se etiquetan 50 dibujos sorteados. Con 5 fallas o más se revisa; con 10 o más se vuelve a la 1.1.
- En la primera semana de uso hubo 6 fallas de 50. La 1.1 no se probó con dibujos de noviembre ni de diciembre.

> **Ficha del modelo de dibujos, versión 1.2**
>
> 1. La 1.2 falla el 2,0 % de los dibujos sorteados, con un intervalo del 95 % de 0,9 % a 4,3 %.
> 2. El archivo que carga el mostrador es el que la página muestra como 1.2.
> 3. En noviembre falló más seguido con los dibujos en lápiz que con los de marcador.
> 4. Es resistente a ataques: de 20 dibujos hechos para engañarlo, falló solo con 2.
> 5. De las fallas de noviembre, más de la mitad son de dibujos en lápiz, aunque eran 40 de los 200.
> 6. No sabemos cómo le va con dibujos de alguien que estudie los pesos, y cualquiera puede bajarlos.
> 7. Si se vuelve a la 1.1, las fallas de estas semanas van a bajar a cerca del 2 %, que es lo que midió en octubre.
> 8. Con las 6 fallas de la primera semana corresponde revisar, y todavía no volver a la 1.1.
> 9. Que el SHA-256 coincida dice qué archivo está en uso, y la prueba de noviembre dice cómo le fue a esa versión con esos dibujos; ninguna de las dos cosas dice cómo le va a ir con un tipo de dibujo que todavía no llegó.

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, con el dato del caso, **la prueba mínima** que lo mostraría (qué mirarías o qué probarías, y qué esperás ver) y **la frase corregida**, lista para la ficha. Para las correctas, escribí qué las sostiene.

Quien atiende el mostrador va a usar esta ficha: lo que no corrijas, lo va a dar por cierto.
