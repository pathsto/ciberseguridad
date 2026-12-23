# La tabla antes que el programa

Para comparar con tu tabla de la lectura 2. La semana se resuelve **moviéndola** a los datos asociados, y cada local pasa la semana que espera. El título, **moviéndolo** adentro de lo cifrado. Lo del juez pide **sumar**: con una clave compartida, cualquiera de los tres pudo escribirlo. Hace falta una firma.

## Qué se escribe antes

Tu proyecto termina con una tabla de pruebas. Si la llenás después de correr el programa, copiás lo que hizo, bien o mal. Escrita antes, dice lo que **tiene que** hacer, y el programa se compara con ella.

Cada fila tiene cuatro datos:

| Dato | Pregunta |
| --- | --- |
| **Control** | ¿Qué caso bueno, casi igual, se acepta? |
| **Un cambio** | ¿Qué es lo único distinto? |
| **Resultado** | ¿Acepta o rechaza? |
| **Motivo** | Si rechaza, ¿qué comprobación lo tiene que frenar? |

El motivo importa. Si esperabas «vencida» y sale «firma», hubo un rechazo y tu prueba no miró el vencimiento. Quizás el programa ni lo comprueba.

## Tres resultados

Cuando comparás, puede dar:

- **Igual:** mismo resultado y mismo motivo.
- **Rechaza por otro motivo:** no es una falla segura. Buscá la causa. O la prueba cambió dos cosas, o el programa mira en otro orden, o tu predicción estaba mal.
- **Distinto:** acepta lo que tenía que rechazar, o al revés. Acá hay algo que corregir: el programa o la tabla.

Si corregís la tabla, escribí por qué. Cambiarla para que coincida, sin un motivo, es volver a copiar.

## Un caso resuelto

El taller de neón le manda a un agente, un programa que hace tareas solo, órdenes para encender un horno. Van firmadas. La fila «orden de ayer»:

1. **Control:** la orden de hoy, que se acepta.
2. **Un cambio:** la fecha de vencimiento, ayer. Se firma **de nuevo**, con la clave buena.
3. **Resultado y motivo:** rechaza, por vencida.

¿Por qué firmarla de nuevo? Si alguien agarra la orden de hoy y le cambia la fecha a mano, la rechaza la firma, y del vencimiento no se sabe nada. Ese es **otro** caso, y también va en la tabla: «la orden vencida, con la fecha cambiada en el camino». Se espera un rechazo por la firma.

## Una clave retirada hace dos trabajos

El taller cambia la clave con la que firma. ¿Qué se hace con la pública vieja? Depende de para qué se la use:

- **Para aceptar órdenes nuevas:** se saca de la lista. Una orden firmada con ella se rechaza.
- **Para comprobar documentos viejos:** se guarda aparte, con las fechas en que valió. El NIST lo contempla: la pública puede seguir sirviendo para comprobar después de que la privada dejó de firmar.

Si la clave quedó expuesta, el segundo uso se complica. Quien la copió puede firmar hoy algo con fecha del año pasado. Hace falta otra prueba de que el documento ya existía, como un registro que esa persona no pudo tocar.

## Lo que la tabla no cubre

La tabla dice cómo se comporta el programa en esas filas. No prueba las que no escribiste. Y hay cosas que ninguna fila puede arreglar:

- **Quien tiene la clave manda.** Si alguien controla la computadora que firma, firma bien.
- **Quien puede escribir puede borrar.** La criptografía muestra que algo cambió. No lo devuelve ni avisa, sola, que falta.
- **Auténtico no es correcto.** Una orden absurda con una firma buena pasa.
- **El algoritmo tiene fecha.** Lo que hoy alcanza se anota en un inventario, con el día en que se vuelve a mirar.

Escribir esto no es admitir un fracaso. Le dice a quien use tu canal qué tiene que cuidar de otra manera.

## Para decidir sin ayuda

Caso ficticio. Un museo de relojes de sol le manda a un agente, cada mañana, el horario de apertura. No es secreto: se publica en la puerta. Va firmado, con fecha y destinatario adentro de lo firmado. El agente comprueba las tres cosas. Alguien propone cifrarlo con HPKE «para completar la seguridad».

Antes del chequeo, escribí qué contestás, qué pregunta de la lectura 1 lo decide y qué dos cosas seguirían sin cubrir con el cifrado y sin él.

## Para llevarte

- Primero, qué tiene que ser cierto y frente a quién. Después, la pieza.
- Un dato que cambia una decisión se comprueba contra algo que quien lo cambió no pudo tocar.
- Antes de sumar una pieza: usá lo que nadie mira, mové el dato y sacá lo que sobra.
- La tabla se escribe antes de correrla, con el motivo de cada rechazo. Lo que no cubre también se escribe.

> **Fuente:** que la clave pública de verificación puede usarse por más tiempo que la privada, del §5.3.4 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker, NIST, dominio público en Estados Unidos. Que una firma dice quién afirmó algo y no que sea cierto, y que un registro que alguien solo no puede reescribir ayuda a contrastarlo, de [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: paráfrasis en español. El caso, la tabla y los tres resultados son propios.
