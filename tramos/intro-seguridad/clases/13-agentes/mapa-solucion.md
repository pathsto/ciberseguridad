# Referencia: las entradas

**Caso ficticio: La Hornalla.** Hay texto ajeno en tres de las cuatro lecturas de P4.

```mermaid
flowchart LR
  accTitle: El Asistente de La Hornalla y sus flujos
  accDescr: P4 Asistente lee de D1 Pedidos, E6 Sitio de opiniones, D4 Faltantes y E8 Cualquier sitio. Escribe en D5 Resúmenes, D2 Menú, E7 Cualquier celular y E8. El texto de la clienta llega a D1 por P1, y lo escrito en D2 vuelve a la clienta por P1. Las tablas detallan cada flujo.
  E1["E1 Clienta"] -->|F1| P1("P1 Toma de<br/>pedidos")
  P1 -->|F6| D1[("D1 Pedidos")]
  D1 -->|"F19 · ajeno"| P4("P4 Asistente")
  E6["E6 Sitio de<br/>opiniones"] -->|"F20 · ajeno"| P4
  D4[("D4 Faltantes")] -->|F21| P4
  E8["E8 Cualquier<br/>sitio"] -->|"F26 · ajeno"| P4
  P4 -->|F25| E8
  P4 -->|F22| D5[("D5 Resúmenes")]
  P4 -->|F24| E7["E7 Cualquier<br/>celular"]
  P4 -->|F23| D2[("D2 Menú")]
  D2 -->|F5| P1
  P1 -->|F2| E1
```

| Lo que lee P4 | Flujo | Quién lo escribió, y por qué camino llegó | ¿Texto ajeno? |
|---|---|---|---|
| Indicaciones | F19 | La clienta, sin cuenta: F1 → P1 → F6 → D1 → F19 | **Sí** |
| Nombre, teléfono y dirección | F19 | La clienta, por el mismo camino | **Sí** |
| Productos, importe, número | F19 | Los arma P1 con la carta | No por sí solos. Mirá la fila del menú, abajo |
| Resultado del pago | F19 | La empresa de pagos, por F4 | Viene de afuera. Son dos valores, aprobado o rechazado; Q3 sigue abierta |
| Opiniones | F20 | Cualquiera | **Sí** |
| Productos que faltan | F21 | El cocinero, con casilleros | No |
| Páginas abiertas | F26 | Quien haya hecho cada página | **Sí** |

El encargo de la encargada también le llega como texto. No es ajeno: es quien puede darle la tarea.

**¿D1 es confiable?** Para saber dónde está el pedido, sí. Para saber quién escribió las indicaciones, no: las escribió alguien sin cuenta. Guardarlas en una lista propia no cambia eso. Que F19 no cruce el límite del servidor tampoco: el texto ya lo había cruzado en F1.

## Diferencias frecuentes

| Si te pasó esto | Mirá esto |
|---|---|
| Marcaste solo F20 y F26 | Miraste de dónde sale la flecha. F19 trae texto que nació en F1. |
| Marcaste las indicaciones, pero no el nombre ni la dirección | También los escribe la clienta. Que el campo se llame «nombre» no impide escribir otra cosa. |
| Marcaste F21 porque lo carga una persona | El cocinero es del equipo y solo tilda. Por ahí no entra una frase. |
| Marcaste el menú | P4 no lo lee directo. Si pensaste que un nombre cambiado por F23 puede volver en los pedidos siguientes (F5, F6, F19), está bien visto: es texto guardado que se vuelve a leer. |
| Marcaste el resultado del pago | Es prudente. Llega de otra organización. Con dos valores posibles no puede traer una orden escrita, si P1 comprueba que sea uno de los dos. Eso no consta. |
