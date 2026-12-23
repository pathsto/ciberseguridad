# Solución: el informe de la distribuidora

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Que sirva una parte menor de los avisos no dice que la regla detecte peor.** **Evidencia:** en el ensayo la mitad de los archivos estaba mal; en el mes, muchos menos. Con la misma regla del ensayo, que avisa por error en 4 de 80, el 5 %, los 12.000 archivos del mes dan cerca de 600 avisos por error aunque no haya empeorado nada. La tabla trae unos 540: 630 menos el 14 %. **Prueba mínima:** calcular los avisos esperados con 95 % y 5 %. Con unos 90 archivos mal compartidos da 86 ciertos y 596 por error: una precisión del 13 %. Es lo que se vio. **Qué hacía falta:** no comparar dos precisiones medidas con distinta tasa base. Además, «detectar» es cosa de la sensibilidad, y la muestra de avisos no la mide.

**6. El doble de trabajo no achica el rango a la mitad.** **Evidencia:** con 50, el rango va de 6,2 % a 26,2 %: 20 puntos. Con 100 y la misma proporción:

```text
$ python3 rango.py 14 100 630
14 en 100, sorteadas de 630: 14,0 % de la muestra
rango del 95 %: de 53 a 136 en las 630
en porcentaje:  de 8,4 % a 21,6 %
```

Son 13 puntos. **Prueba mínima:** correr `rango.py` con 28 útiles en 200: da de 10,3 % a 18,6 %, 8 puntos. Hace falta cerca del cuádruple; acá un poco menos, porque 200 ya es buena parte de los 630. **Qué hacía falta:** acordarse de la tabla de la lectura 2, donde el ancho baja a algo menos de la mitad al pasar de 20 a 80.

**8. Cincuenta sorteados y ningún problema dejan lugar para cientos.** **Evidencia:** el tope es cerca de 3 ÷ 50, el 6 %, y el 6 % de 11.370 son más de 600 archivos. Es más que todos los avisos útiles del mes. **Prueba mínima:**

```text
$ python3 rango.py 0 50 11370
0 en 50, sorteadas de 11370: 0,0 % de la muestra
rango del 95 %: de 0 a 659 en las 11370
en porcentaje:  de 0,0 % a 5,8 %
```

**Qué hacía falta:** pasar el porcentaje a cantidad de archivos. Un 6 % suena a poco hasta que se multiplica. Ojo: tampoco está probado que haya cientos. No se sabe.

## Las que se sostienen y se les parecen

- **1** y **2** dan el mismo 95 % por casualidad. La 1 divide por 80 archivos mal compartidos. La 2 divide por 76 + 4 = 80 avisos. Son dos ochentas distintos.
- **4** es correcta: los más nuevos no se sortearon entre todos. Podrían ser de una semana rara.
- **5** se parece a la 8, porque las dos parten de cero fallas. La 5 da un tope, 3 ÷ 35 = 8,6 %, y dice para qué casos vale.
- **7** es correcta. El ensayo dio una sensibilidad, pero con archivos elegidos. Del mes se conocen los avisos, no los problemas.
- **9** es correcta: 1 de cada 12 es el 8,3 %, unos 52 de 630. Está adentro del rango, que empieza en 39. No descartarlo no es decir que sea lo más probable.
