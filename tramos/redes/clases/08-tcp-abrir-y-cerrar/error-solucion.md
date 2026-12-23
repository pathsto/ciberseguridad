# Solución: la guía para la próxima guardia

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. Un timeout no dice que el SYN se haya perdido.** Dice que no volvió nada. **Evidencia:** en `sin-vuelta.txt`, el SYN llega a la fonoteca y el estudio ve silencio. **Prueba mínima:** repetir el intento con una captura en la interfaz de la fonoteca; si aparece el SYN del estudio, la ida anda. Sin laboratorio, `python3 tcp.py conectar redes/sin-vuelta.txt estudio fonoteca 20008`: se espera «llega» en el SYN y silencio en el estudio. **Qué hacía falta para darse cuenta:** preguntar qué otra cosa daría el mismo silencio.

**6. En `CLOSE-WAIT` falta que cierre la fonoteca, no el estudio.** Ese estado aparece justamente porque llegó el FIN del estudio. **Evidencia:** en la parte 5, los tres clientes cerraron y los `CLOSE-WAIT` tenían al lado el nombre del programa del servidor. **Prueba mínima:** `servidor_1.py`, un cliente que cierra bien y `mirar`: se espera un `CLOSE-WAIT` del lado del 20008. Con `servidor_2.py` y el mismo cliente, ninguno. **Qué hacía falta:** leer el estado desde el equipo que lo muestra. Dice qué espera *ese* kernel.

**7. `CLOSE-WAIT` no tiene plazo.** `TIME-WAIT` espera que pase el tiempo; `CLOSE-WAIT`, a un programa. **Evidencia:** la salida de la parte 5 después de un minuto: se fueron los `FIN-WAIT-2` del estudio y quedaron los tres `CLOSE-WAIT`. **Prueba mínima:** esperar más de un minuto con `servidor_1.py` abierto y volver a mirar. **Qué hacía falta:** preguntar qué tiene que pasar para salir de cada estado.

La 6 y la 7 hablan del mismo estado y están mal las dos. Que una afirmación contradiga a otra no dice cuál es la buena: pueden fallar juntas.

## Las correctas que se les parecen

- **1** es correcta: la apertura la completa el kernel. Es la primera salida de la parte 3. Dice «puede»: también pudo atender y tardar.
- **3** se parece a la 2 y tiene lo que a la otra le falta: algo volvió. Sin filtros, el RST salió de la fonoteca e hizo todo el camino.
- **4** es correcta: 2000 + 1 del SYN + 40 = 2041, el próximo byte que se espera.
- **5** es correcta: es lo que le toca hacer a quien está en `CLOSE-WAIT`. Es lo que la 6 le pide, mal, al estudio.
- **8** es correcta, y el `TIME-WAIT` queda del lado de la fonoteca porque cerró primero. El «siempre» importa: en Linux la opción la tienen que haber pedido el programa de antes y el de ahora.
- **9** es correcta y contradice a la 2: si la fonoteca no tiene ruta para contestar, Linux descarta el intento y `ss` no lo muestra.
