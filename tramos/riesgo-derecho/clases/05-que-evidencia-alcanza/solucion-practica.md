# Solución: cuatro controles de la academia

Tus palabras pueden ser otras. Lo que tiene que coincidir son los tipos, los números, las fechas y lo que cada evidencia no muestra.

## 1. Las dos fuentes

1. *Specifications* (papeles), *mechanisms* (equipos o programas), *activities* (tareas que hace la gente) e *individuals* (personas). En el museo: el reglamento, la alarma, activarla al cerrar y la cuidadora.
2. Con el estado deseado o el comportamiento que se esperaba. Por eso conviene escribir antes qué tiene que pasar.
3. *Coverage*, la cobertura: incluye cuántas cosas se miran. *Depth* es con cuánto detalle.
4. Porque muchas comprobaciones son una foto de un período, y cambian las amenazas, las tecnologías y el uso.
5. En *operational*, que mantiene la seguridad mientras el sistema se usa. Si elegiste *implementation*, pensá que ese mira si se puso bien, no si sigue andando meses después.

## 2. Las doce evidencias

| N.º | Tipo | Qué muestra | Qué no muestra |
| --- | --- | --- | --- |
| 1 | Escrita | Que la regla está desde el 15 de diciembre de 2025 | Que alguna cuenta se haya cerrado |
| 2 | Funcionó | Que se cumplió en 4 bajas | Qué pasó con las demás; las eligió quien administra las cuentas |
| 3 | Existe | Que el 16 de diciembre el trámite cerró una cuenta y el sistema la rechazó | Si se usó con cada baja, y cuándo |
| 4 | Existe | Que el 16 de diciembre la copia diaria estaba activada | Si alguna noche terminó bien |
| 5 | Funcionó | Que en 28 de 30 noches la copia se completó | Si alguna se puede restaurar; qué pasó antes del 16 de noviembre |
| 6 | Ninguna sola | Lo que la persona cuenta | Qué copia, qué día y contra qué se comparó |
| 7 | Existe | Que el 16 de diciembre la opción estaba puesta para todas las personas | Si se le pidió a cada una, y desde cuándo está así |
| 8 | Existe | Que el 16 de diciembre se les pidió a dos docentes | Las otras cuentas y los otros días |
| 9 | Funcionó | Que del 1 al 15 de diciembre se pidió en 409 de 412 entradas | Por qué en 3 no; qué pasó antes de diciembre |
| 10 | Escrita | Qué tiene permitido el agente, según su ficha | Qué puede hacer de verdad en el sistema |
| 11 | Existe | Que el 16 de diciembre el sistema no lo dejó aprobar una devolución | Si pudo en otra fecha |
| 12 | Ninguna sola | Lo que el proveedor cuenta | Quién aprobó cada devolución |

Son 2 escritas, 5 que existen, 3 que funcionaron y 2 que no alcanzan solas. El control sin ninguna evidencia de tipo *funcionó* es el **D**.

**Donde se suele dudar**

- **2 es «funcionó», y aun así dice poco.** Son casos reales con fecha. El problema no es el tipo, sino que son 4 y que los eligió quien responde por el control.
- **9 también es «funcionó», aunque trae fallas.** El tipo dice qué pregunta contesta. El resultado, acá, es que no se cumplió siempre.
- **7 y 9 parecen contradecirse.** No tiene por qué haber un error. La opción pudo activarse después de esas entradas, o `p-06` puede tener una excepción que la pantalla no muestra. Las evidencias no alcanzan para saberlo: es una pregunta para hacer.
- **8 es «existe» y no «funcionó»** porque las dos docentes entraron para la prueba.

## 3. Las doce bajas

Los totales son 12 y 12, y parece que todo coincide. No coincide: entre los cierres está `sala-2`, que no es de una persona que se fue, y falta `p-28`.

| Resultado | Cuentas | Cantidad |
| --- | --- | --- |
| Cerrada el mismo día | `p-09`, `p-12`, `p-14`, `p-17`, `p-20`, `p-21`, `p-24`, `p-25`, `p-31`, `p-33` | 10 |
| Cerrada después | `p-18`: del 27 de mayo al 5 de junio, 9 días | 1 |
| Sigue abierta | `p-28`: su último día fue el 30 de octubre. El 16 de diciembre llevaba 47 días | 1 |

Los cuatro casos de la evidencia 2 eran ciertos. No mostraban las dos fallas, y la revisión no tenía forma de enterarse mirando solo esos cuatro.

Si esperabas las 12 bien cerradas, mirá qué te llevó ahí: la regla, los cuatro casos y la prueba suenan a mucho, pero entre las tres cubren 4 bajas.

## 4. El sorteo

1. 12 × 11 × 10 × 9 = 11.880. Cada grupo de cuatro se contó 24 veces: 11.880 ÷ 24 = **495**.
2. Sin `p-18` y `p-28` quedan 10 bajas: 10 × 9 × 8 × 7 = 5.040, y 5.040 ÷ 24 = **210**.
3. 210 ÷ 495 = 0,424: unas **42 de cada 100**. Incluso un sorteo honesto escondería las dos fallas muchas veces.
4. **No.** El 42 % supone que cada grupo de cuatro tenía la misma oportunidad. Acá alguien eligió. No se sabe cómo, así que no hay porcentaje.
5. Las dos, no: queda una sola baja afuera, y al menos una de las fallas aparece. Una sí puede quedar escondida.

## 5. Las cuatro conclusiones

| Parte | A. Cierre | B. Copias | C. Segundo factor | D. Agente |
| --- | --- | --- | --- | --- |
| Período | 1 de enero al 15 de diciembre de 2026 | 16 de noviembre al 15 de diciembre de 2026 | 1 al 15 de diciembre de 2026 | Ninguno: una prueba, el 16 de diciembre de 2026 |
| Casos | 12 de 12 bajas | 30 de 30 noches | 412 de 412 entradas | 0 devoluciones reales; no se sabe cuántas hubo |
| Se encontró | 10 el mismo día, 1 a los 9 días y 1 abierta | 28 copias completadas y 2 con error | Se pidió en 409; en 3, todas de `p-06`, no | Ese día el sistema no lo dejó aprobar |
| No se sabe | Si alguien entró con `p-18` o con `p-28` después del último día de trabajo | Si las copias se pueden restaurar | Por qué a `p-06` no se le pidió; cómo fue antes de diciembre | Si aprobó alguna antes |

Tres cosas para mirar en la tuya:

- **En A, parte de la duda se puede achicar.** El registro de la evidencia 9 trae todas las entradas del 1 al 15 de diciembre. Mirándolo cuenta por cuenta se sabe si alguien usó `p-28` esos días. Para antes hay que pedir más.
- **B tiene dos mitades.** La frase dice que se copia y que la copia se puede restaurar. El registro habla solo de la primera. Para la segunda habría que restaurar una y compararla, o encontrar la constancia de la que se restauró este año.
- **D no está mal ni bien.** Le falta el dato. Se puede pedir la lista de devoluciones aprobadas, con quién aprobó cada una, y sacar el total de otro lado, por ejemplo de los movimientos del banco.

**Lo que no puede esperar:** la cuenta `p-28` sigue abierta. Se le avisa hoy a quien administra las cuentas para que la cierre, y se guarda el registro de sus entradas desde el 30 de octubre. También vale empezar por `p-06`, si explicás qué riesgo te preocupa. Lo que no vale es terminar el informe primero y avisar después.
