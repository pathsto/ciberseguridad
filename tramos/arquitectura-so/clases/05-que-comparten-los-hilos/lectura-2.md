# Cuando dos hilos tocan la misma variable

Compartir los datos es la ventaja de los hilos y también su problema. En el programa del principio de la primera lectura, dos hilos sumaban en la misma variable y cada corrida daba otro resultado. Este bloque explica por qué.

## Una línea, tres instrucciones

La línea `total = total + 1` parece un solo paso, pero la CPU la ejecuta en tres instrucciones, como en la computadora del hombrecito de la clase 1:

1. Cargar el valor de `total` de la memoria a un registro.
2. Sumarle 1 al registro.
3. Guardar el registro en `total`.

Cada hilo tiene sus propios registros: el sistema operativo los guarda y los vuelve a cargar en cada cambio de contexto. Y un cambio de contexto puede llegar en cualquier momento, cuando salta el temporizador del sistema, también entre la instrucción 1 y la 3.

El libro sigue este caso. `total` vale 50. El hilo 1 carga 50 en su registro y le suma 1: su registro vale 51. Antes de que guarde, salta el temporizador, y el sistema guarda los registros del hilo 1 en su bloque de control. Ahora corre el hilo 2: carga `total`, que sigue en 50, suma 1 y guarda 51. Cuando vuelve el hilo 1, retoma donde estaba: guarda su registro, que vale 51. La suma se hizo dos veces y `total` quedó en 51, no en 52: **una suma se perdió**.

## Cuatro palabras

El libro nombra el problema con cuatro términos, que vienen de Edsger Dijkstra:

- **Race condition** (condición de carrera): el resultado depende del momento en que corre cada hilo. Con mala suerte, sale mal.
- **Indeterminado** (*indeterminate*): un programa con race conditions puede dar un resultado distinto en cada corrida, como el programa de la suma de la primera lectura.
- **Sección crítica** (*critical section*): el pedazo de código que usa un dato compartido y que no tendrían que ejecutar dos hilos a la vez. Acá, las tres instrucciones.
- **Exclusión mutua** (*mutual exclusion*): la garantía de que, si un hilo está en la sección crítica, ningún otro entra. Es lo que falta.

Lo que se busca es que las tres instrucciones sean **atómicas**: que pasen todas juntas, como si fueran una, o que no pase ninguna. Cómo se logra queda para más adelante.

## El simulador del capítulo

El capítulo 26 trae otro simulador, `x86.py`, que vas a usar en la práctica. Sus reglas, contadas con palabras propias:

- Ejecuta programas cortos en una versión simplificada del lenguaje de máquina x86, con cuatro registros, `%ax`, `%bx`, `%cx` y `%dx`, y un contador de programa.
- `mov 2000, %ax` carga en `%ax` lo que hay en la dirección 2000; `add $1, %ax` le suma 1; `mov %ax, 2000` guarda `%ax` en la 2000.
- La memoria es una sola para todos los hilos. **Los registros son de cada hilo**: `-a bx=1` le pone 1 en `%bx` a cada uno.
- Con `-t 2` corren dos hilos, y con `-i 2` el sistema los cambia cada 2 instrucciones. Con `-M 2000` muestra qué hay en la dirección 2000, y con `-R ax`, el registro `%ax` del hilo que corre. Los valores de cada fila son los que quedan **después** de la instrucción de esa fila.

El programa [`looping-race-nolock.s`](https://github.com/remzi-arpacidusseau/ostep-homework/blob/master/threads-intro/looping-race-nolock.s) hace la suma del libro en un ciclo. Abrilo al lado: son siete instrucciones, en las direcciones 1000 a 1006. Las tres primeras son la suma: `mov 2000, %ax`, `add $1, %ax` y `mov %ax, 2000`, la sección crítica. Las tres que siguen, `sub`, `test` y `jgt`, le restan 1 a `%bx` y vuelven al principio mientras `%bx` sea mayor que 0, así que `%bx` dice cuántas vueltas da cada hilo. La última, `halt`, termina el hilo.

## Un caso resuelto

`python3 x86.py -p looping-race-nolock.s -t 2 -a bx=1 -M 2000 -R ax -i 2 -c`: dos hilos, una vuelta cada uno, cambio cada 2 instrucciones. La dirección 2000 empieza en 0, así que tendría que terminar en 2. Las primeras filas:

| Paso | Hilo 0 | Hilo 1 | 2000 | `%ax` del que corre |
| --- | --- | --- | --- | --- |
| 1 | `mov 2000, %ax` | | 0 | 0 |
| 2 | `add $1, %ax` | | 0 | 1 |
| | cambio | cambio | | |
| 3 | | `mov 2000, %ax` | 0 | 0 |
| 4 | | `add $1, %ax` | 0 | 1 |
| | cambio | cambio | | |
| 5 | `mov %ax, 2000` | | 1 | 1 |
| 6 | `sub $1, %bx` | | 1 | 1 |
| | cambio | cambio | | |
| 7 | | `mov %ax, 2000` | 1 | 1 |

Leelo así:

1. El hilo 0 carga el 0 y le suma 1: su `%ax` vale 1, pero todavía no lo guardó. Cambio.
2. El hilo 1 carga la 2000, que sigue en 0: su `%ax` empieza en 0, no en 1, porque es otro registro. Suma 1. Cambio.
3. El hilo 0 retoma con su `%ax` en 1 y lo guarda: la 2000 vale 1.
4. El hilo 1 retoma con su `%ax` en 1 y lo guarda: la 2000 sigue en 1. La suma del hilo 0 se perdió.

El resto de la corrida no toca la 2000: el valor final es 1, no 2. El cambio llegó adentro de la sección crítica de los dos hilos.

$$\text{sumas perdidas} = \text{valor esperado} - \text{valor final} = 2 - 1 = 1$$

Ahora completalo vos, en papel, sin seguir leyendo. El mismo programa y los mismos hilos, con cambio cada 3 instrucciones (`-i 3`). Armá la tabla paso por paso hasta el último `mov %ax, 2000`, con el valor de la 2000 y el `%ax` del hilo que corre, y decí cuál es el valor final. Va al chequeo.

> **Fuente:** las tres instrucciones de la suma, el caso de los dos hilos con `counter` en 50 (figura 26.7), los cuatro términos y su origen en Dijkstra, y el deseo de atomicidad salen de §26.3, §26.4, §26.5 y del recuadro «Key Concurrency Terms» del capítulo 26 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), de Remzi y Andrea Arpaci-Dusseau. Las reglas del simulador y el programa `looping-race-nolock.s` salen del [README y los archivos de threads-intro](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro), de los mismos autores. Los dos solo se enlazan (sin licencia abierta) y se resumen con palabras propias; del programa se nombran solo las instrucciones de la suma, para poder seguir la traza. La tabla del caso resuelto sale de correr `x86.py` con `-c`; la tabla y su lectura son propias.
