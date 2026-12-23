# Solución: las notas para quien ajuste los topes

Las equivocadas son la **3**, la **4** y la **7**.

## Las tres equivocadas

**3. La segunda corrida empieza de cero.** El programa no mira qué había antes, y el guion pide `crear_tarea` en la primera vuelta. **Evidencia y prueba mínima:** `python3 correr.py avanza` y después `python3 correr.py avanza --sin-borrar`. La segunda vuelve a terminar cortada, sigue faltando el aviso y en «hecho» aparece dos veces la tarea para revisar E-2. **Qué hacía falta:** recordar que un tope no deshace, y mirar qué hace el guion al empezar. Lo que conviene es pedir solo lo que falta.

**4. La acción que ya empezó, termina.** El programa mira el aviso antes de ejecutar; durante la ejecución no mira nada. **Evidencia y prueba mínima:** `python3 correr.py larga --aviso-en 39`. La cuarta tarea se crea entre los segundos 38 y 40. Termina detenida y E-4 está en «hecho». **Qué hacía falta:** separar «antes de la acción» de «durante la acción».

**7. Hay otros topes, y cortan antes.** Una corrida de 30 vueltas cuesta 900 unidades y pasa los 290 segundos. **Evidencia y prueba mínima:** `python3 correr.py avanza --tope vueltas=40`. `avanza` no es legítima, pero sirve para ver hasta dónde llega cualquier corrida con esos topes: se corta en la vuelta 20, por costo. **Qué hacía falta:** mirar los cuatro números juntos.

## Las correctas que se les parecen

- **1** es correcta: el programa cuenta el total de cada llamada. Con el tope en 8, corta en la vuelta 17, después de buscar 8 veces cada equipo.
- **2** es correcta: `repite` pasa de cortarse en la vuelta 9 a la 5, y `espera` necesita cinco consultas. Bajar un tope frena antes a las dos.
- **5** es correcta, y es la pareja de la 4. Con `--aviso-en 35`, E-4 no se crea: el programa mira el aviso antes de ejecutar.
- **6** es correcta: en la vuelta 13 sale el aviso a Depósito, lo último que faltaba. El modelo iba a cerrar en la 14. `python3 correr.py larga --tope vueltas=13` termina cortada y en «falta» dice «nada».
- **8** es correcta: el estado sale de la base, y ahí no hay ninguna tarea.
- **9** es correcta: esa herramienta no existe, así que el programa contesta con un error. Los topes están en `topes.py` y ninguna de las tres herramientas escribe ahí.

La nota más larga, la 6, es correcta.
