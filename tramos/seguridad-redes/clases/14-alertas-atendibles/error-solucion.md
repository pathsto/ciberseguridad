# Solución: el parte de las 15:10

Las equivocadas son la **4**, la **6** y la **9**.

## Las tres equivocadas

**4. `allowed` habla del sensor, no del servidor.** Quiere decir que esa regla no bloqueó el pedido. **Evidencia:** W02 muestra que `web` contestó 404, y E03 dice que ahí no hay WordPress. **Prueba mínima:** buscar en `web.csv` los pedidos de `203.0.113.60`. Si alguno tuviera un 200, habría que mirarlo. No hay ninguno. **Qué hacía falta:** preguntarse quién escribió cada campo y sobre qué.

**6. Lo que guarda un equipo no es lo que manda.** **Evidencia:** los renglones F33 a F57 traen direcciones, horas y bytes. La conexión va al puerto 443 y ningún archivo muestra el contenido. **Prueba mínima:** preguntarle a Celeste y mirar en `oficina` qué programa abrió esa conexión y qué archivos leyó. Podrían ser contratos o un video. **Qué hacía falta:** separar lo que está en juego, que justifica atenderlo ya, de lo que pasó.

**9. La copia existe, pero no espera hasta mañana.** **Evidencia:** T03 dice que a las 16:00 la copia diaria pisa la anterior, y E02, que hay lugar para una sola. Si nadie la pausa, va a guardar los archivos ya cambiados. **Prueba mínima:** mirar si la copia de las 16:00 está pausada y abrir un plano de la copia de las 13:41. Tendría que abrirse. **Qué hacía falta:** leer la primera mitad, que es cierta, y buscar qué puede cambiarla.

## Las que se sostienen y se les parecen

- **1** compara cinco datos con el calendario. F04 trae 6,48 GB y se esperaban unos 6,5. **2** hace lo mismo y no se deja llevar por el número.
- **3** es correcta: T04 le pone fecha al arreglo, no lo da por hecho.
- **5** se parece a la 6. Se queda en lo que suman los siete renglones de ida, y el último llega a las 15:09:59.
- **7** es correcta: el texto lo escribió quien hizo el pedido, y en el calendario no hay una prueba así.
- **8** dice cuenta y dirección, que están en R03 a R11. No dice que lo hizo Nélida.
- **10** sale de E06: la máquina trabaja con el plano ya cargado. Apagarla sería otra cosa (T05).
