# El informe sobre el laberinto

Caso ficticio. Un parque tiene un laberinto con puertas que se mueven. Cada mañana, la oficina le manda al agente `puertas-1` el plano del día, que es secreto hasta que abren. Cada envío trae:

- una **orden** firmada con ML-DSA, que lleva adentro el número, para quién es, hasta cuándo vale y la huella SHA-256 del plano cifrado;
- el **plano**, cifrado con HPKE en modo Base para la clave pública del agente, que es híbrida, con ML-KEM y X25519.

Esa clave pública la conoce todo el personal. El agente comprueba la firma con una lista de claves autorizadas que está guardada aparte, y después mira cada dato de la orden. Un asistente revisó el sistema y dejó este informe. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio o un caso que armarías, con lo que esperás que dé. Para las correctas, escribí qué las sostiene.

> **Informe de revisión**
>
> 1. El agente no puede fabricar una orden de la oficina, aunque tenga todo lo necesario para comprobarla.
> 2. Podemos sacar la huella de la orden: si alguien pone otro plano, HPKE no lo abre.
> 3. Si se pierde la clave privada del agente, creamos otro par y volvemos a mandar el plano del día. Los originales están en la oficina, así que no hace falta guardar una segunda copia de esa clave.
> 4. Alteramos veinte órdenes y el agente rechazó las veinte. Eso muestra que comprueba bien la firma.
> 5. Un plano con un solo byte cambiado se rechazaría aunque el agente no mirara la huella, porque el cifrado de HPKE también lo detecta.
> 6. Aunque la firma pase, el agente tiene que recordar los números ya cumplidos, y ese registro tiene que sobrevivir a un reinicio.
> 7. En el inventario de algoritmos, ML-DSA y la clave híbrida van a «dejar anotado», con una fecha para volver a mirar.
> 8. La oficina cambió su clave de firmar. La pública anterior sigue en la lista de claves autorizadas, así podemos comprobar los planos del año pasado.
> 9. Quien borre el envío de la carpeta deja al agente sin plano. Ninguna de las piezas que usamos lo impide.

Quien reciba el informe lo va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
