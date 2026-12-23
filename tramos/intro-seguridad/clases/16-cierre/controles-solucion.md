# Referencia: el árbol y los controles

## Para comprobar cualquier árbol y sus controles

| Pregunta | Si la respuesta es no |
|---|---|
| ¿La raíz es un daño que está en tu lista? | Falta la fila o cambiaste de objetivo |
| ¿Cada rama llega a la raíz? | Es otro objetivo o un paso que no alcanza |
| ¿Los estados suben bien? AND: cortado si un hijo lo está. OR: cortado solo si lo están todos | Volvé a subirlos |
| ¿Cada «cortada» tiene una constancia, y no «nunca pasó»? | Pasala a «no consta» |
| ¿Cada control nombra una fila o una hoja? | Es una buena costumbre suelta: sacalo o buscá qué cambia |
| ¿Cada control tiene sus dos pruebas? | Escribí la que falta. Si detecta, la primera es que el aviso llegue |
| ¿Hay algo para enterarse, además de prevenir? | Anotá que el casillero está vacío |
| ¿Lo primero se compara con otra opción? | Todavía no es una prioridad |
| ¿Dice cómo queda la raíz con el control puesto y probado? | Agregalo. «No consta» es una respuesta válida |

## El ejemplo completo: Cordel Azul

**Caso ficticio.** La raíz sale de lo que dijo la dueña y de la fila 2.

```mermaid
flowchart LR
  accTitle: Árbol de ataque de Cordel Azul
  accDescr: La raíz, que alguien de afuera se lleve un paquete que no es suyo, es un OR con tres ramas. La rama 1 es un AND entre tener el código, que es un OR con tres hojas, y que alcance con decirlo. La rama 2 es un AND con dos hojas. La rama 3 es una hoja. Los estados están en la tabla que sigue.
  R["Alguien de afuera se<br/>lleva un paquete que<br/>no es suyo · OR"] --> A["1 Retirarlo con<br/>su código · AND"]
  R --> B["2 Retirarlo sin<br/>código · AND"]
  R --> C["3 Entrar al cuarto<br/>de los paquetes"]
  A --> A1["1.1 Tener el<br/>código · OR"]
  A --> A2["1.2 Que alcance<br/>con decirlo"]
  A1 --> A11["1.1.1 Leerlo en<br/>la hoja"]
  A1 --> A12["1.1.2 Leerlo en el correo<br/>de quien lo espera"]
  A1 --> A13["1.1.3 Acertarlo<br/>probando"]
  B --> B1["2.1 Saber a nombre<br/>de quién está"]
  B --> B2["2.2 Que lo entreguen<br/>sin código"]
```

| Nodo | Tipo | Estado y constancia |
|---|---|---|
| **Raíz** | OR | **Posible**, por la rama 1. Hay que estar en el local |
| **1** Retirarlo con su código | AND | Posible: los dos hijos lo son |
| 1.1 Tener el código | OR | Posible, por 1.1.1 |
| 1.1.1 Leerlo en la hoja | hoja | Posible (R9, R10) |
| 1.1.2 Leerlo en el correo de quien lo espera | hoja | No consta |
| 1.1.3 Acertarlo probando | hoja | Cortada mientras se use Retiros (R7): después de tres códigos equivocados hay que esperar treinta minutos. Sirve el código de cualquier paquete pendiente, así que con más pendientes es más fácil acertar. Los días que se entrega con la hoja no consta un límite |
| 1.2 Que alcance con decirlo | hoja | Posible (R5) |
| **2** Retirarlo sin código | AND | No consta |
| 2.1 Saber a nombre de quién está | hoja | Posible (R4) |
| 2.2 Que lo entreguen sin código | hoja | No consta (R11) |
| **3** Entrar al cuarto | hoja | Cortada (R12), para alguien de afuera |

**Qué deja afuera la raíz.** Dice «alguien de afuera». Las empleadas tienen la llave por su tarea. Que falte un paquete por adentro es otro árbol. Si lo sumaste como rama y cambiaste la raíz, vale.

### Los controles

