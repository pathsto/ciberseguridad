# Referencia: el diagrama

## Para comprobar cualquier diagrama

No hay un solo dibujo correcto. El tuyo sirve si pasa estos controles. Uno que falla te dice qué corregir.

| Pregunta | Si la respuesta es no |
|---|---|
| ¿Toda flecha tiene un proceso en al menos una punta? | Falta el programa que lee o guarda |
| ¿Cada flecha dice qué datos lleva, y no qué botón se toca? | Cambiá el rótulo |
| ¿Todo lo que sale de un proceso entró por otra flecha, lo escribió alguien o lo creó ese proceso? | Falta una flecha o una pregunta |
| ¿Dos tareas con distinto permiso están en procesos distintos? | Dividí el proceso, o explicá por qué va junto |
| ¿Cada empresa o persona que recibe datos aparece? | Agregala, con su flecha |
| ¿Cada flecha tiene su constancia? | Pasala a pregunta abierta |
| ¿Cada constancia se usó, o quedó al lado? | Leé las que sobran: suelen mostrar una pieza que falta |
| ¿Sigue sirviendo para el daño que te preocupa? | Dibujaste otra parte del sistema |

Entre seis y diez piezas es una guía para este proyecto. Con cinco también vale, si alcanza para seguir el dato.

## El ejemplo completo: Cordel Azul

**Caso ficticio.** Son 9 piezas y 12 flujos. Nueve de los 12 cruzan al menos un límite.

```mermaid
flowchart LR
  accTitle: Diagrama de flujo de datos de Cordel Azul
  accDescr: Tres entidades externas, E1 Chofer, E2 Vecino y E3 Empleada, quedan afuera del límite L1, Programas de la papelería. Adentro están P1 Consulta, P2 Carga, P3 Retiros, P4 Backup, D1 Paquetes y D2 Disco. Los flujos F1 a F12 están en la tabla que sigue.
  E1["E1 Chofer"]
  E2["E2 Vecino"]
  E3["E3 Empleada"]
  subgraph L1["L1 Programas de la papelería"]
    P1(["P1 Consulta"])
    P2(["P2 Carga · L3"])
    P3(["P3 Retiros · L2"])
    P4(["P4 Backup"])
    D1[("D1 Paquetes")]
    D2[("D2 Disco")]
  end
  E1 -->|F1| P2
  P2 -->|F2| D1
  P2 -->|F3| E2
  E2 -->|F4| P1
  D1 -->|F5| P1
  P1 -->|F6| E2
  E3 -->|F7| P3
  P3 -->|F8| E3
  D1 -->|F9| P3
  P3 -->|F10| D1
  D1 -->|F11| P4
  P4 -->|F12| D2
```

El dibujo a mano lleva también las cajas de L2 y L3. Acá están anotadas al lado de su proceso.

| Flujo | De → a | Datos | Constancia | Cruza |
|---|---|---|---|---|
| F1 | E1 → P2 | Usuario y contraseña; número, nombre, correo electrónico | R1 | L1 y L3 |
| F2 | P2 → D1 | Número, nombre, correo electrónico, código | R2 | L3 |
| F3 | P2 → E2 | Número y código | R2 | L1 y L3 |
| F4 | E2 → P1 | Número | R4 | L1 |
| F5 | D1 → P1 | Nombre y si llegó | R4 | — |
| F6 | P1 → E2 | Nombre y si llegó | R4 | L1 |
| F7 | E3 → P3 | Usuario y contraseña; código; «retirado» | R5, R6 | L1 y L2 |
| F8 | P3 → E3 | Número y nombre; hoja con nombre, número y código de todos los pendientes | R5, R9 | L1 y L2 |
| F9 | D1 → P3 | Pendientes: número, nombre, código | R5, R9 | L2 |
| F10 | P3 → D1 | «Retirado», día y hora | R5, R6 | L2 |
| F11 | D1 → P4 | Lista completa | R13 | — |
| F12 | P4 → D2 | Lista completa | R13 | — |

**Límites.** L1 encierra lo que la papelería controla: los cuatro programas, la lista y el disco (R14). L2 encierra P3, que se usa con la cuenta «retiros». L3 encierra P2, que se usa con «envíos». D1 queda afuera de L2 y de L3, porque también la usa Consulta, abierta a cualquiera.

**Preguntas abiertas.** Dónde se guardan las cuentas (R14). Si cambia la contraseña de «envíos» (R3). Qué se hace con la hoja al cierre (R10). Qué se hace si alguien perdió el código (R11). Quién más puede escribir en D1. Si lo que viaja hacia Consulta y Carga usa TLS: lo dijo la técnica y nadie lo probó (R15).

**Seguir el código de retiro.** Nace en P2. Va a D1 (F2) y al vecino (F3). De D1 pasa a P3 (F9), a la hoja (F8), y al disco (F11 y F12). El vecino se lo dice a la empleada, y ella lo escribe (F7). Dos lugares sorprenden: **la hoja y el disco**.

### Lo que hacía dudar

- **El código que se dice en voz alta** va de persona a persona. No es una flecha: no hay un programa en ninguna punta. Anotalo al lado.
- **La hoja** no es un data store del sistema. Sale de P3 y la recibe la empleada: está en F8. Si la dibujaste aparte, como un lugar donde queda el dato, también vale, siempre que digas quién la ve.
- **R7, R8 y R12** hablan de controles. No agregan flechas. Se usan en las partes que siguen.
- **El correo del vecino** pasa por un servicio de otra empresa. Acá quedó como camino, anotado en F3. Si lo dibujaste como entidad, vale.
