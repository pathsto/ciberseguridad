# Referencia: estados

**Caso ficticio: La Hornalla.**

## Hojas

| Hoja | Estado | Constancia | Acceso |
|---|---|---|---|
| 1.1.1.1 Contraseña filtrada en otro sitio | Posible | N2 | Lejos |
| 1.1.1.2 Contraseña entregada por engaño | No consta | Nada habla de eso | |
| 1.1.2 Que con la contraseña alcance | Posible | N1 | Lejos |
| 1.2.1 Estar en la oficina sin ella | Cortada | N3 | |
| 1.2.2 Sesión abierta | Posible | N3 | Cerca |
| 2.1 Celular del cadete a mano | Posible | N4 | Cerca |
| 2.2 Todos los mensajes del día | Posible | N4 | Cerca |
| 3.1 Llegar a la copia | No consta | N7, Q1 | |
| 3.2 Que la copia se pueda leer | No consta | N7, Q1 | |
| 4.1 Preguntar por pedidos ajenos | No consta | Q4 sigue abierta y N6 dice que no se probó | |
| 4.2 Que responda con nombre y dirección | Cortada | N6, F7: no los lee | |
| 5.1 Conseguir la contraseña del cocinero | No consta | Nada habla de eso | |
| 5.2 Que esa cuenta muestre direcciones | Cortada | N5, F11 | |
| 6 Entrar al servidor | No consta | N7 | |

## Nodos

| Nodo | Tipo | Estado | Por qué |
|---|---|---|---|
| 1.1.1 | OR | Posible, lejos | Alcanza con 1.1.1.1 |
| 1.1 | AND | Posible, lejos | Sus dos hijos son posibles |
| 1.2 | AND | Cortada | 1.2.1 está cortada, aunque la sesión quede abierta |
| **1** | OR | **Posible, lejos** | Por 1.1 |
| **2** | AND | **Posible, cerca** | Sus dos hojas son posibles |
| **3** | AND | **No consta** | Ninguna hoja está cortada y faltan los dos datos |
| **4** | AND | **Cortada** | 4.2 está cortada: lo que falta saber de 4.1 no cambia el resultado |
| **5** | AND | **Cortada** | 5.2 está cortada |
| **6** | hoja | **No consta** | |
| **Raíz** | OR | **Posible, lejos** | Por la rama 1. La rama 2 sola también alcanzaría, de cerca |

## Los caminos

- **Enteros (2):** 1.1.1.1 con 1.1.2; 2.1 con 2.2.
- **Con un corte (3):** 1.2.1 con 1.2.2; 4.1 con 4.2; 5.1 con 5.2.
- **Falta un dato (3):** 1.1.1.2 con 1.1.2; 3.1 con 3.2; la 6.

## Lo que no demuestra

No demuestra que alguien haya entrado ni que alguien vaya a intentarlo. N2 dice que la contraseña se filtró, no que la hayan usado. Tampoco demuestra que no exista otro camino.

Tampoco dice que lo cortado siga así. Por ejemplo, 1.2.1 se apoya en la última semana de control: si aparece otra copia de la llave de la oficina, hay que comprobarla de nuevo.

## Si tu predicción fue otra

La cuenta del cocinero y las consultas a la página suelen ganar la primera votación: suenan a ataque. Las dos están cortadas **para esta raíz**, porque la dirección no sale por ahí. Con otra raíz pueden importar. Q4 sigue abierta, y ver el estado de un pedido ajeno también sería un problema, más chico.
