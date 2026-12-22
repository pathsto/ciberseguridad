# Referencia de Patitas

**Caso ficticio.** Son 7 piezas y 11 flujos. Siete de los 11 cruzan al menos un límite.

![Diagrama con dos cajas de línea cortada. L1, Programas de la veterinaria, encierra P1 Turnos, D1 Agenda, P2 Historias y D2 Fichas. L2, Médicas con cuenta, está dentro de L1 y encierra P2 y D2. Quedan afuera E1 Dueño, E2 Laboratorio y E3 Médica. Los flujos F1 a F11 están en la tabla.](img/veterinaria.svg)

**Piezas.** E1 Dueño de la mascota. E2 Laboratorio, con su carpeta. E3 Médica, con su equipo. P1 Turnos. P2 Historias. D1 Agenda. D2 Fichas.

**Límites.** L1 encierra lo que controla la veterinaria: P1, P2, D1 y D2. L2 encierra lo que se usa con cuenta: P2 y D2. D2 va adentro porque solo la usa P2. D1 queda afuera de L2 porque también la usa P1, abierto a cualquiera.

| Flujo | De → a | Datos | Cruza |
|---|---|---|---|
| F1 | E1 → P1 | Nombre, teléfono, mascota, motivo, horario | L1 |
| F2 | P1 → E1 | Horarios libres, confirmación | L1 |
| F3 | P1 → D1 | Turno completo | — |
| F4 | D1 → P1 | Horarios ocupados | — |
| F5 | D1 → P2 | Turnos del día: nombre, mascota, motivo | L2 |
| F6 | P2 → E2 | Número de muestra | L1 y L2 |
| F7 | E2 → P2 | Resultado del análisis | L1 y L2 |
| F8 | P2 → D2 | Notas y resultados | — |
| F9 | D2 → P2 | Fichas | — |
| F10 | E3 → P2 | Usuario y contraseña; notas | L1 y L2 |
| F11 | P2 → E3 | Turnos del día y fichas | L1 y L2 |

**Preguntas abiertas.** Dónde se guardan las cuentas y qué programa las comprueba. De dónde sale el número que recibe el contador: hasta saberlo, la hoja impresa no entra en el diagrama. De dónde saca P2 el número de muestra que envía en F6: ninguna flecha de entrada lo nombra.

## Los tres criterios que hacían dudar

- **El laboratorio está en el edificio y queda afuera.** Es otra empresa, con su propio equipo. Compartir la dirección no le da a la veterinaria el control.
- **La carpeta de resultados no es un data store (D).** Guarda datos, pero la controla el laboratorio. Para este diagrama es parte de E2.
- **La médica en su casa no necesita otro límite.** F10 y F11 cruzan L1 y L2 desde el consultorio o desde lejos. Cambia el camino, no quién escribe ni qué cuenta usa.

## Una nota posible

Preguntaría primero por **F7**: un resultado que manda otra empresa entra en la zona de las médicas y termina en la ficha. Pediría constancia de cómo se comprueba que viene del laboratorio y que corresponde a esa muestra. Después, por **F5**: el motivo lo escribió alguien sin cuenta y aparece en la pantalla de una médica. Pediría la parte del diseño que dice cómo se muestra ese texto. No sé si hoy falta algún control: ninguna constancia lo dice.

Otra elección también vale si nombra el cruce, el dato y la constancia. F10, por ejemplo, se justifica porque no se sabe dónde están las cuentas.