Son seis, para que compares. A vos te alcanza con tres o cuatro.

| | Control | Qué cambia | Momento | Intento que falla, o aviso que llega | Sigue andando |
|---|---|---|---|---|---|
| M1 | La hoja va en un cajón con llave, del lado de las empleadas, y se rompe al cierre | 1.1.1, fila 5 | Prevenir | Durante dos semanas, la dueña mira varias veces por día desde el lado del público: la hoja no se ve. Al cierre, no queda ninguna entera | Con Retiros detenido a propósito y un paquete de prueba, se entrega usando la hoja |
| M2 | Sin código no se entrega. Quien lo perdió lo busca en su correo | 2.2 | Prevenir | Una persona conocida de la dueña pide un paquete de prueba sin el código: no se lo dan | Con el código, se lo dan |
| M3 | Consulta dice si el paquete llegó, sin el nombre | 2.1, fila 4 | Prevenir | Buscar el paquete de prueba: no aparece ningún nombre | Dice si llegó |
| M4 | Al marcar «retirado», sale un correo a quien lo esperaba | Fila 2 | Detectar | Al entregar el paquete de prueba, el correo llega | La entrega se marca igual |
| M5 | Cambiar la contraseña de «envíos» hoy y cada vez que se va un chofer | Fila 1 | Prevenir | La contraseña anterior no abre Carga | Con la nueva se carga un paquete |
| M6 | Otra copia de la lista fuera del local, una vez por semana | Fila 8 | Responder | Con el disco del local desconectado, se recupera un paquete de prueba desde la copia de afuera | El backup de cada noche sigue saliendo |

En M6, la primera prueba no es un intento que falla: muestra que la respuesta funciona sin lo que se perdería. También vale para un control que responde.

**M4 cambia el diagrama.** Agrega un flujo, P3 → E2, que cruza L1 y L2. Retiros tiene que recibir también el correo. Volvé a hacer las preguntas ahí.

**Qué cae junto.** Pedir también el nombre, además del código, parece una segunda defensa. Pero la hoja muestra los dos: quien la lee tiene todo. M1 y M2 no comparten causa. M4 y 1.1.2, sí: si alguien lee el correo de otra persona, también puede ver el aviso.

**Lo primero.** «Elijo M1 antes que M3. La hoja es el único camino que consta entero: la ve cualquiera que compra, tiene todos los códigos del día y nada la tapa. Se arregla hoy, con un cajón. M3 toca una rama que todavía depende de una pregunta. Cambiaría de idea si me dijeran que las empleadas entregan sin código: ahí M2 iría a la par. Queda sin resolver quién puede leer el correo de otra persona, y qué hace la papelería si alguien reclama.»

**Cómo queda la raíz.** Con M1 puesto y probado, 1.1.1 se corta. 1.1 pasa a «No consta», por el correo. La rama 1 y la raíz, también. No es «a salvo». Con M2 probado se corta la rama 2. Queda por saber quién puede leer el correo (1.1.2) y cuántos códigos se pueden probar los días que se entrega con la hoja (1.1.3).

**Lo que sigue vacío.** Responder a un paquete que ya se llevaron: qué se le dice a quien reclama, qué se mira y quién decide. Es una buena séptima propuesta.

### Otras respuestas

- **1.1.3 en «No consta»** también vale, si dijiste que la prueba del lunes no cubre las entregas con la hoja o que hay muchos códigos válidos a la vez. La raíz no cambia: ya es posible por 1.1.1.
- **Sacar la hoja** corta 1.1.1 y deja la fila 9 sin nada. Vale si proponés otra forma de entregar cuando el programa falla.
- **Una hoja sin nombres ni códigos** no sirve para lo que se hizo el martes: hay que poder comparar algo.
- **Empezar por M2** se defiende: cuesta poco y cierra una rama entera. Tenés que decir que el camino que hoy consta entero queda abierto mientras tanto.
- **M3 no corta 2.1 del todo.** El nombre se puede saber de otra forma, por ejemplo porque lo contó la persona. La hoja pasa a «No consta».
