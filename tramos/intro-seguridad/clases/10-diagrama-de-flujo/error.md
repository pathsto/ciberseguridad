# La revisión de la florería

## Diez afirmaciones (20 min)

**Caso ficticio.** La florería Azahar pidió revisar el diagrama de su página de encargos. Estas son las constancias:

- **A.** La clienta manda desde su celular el ramo elegido, una dedicatoria, su nombre y la dirección de entrega. La página le devuelve el número de encargo y el horario. Viaja por internet, con TLS.
- **B.** El programa de encargos guarda todo en la lista de encargos. Lee los importes en la lista de precios.
- **C.** El programa de encargos le manda al servicio de fletes el número y la dirección, y recibe el horario de entrega. El servicio es de otra empresa. Su oficina está en el fondo del mismo local.
- **D.** La florista entra al programa de taller con su cuenta. El programa lee de la lista de encargos el número, el ramo y la dedicatoria, y se los muestra. No lee la dirección ni escribe en ninguna lista.
- **E.** Los dos programas y las dos listas están en una computadora que administra la florería. El límite L1 encierra las cuatro piezas. El límite L2, adentro de L1, encierra solo el programa de taller.
- **F.** No consta quién cambia los precios.

El informe de revisión tiene **cuatro errores**:

1. La lista de encargos es un data store: la escribe el programa de encargos y la leen los programas que la necesitan.
2. El servicio de fletes va adentro de L1, porque su oficina está en el mismo local que la computadora.
3. La clienta queda afuera de L1, aunque use una página que hizo la florería.
4. El flujo de la clienta al programa de encargos no cruza L1, porque viaja por un canal con TLS.
5. La lista de precios no tiene entrada dibujada, y corresponde anotarlo como pregunta abierta.
6. La dedicatoria cruza L2 cuando el programa de taller lee el encargo.
7. La dirección cruza L2 en ese mismo flujo, porque forma parte del encargo guardado.
8. El programa de encargos es un proceso: recibe datos, los guarda y pide el horario del flete.
9. El servicio de fletes recibe la dirección por una flecha que sale de la lista de encargos.
10. La florista cruza L1 y L2 al ingresar su cuenta, aunque trabaje en el local.

Antes de ver la referencia, elegí los cuatro números. Para cada uno escribí la constancia que lo refuta, la frase corregida y qué cambia en el dibujo. Después defendé dos afirmaciones que dejarías como están, con su constancia.
