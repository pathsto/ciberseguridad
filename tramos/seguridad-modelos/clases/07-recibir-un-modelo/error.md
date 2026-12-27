# El informe de marzo

Caso ficticio. En marzo, Irma Solano pidió otro modelo a una autora de afuera: ordena los juegos por edad. Pidió la versión 3.0. Le encargó a un asistente que resumiera los controles. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.** Una afirmación está equivocada si los datos la contradicen o si el motivo que da no alcanza para lo que concluye.

Estos son los datos, completos, y los controles están bien hechos:

| Cuándo | Control | Resultado |
| --- | --- | --- |
| Lunes | Primera bajada, comparada con el manifiesto que trajo adentro | Falta `edades.txt` |
| Martes | Segunda bajada, comparada con el manifiesto que trajo adentro | Todo coincide |
| Martes | Hash de ese manifiesto, contra el que muestra la página de la autora para la 3.0 | Iguales |
| Martes | El mismo hash, contra el que muestra la página para la 3.1 | Distintos |
| Martes | Instrucciones de `pesos.pkl`, con `pickletools`, hasta el final | Un `STACK_GLOBAL`, que busca `OrderedDict` en `collections`, y un `REDUCE` |
| Martes | Cabecera de `pesos.safetensors` | Tres grupos de números. El lector no la rechazó |

- La carpeta del martes tiene `pesos.pkl`, `pesos.safetensors`, `edades.txt` y `MANIFIESTO.txt`. Los tres primeros están en el manifiesto.
- `collections` viene con Python. `OrderedDict` es una clase de diccionario; llamarla crea uno.
- La página se abrió aparte, y la carpeta se bajó de otro sitio. La autora no publica una firma.
- Nadie cargó ningún archivo ni probó el modelo.

> **Modelo de edades: resumen de ingreso**
>
> 1. El lunes se supo que faltaba un archivo sin tener que cargar ninguno.
> 2. La carpeta del martes es la que la página de la autora muestra como versión 3.0.
> 3. El hash no coincide con el de la 3.1, así que alguien cambió la carpeta después de publicada.
> 4. Cargar `pesos.pkl` ejecuta una llamada, aunque sea a algo que viene con Python.
> 5. Que `pesos.pkl` tenga un `REDUCE` no alcanza para decir que es dañino.
> 6. Si alguien hubiera cambiado los pesos y rehecho el manifiesto, la comparación con el manifiesto de adentro lo habría mostrado.
> 7. El hash de la página agrega algo porque quien solo pudiera cambiar la carpeta no podría cambiarlo.
> 8. Los controles del martes salieron bien, y eso muestra que el modelo ordena bien los juegos.
> 9. Usar `pesos.safetensors` en lugar de `pesos.pkl` evita seguir las instrucciones del pickle, pero no dice si los números que trae sirven para ordenar los juegos de la red.

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, con el dato del caso, y **la prueba mínima** que lo mostraría: qué mirarías o qué probarías, y qué esperás ver. Para las correctas, escribí qué las sostiene.

Nélida va a decidir con este resumen: lo que no corrijas, lo va a dar por cierto.
