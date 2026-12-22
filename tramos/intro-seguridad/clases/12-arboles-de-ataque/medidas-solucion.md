# Referencia: qué cortar primero

**Caso ficticio: La Hornalla.**

## Cada propuesta en el árbol

| Medida | Hoja que toca | Hoja después | Rama después |
|---|---|---|---|
| M1 | 1.1.2 | Cortada: la contraseña sola ya no alcanza | 1 cortada, con las hojas de este árbol. Mirá la recuperación, al final |
| M2 | 1.1.1.1 | Cortada: la contraseña filtrada ya no sirve | 1 no consta: queda 1.1.1.2, el engaño |
| M3 | 2.2 | Cortada, si se comprueba que se borran | 2 cortada |
| M4 | Ninguna de las que están enteras | — | Sin cambios que consten. Los programas siguen mostrando la lista a quien entra con una cuenta. |
| M5 | 5.1 | Sigue sin constar: la contraseña nueva también se podría conseguir | 5 ya estaba cortada por 5.2 |
| M6 | 3.1, 3.2 y 6 | Depende de la respuesta | 3 y 6 pueden dejar de ser una incógnita, si la respuesta se comprueba |

M1 corta una hoja de un AND. M2 corta una hoja de un OR, y la otra sigue ahí. Por eso M1 deja la rama en mejor estado.

## Los dos planes

| | Rama 1 | Rama 2 | Ramas 3 y 6 | Raíz |
|---|---|---|---|---|
| Hoy | Posible, lejos | Posible, cerca | No consta | Posible, lejos |
| **Plan A:** M1 (2 h) | Cortada, con las hojas de este árbol | Posible, cerca | No consta | **Posible, cerca** |
| **Plan B:** M2 y M3 (45 min) | No consta | Cortada | No consta | **No consta** |

La medida más fuerte gasta todo el tiempo y deja entero el camino del celular. Con el plan B no queda entero ninguno de los caminos que constan, y sobran 75 minutos. La primera regla de la tercera lectura pone antes los caminos enteros: **esta semana va el plan B**.

## El plan de esta semana

**M2, M3 y M6: 75 minutos.** Primero M2, porque la contraseña ya se filtró y ese camino se puede intentar desde cualquier lugar. Después M3. Con M6 se pregunta lo que hoy no consta. M1 queda para la semana que viene: es lo que corta también el engaño (*phishing*).

**Cómo se comprueba.** M2: la contraseña anterior ya no abre administración, y la encargada confirma que la nueva no la usa en otro lado. Conviene también cerrar las sesiones abiertas: cambiar la contraseña no siempre las cierra. M3: al cierre, se mira el celular con el cadete, varios días. Es la medida más frágil, porque depende de que alguien se acuerde todos los días.

**Cómo queda la raíz.** No consta. Eso no es «a salvo»: falta la respuesta de la programadora y el engaño sigue sin cortar.

**Qué cambiaría el plan.** Que M6 muestre una copia que cualquiera puede leer: pasaría a ser lo primero.

## Otras respuestas

- **Elegir solo M1 esta semana** no sigue la regla. Tiene algo a favor: corta juntos la contraseña filtrada y el engaño, y lo que queda entero ya no se puede intentar desde lejos. Pero deja entero el camino del celular, cuando en 45 minutos se podían cortar los dos que constan. La dueña puede aceptar ese riesgo por una semana. Es una decisión suya, y tu nota tiene que decirle que ese camino sigue entero.
- **M1 con M3** sí sigue la regla, pero suma 2 h 30 y no entra. Si la dueña agrega media hora, es una buena opción: corta el celular y también el engaño.
- **Cortar la hoja 2.1 en lugar de la 2.2** también sirve para la rama 2: que el cadete lleve el celular encima y bloqueado. Hay que comprobarlo igual que M3.
- **Poner M6 primero** también sirve, si M2 y M3 se hacen igual esta semana. Preguntar no corta los dos caminos que ya constan.
- **M4 esta semana no entra**, y ninguna constancia muestra que corte un camino. Puede servir si alguien se lleva el disco o si las copias están ahí. Hay que preguntarlo antes de gastar ocho horas.
- **M5 no cambia la raíz.** Puede ser una buena costumbre, por otra razón.

**M1 también deja algo abierto.** Si la encargada pierde la llave, ¿cómo recupera la cuenta? Al ponerla, el árbol suma otra entrada: la recuperación. Mientras no se sepa cómo funciona, la rama 1 queda como «no consta». Si ya lo pusiste así, está bien. La raíz del plan A no cambia: sigue posible, por el celular.

> **Fuente:** solo enlace: NIST, [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.2.5, en inglés, sobre por qué una llave que comprueba el sitio resiste el engaño. Las medidas, los tiempos y el caso son propios.
