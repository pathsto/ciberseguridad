# El parte del mariposario

Caso ficticio. Alguien preparó este parte con los archivos de tu práctica: la captura de las 13:20, el `conn.log` de Zeek y las dos series de las 13:40. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** la evidencia las contradice o no alcanza para sostenerlas.

Para cada afirmación, decidí si se sostiene. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (un número de paquete, un renglón o un campo) y **la prueba mínima** que lo resolvería: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Qué pasó en la red el 4 de noviembre**
>
> 1. En la captura de las 13:20, la boletería le mandó al registro 3.668 bytes en paquetes IP y recibió 388.
> 2. La captura da diez flujos con 60 segundos de silencio y nueve con 120, y en los dos casos suma 30 paquetes.
> 3. Zeek escribió seis renglones para lo que nuestro resumen cuenta en diez, y ninguno de los dos perdió paquetes.
> 4. La oficina abrió su conexión con el registro a las 13:20:03.200.
> 5. Las mediciones de `clima` no están llegando, porque nadie le contesta.
> 6. En las dos series, `puerto_origen` cambia en todos los renglones, así que no sirve para distinguirlas.
> 7. `10.8.1.37` intentó llegar a 24 puertos del registro, y en los renglones no hay ninguna respuesta.
> 8. Los doce equipos de la serie 1 no tuvieron respuesta porque el registro estaba apagado.
> 9. Para saber si lo de `10.8.1.37` estaba previsto hace falta un dato que los flujos no traen.

Con este parte alguien va a decidir qué equipo revisar primero.
