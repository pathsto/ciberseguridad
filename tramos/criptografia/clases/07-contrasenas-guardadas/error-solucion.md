# Solución: cómo guardamos las contraseñas

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Una función lenta no salva a una contraseña de las más usadas.** Quien prueba empieza por esas. **Evidencia:** la última fila de tu tabla de la parte 3. Con 60 cálculos por segundo, las primeras cien candidatas llevan menos de dos segundos. **Prueba mínima:** dividir el puesto en la lista por los cálculos por segundo; se esperan segundos, no horas. **Qué hacía falta:** separar «cada prueba cuesta más» de «hacen falta muchas pruebas». Lo segundo depende de la contraseña.

**6. Sin la contraseña no se puede hacer un registro como el de un alta.** El programa de la noche tiene la función, el costo, el salt y el resultado viejo, y ninguno permite volver a la contraseña. **Evidencia:** `alta` pide la contraseña, y la tabla no la tiene. **Prueba mínima:** intentar escribir la llamada a `alta` para `tobias` usando solo lo que hay en `tabla`; falta un argumento. **Qué hacía falta:** preguntar de dónde sale cada dato del cálculo. De noche sí se puede **envolver** el resultado viejo, pero ese registro lleva dos pasos y tiene que decirlo: no queda igual que uno de hoy.

**8. La medición es de esa computadora, no de cualquiera.** La división está bien: 10.000.000 ÷ 60 son unas 46 horas. Lo que no se puede escribir es «a cualquiera» ni «por lo menos». **Evidencia:** tu medición sale de un programa que hace un cálculo por vez, y nada obliga a otra persona a usar una sola máquina ni un solo programa. En la solución de la práctica, hasta la misma computadora dio 46,6 y 58,2 por segundo en dos corridas. **Prueba mínima:** correr `medir.py` en dos terminales a la vez y sumar; si la máquina tiene más de un núcleo libre, se espera un total mayor que con una sola. **Qué hacía falta:** preguntar quién midió, con qué y haciendo cuántos cálculos a la vez.

## Las correctas que se les parecen

- **1** y **4** son dos usos correctos del salt: es público, y con salts distintos los resultados difieren aunque la contraseña sea la misma.
- **2** también hace una cuenta con la lista, como la 8. La diferencia es que cuenta **cálculos**, que no dependen de la máquina. Es lo que cuesta probar la lista entera contra todas.
- **5** es correcta: el bloqueo vive en la página, y quien tiene la copia no pasa por ella.
- **7** y **9** hablan de registros viejos, como la 6. La 7 es el orden correcto: primero comprobar, después cambiar. La 9 se cumple porque cada registro guarda su costo.
