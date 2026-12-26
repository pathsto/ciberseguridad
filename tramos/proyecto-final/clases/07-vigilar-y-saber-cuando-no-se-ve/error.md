# La semana vigilada de otra persona

**Ayuda permitida:** sin ayuda.

Caso ficticio. Una cooperativa que alquila kayaks puso dos reglas sobre sus registros. Alguien las midió con una semana de registros inventados y entregó un resumen. Esto es **todo lo que se sabe**, y es cierto:

1. La semana tiene 168 horas y tres fuentes: ingresos, base y agente. Cada fuente manda una señal por hora. En ingresos y en el agente están las 168. En la base faltan seis, las del miércoles de 14 a 19.
2. Hay 2.300 renglones: 2.294 se leyeron y 6 se rechazaron. Están guardados con su motivo, y nadie los miró.
3. La regla K1 busca en la base, por la traza, cada reserva que el agente anotó con `bien`. Si no la encuentra, avisa. Si a esa hora faltaba la señal de la base, contesta `no se sabe`.
4. La regla K2 avisa cuando una cuenta falla cinco veces en diez minutos y después entra.
5. Antes de medir se escribió un tope de tres por día. El día con más avisos tuvo tres, contando los `no se sabe`.
6. Los registros traían ocho problemas para K1 y cinco para K2. K1 avisó siete veces, las siete ciertas, y contestó tres `no se sabe`: uno era el octavo problema y los otros dos, reservas normales. K2 avisó seis veces y cuatro eran ciertas.
7. Después de ver las respuestas, K2 pasó de cinco fallos a seis. Se midió otra vez con los mismos registros: cuatro avisos, los cuatro ciertos. No se midió con otros.
8. Antes de ese cambio, alguien falló cinco veces con una cuenta de prueba en el sistema de la cooperativa y entró. K2 avisó. No se hizo ninguna otra prueba en el sistema.

El resumen dice esto. **Cuatro de las nueve frases están equivocadas:** contradicen lo que se sabe, o dan por comprobado algo que nadie comprobó.

> **Una semana de vigilancia**
>
> 1. Ningún día se pasó el tope que se había fijado.
> 2. En esta semana de registros, K2 con seis fallos no tuvo ningún aviso por error.
> 3. El miércoles de 14 a 19 lo que dijo el agente coincidió con la base, porque K1 no dio ningún `avisa` de esas horas.
> 4. Los renglones leídos y los rechazados dan el total.
> 5. K2, tal como quedó, avisó en el sistema de la cooperativa cuando se la probó.
> 6. De K1 se sabe que avisa en registros inventados, y falta verla avisar en el sistema.
> 7. Los seis renglones rechazados no cambian el resultado, porque son muy pocos.
> 8. El cambio en K2 le va a sacar los avisos por error también en las semanas que vienen.
> 9. K1 no acusó al agente por los renglones que le faltan a la base.

Para cada una, decidí si está bien. Si está equivocada, escribí **el dato que la refuta o que falta**, **la prueba mínima** que lo resolvería, y corregila con el menor cambio posible. Si está bien, anotá qué datos la sostienen.
