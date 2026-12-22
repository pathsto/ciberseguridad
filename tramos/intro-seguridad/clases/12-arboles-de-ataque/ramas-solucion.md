# Referencia: el árbol

**Caso ficticio: La Hornalla.** Son seis ramas, 14 hojas y ocho caminos.

**No van dos fichas.** La **f** deja la página fuera de servicio: es otro objetivo y nadie se lleva la lista. La **j** es una medida.

```mermaid
flowchart LR
  accTitle: Árbol para llevarse los pedidos del día
  accDescr: La raíz es un OR con seis ramas. Todas están en la lista numerada que sigue al diagrama, con sus nodos AND y OR.
  R["Tener nombre y dirección<br/>de todos los pedidos<br/>pagados del día · OR"] --> A["1 Verlos en<br/>administración · OR"]
  R --> B["2 Leer los mensajes<br/>del cadete · AND"]
  R --> C["3 Leer una copia<br/>de la lista · AND"]
  R --> D["4 Pedírselos a<br/>la página · AND"]
  R --> E["5 Usar la cuenta<br/>del cocinero · AND"]
  R --> F["6 Entrar al servidor"]
  A --> A1["1.1 Con la cuenta<br/>de la encargada · AND"]
  A --> A2["1.2 En su<br/>computadora · AND"]
  A1 --> A11["1.1.1 Conseguir su<br/>contraseña · OR"]
  A1 --> A12["1.1.2 Que alcance<br/>para entrar"]
  A11 --> A111["1.1.1.1 Filtrada<br/>en otro sitio"]
  A11 --> A112["1.1.1.2 Entregada<br/>por engaño"]
  A2 --> A21["1.2.1 Estar en la<br/>oficina sin ella"]
  A2 --> A22["1.2.2 Sesión abierta"]
  B --> B1["2.1 Celular a mano,<br/>desbloqueado"]
  B --> B2["2.2 Todos los<br/>mensajes del día"]
  C --> C1["3.1 Llegar a la copia"]
  C --> C2["3.2 Que se pueda leer"]
  D --> D1["4.1 Preguntar por<br/>pedidos ajenos"]
  D --> D2["4.2 Que responda con<br/>nombre y dirección"]
  E --> E1["5.1 Conseguir su<br/>contraseña"]
  E --> E2["5.2 Que muestre<br/>direcciones"]
```

| Nodo | Tipo | Ficha | De qué lugar sale |
|---|---|---|---|
| **1** Verlos en administración | OR | — | P3, F14 |
| 1.1 Entrar con la cuenta de la encargada | AND | — | |
| 1.1.1 Conseguir su contraseña | OR | — | |
| 1.1.1.1 Que se haya filtrado en otro sitio donde la repite | hoja | d | |
| 1.1.1.2 Que la entregue engañada | hoja | m | |
| 1.1.2 Que con la contraseña alcance | hoja | h | |
| 1.2 Usar su computadora | AND | — | |
| 1.2.1 Estar en la oficina sin ella | hoja | n | |
| 1.2.2 Que esté la sesión abierta | hoja | a | |
| **2** Leer los mensajes del cadete | AND | — | E5, F12 |
| 2.1 Tener a mano su celular, desbloqueado | hoja | i | |
| 2.2 Que estén todos los mensajes del día | hoja | e | |
| **3** Leer una copia de la lista | AND | — | Q1 |
| 3.1 Llegar al lugar donde está | hoja | c | |
| 3.2 Que se pueda leer | hoja | l | |
| **4** Pedírselos a la página | AND | — | P1, F2 |
| 4.1 Preguntar por pedidos ajenos | hoja | g | |
| 4.2 Que responda con nombre y dirección | hoja | o | |
| **5** Usar la cuenta del cocinero | AND | — | P2, F11 |
| 5.1 Conseguir su contraseña | hoja | b | |
| 5.2 Que esa cuenta muestre direcciones | hoja | k | |
| **6** Entrar al servidor | hoja | falta | D1 y los programas |

**La rama que faltaba es la 6.** D1 tiene la lista entera y está en el servidor, junto con P2, que también la lee.

## Los ocho caminos

1. d y h
2. m y h
3. n y a
4. i y e
5. c y l
6. g y o
7. b y k
8. La rama 6 sola

## Diferencias frecuentes

| Si te pasó esto | Mirá esto |
|---|---|
| Pusiste d y m con un AND | Con una sola de las dos ya se tiene la contraseña. |
| Contaste d, m y h como un solo camino | En el OR se elige una por vez. Son dos caminos que comparten h. |
| Dejaste k u o afuera porque «eso no pasa» | Si una hoja se da o no se da es el próximo tramo. Acá se anota qué haría falta. |
| Abriste 1.1 y 1.2 como dos ramas de la raíz | Es equivalente: un OR adentro de otro OR no cambia los caminos. Usá los números de la referencia para seguir. |
| Agregaste otra rama | Vale si termina en la raíz. Por ejemplo, un texto enviado en F1 que haga algo en la pantalla de administración, leer F14 en el camino, o que los mensajes de F12 salgan hacia otro celular: la pregunta Q5 de la clase 10 sigue abierta. |
