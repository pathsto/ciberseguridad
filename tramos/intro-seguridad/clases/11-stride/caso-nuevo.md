**Ayuda permitida:** Sin ayuda. Hoja nueva, a mano, con las lecturas y las filas anteriores cerradas.

# Los turnos de La Volea

## Un sistema que no viste (40 min)

**Caso ficticio.** La Volea alquila canchas de pádel. Este es su diagrama:

- **Entidades:** E1 Jugador, E2 Empleado, E3 Dueña, E4 Luz Norte (la empresa que maneja las luces).
- **Procesos:** P1 Reservas, abierto a cualquiera. P2 Gestión, con cuenta.
- **Data stores:** D1 Agenda, D2 Precios.

| Flujo | De → a | Datos |
|---|---|---|
| F1 | E1 → P1 | Nombre, teléfono, cancha y horario |
| F2 | P1 → E1 | Precios; horarios ocupados, con nombre y teléfono de quien reservó |
| F3 | P1 → D1 | La reserva |
| F4 | D1 → P1 | Reservas |
| F5 | D2 → P1 | Precios |
| F6 | E2 → P2 | Clave y cancelaciones |
| F7 | E3 → P2 | Clave y precios nuevos |
| F8 | P2 → D1 | Cancelaciones |
| F9 | D1 → P2 | Reservas del día |
| F10 | P2 → D2 | Precios nuevos |
| F11 | P2 → E2 | Reservas del día |
| F12 | P2 → E4 | Horarios con luz |
| F13 | E4 → P2 | Consumo de cada noche |

La dueña te cuenta:

> En la página se ve quién reservó cada horario, con el teléfono. Nadie hackeó nada: lo pusimos así para que la gente se cambie turnos.
>
> Los tres empleados entran con la misma cuenta, «mostrador», que les di yo. Sirve para cancelar. El sábado apareció cancelado un turno pago. El sistema dice «mostrador, 18:40». Los tres dicen que no fueron.
>
> Con esa cuenta no se pueden tocar los precios. El martes lo probé yo misma desde la cuenta «mostrador» y no me dejó.
>
> Luz Norte nos manda el consumo por internet, con TLS. Sabemos que son ellos porque el mensaje empieza con el nombre de la empresa.
>
> El domingo la página estuvo caída toda la mañana. Igual se jugó, porque cada noche imprimimos la agenda del día siguiente. Reservar, no pudo nadie.
>
> No sé si alguien puede cambiar la agenda sin pasar por los programas.

Entregá una lista de amenazas que la dueña pueda revisar sin preguntarte nada. Tiene que usar las seis categorías al menos una vez. Sumá una nota de cinco líneas que separe qué ya pasó, qué podría pasar y qué no se sabe.

Antes de abrir la referencia, anotá en cuántas filas esperás un «Sí». Después compará y explicá cada diferencia.

**Para retomar:** guardá tu versión y la corregida. En la entrega vas a contar qué criterio te hizo dudar.
