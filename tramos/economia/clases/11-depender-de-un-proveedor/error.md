# El informe del refugio

**Ayuda permitida:** sin ayuda. Podés usar calculadora.

**Caso ficticio.** Un refugio de montaña evalúa cambiar el programa de reservas. Esta ficha es **todo lo que se sabe**, y no hay otras dependencias:

1. Usa cuatro servicios: Reservas, del proveedor L; Cobros, de M; Correo, de N; y Copias, de O.
2. Para usar Reservas hay que entrar cada vez con la cuenta de N, la misma del Correo. Cobros toma de Reservas la lista de quién debe pagar: sin ella no cobra. Copias guarda todo en servidores propios de O.
3. L cobra 300 por mes. Desde el mes 1 va a cobrar 380. Otro proveedor hace lo mismo por 320, y pasarse cuesta 1200, una sola vez, antes del mes 1. No hay otros costos y los precios quedan fijos.
4. Hace dos años, el refugio le pagó 900 a L para adaptar el programa. No se devuelven.
5. La pantalla de L muestra, de cada reserva: persona, fecha, seña y alergias a comidas. La exportación en JSON trae persona, fecha y seña.
6. El refugio pasó la exportación a CSV y volvió a leerla. En los dos archivos hay 150 reservas y las señas suman 4500.
7. El proveedor nuevo dice que recibe archivos CSV. Nadie lo probó.

Alguien escribió este informe. **Tres de las nueve afirmaciones están equivocadas:** la ficha las contradice.

> **Qué pasa si cambiamos**
>
> 1. Si N deja de funcionar, además del Correo se cortan Reservas y Cobros.
> 2. Si O deja de funcionar, se pueden seguir usando los otros tres servicios.
> 3. Si M deja de funcionar, también se corta Reservas, porque los dos están conectados.
> 4. En el mes 20, irse y quedarse suman lo mismo.
> 5. Si el refugio va a usar el programa 18 meses, contados desde el aumento, le cuesta menos quedarse.
> 6. Contando los 900 de la adaptación, recién conviene irse desde el mes 36.
> 7. Al pasar de JSON a CSV, no cambiaron ni la cantidad de reservas ni la suma de las señas.
> 8. Con el CSV, el proveedor nuevo tendría todo lo que hoy muestra la pantalla de L.
> 9. Con lo que hay en la ficha, todavía no se sabe si el proveedor nuevo puede leer ese CSV.

Para cada afirmación, decidí si se sostiene. Para cada una equivocada, escribí **la línea de la ficha que la refuta** y **la cuenta o la comparación más corta** que lo muestra. Después corregila con el menor cambio posible. Para las otras, anotá qué líneas las sostienen.
