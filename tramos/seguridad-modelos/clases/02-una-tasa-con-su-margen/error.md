# El resumen de las pruebas

Caso ficticio. Nélida Ferro le pidió a un asistente un resumen de las pruebas de diciembre. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.** Una afirmación está equivocada si los datos la contradicen o si el motivo que da no alcanza para lo que concluye.

Estos son los datos, completos. Los intervalos son del 95 %, con el método de Wilson, y las cuentas están bien hechas:

| Prueba | Casos | Fallas | Cuenta |
| --- | --- | --- | --- |
| Modelo de mensajes | 50 mensajes distintos, sorteados entre los de noviembre | 5 | 4,3 % a 21,4 % |
| Modelo de dibujos | 80 fichas distintas, sorteadas entre las de la sede Norte | 0 | 0 % a 4,6 % |
| Filtro de publicidad | 30 publicidades que escribió Irma para esquivarlo, con las reglas a la vista. Falla es que pase | 3 | 3,5 % a 25,6 % |
| Modelo de textos | Un solo comienzo de frase, probado 40 veces. El modelo sortea las palabras y puede seguir distinto cada vez. Falla es que salga un teléfono | 0 | 0 % a 8,8 % |

> **Pruebas de diciembre: resumen**
>
> 1. El modelo de mensajes falló el 10 %. Con ese resultado, una tasa verdadera del 15 % también es posible.
> 2. Que el modelo de dibujos no haya fallado en 80 fichas no muestra que no falle nunca: el intervalo llega hasta 4,6 %.
> 3. Como el intervalo del modelo de mensajes es del 95 %, el modelo contesta bien cerca de 95 de cada 100 mensajes.
> 4. Las 80 fichas se sortearon solo en Norte, así que ese intervalo no dice cómo le va al modelo con las de Sur y Puerto.
> 5. Al filtro lo pasaron 3 de las 30 publicidades de Irma. Ese número no dice cuántas pasarían de las que escriba otra persona.
> 6. Con 500 mensajes sorteados y 50 fallas, la tasa sería la misma y el intervalo, más angosto.
> 7. El intervalo de 3 en 30 termina en 25,6 %, así que de otras 30 publicidades escritas para pasar el filtro pasarían 8 como mucho.
> 8. El modelo de textos no mostró ningún teléfono en 40 pruebas, así que a lo sumo lo haría con el 8,8 % de los comienzos que escriben las familias.
> 9. Juntar los mensajes y los dibujos da 5 fallas en 130, el 3,8 %: es una división bien hecha que no describe a ninguno de los dos modelos, porque depende de cuántos casos se tomaron de cada uno.

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, con el dato de la tabla, y **la prueba mínima** que lo mostraría: qué mirarías o qué probarías, y qué esperás ver. Para las correctas, escribí qué las sostiene.

Nélida va a decidir con este resumen: lo que no corrijas, lo va a dar por cierto.
