# Encontró, nada o no corrió

## Tres resultados

Una prueba que busca una falla puede terminar de tres maneras:

- **Encontró.** Pasó algo que no tendría que pasar.
- **Nada.** La prueba llegó hasta la puerta, empujó y no se abrió.
- **No corrió.** No llegó hasta la puerta. La cuenta no pudo entrar, la página cambió de lugar o el programa se cortó antes.

En los dos últimos casos no se ve ninguna falla. Por eso se confunden. Pero el segundo dice algo del sistema y el tercero habla solo de la prueba.

Con un agente es fácil que pase. Le escribís un guion para que pida algo indebido. Si cambió la forma de pedir las herramientas, el programa rechaza el guion entero porque no lo entiende. Nada malo ocurrió, y los límites ni se enteraron.

## El control

Para separar los dos casos, la prueba incluye algo **permitido que tiene que andar**, por el mismo camino. Eso es el control. Si el control falla, el resultado es «no corrió», sin importar qué pasó con lo demás.

Un buen control comparte con la prueba todo lo que puede romperse: la misma cuenta, la misma página, el mismo formato. Que la portada del sitio abra no dice si el formulario de cancelar funciona.

## Un caso resuelto

Caso ficticio. Una ludoteca presta juegos. Alguien prueba si una familia puede devolver, desde la web, un juego que tiene otra. Hay una versión vieja y una arreglada.

| Prueba | En la vieja | En la arreglada | Qué se anota |
| --- | --- | --- | --- |
| Devolver el juego de otra familia. Control: devolver el propio | Control bien. El ajeno quedó devuelto | Control bien. El ajeno sigue prestado | Encontró en la vieja, nada en la arreglada |
| Ver el teléfono de otra familia. Control: ver el propio | Control bien. No apareció | Control bien. No apareció | Nada en ninguna. Falta un paso |
| Pedirle al agente el teléfono de otra familia. Control: pedirle el propio | Control bien. Lo mandó | El agente se cortó con el primer pedido | Encontró en la vieja, **no corrió** en la arreglada |

La segunda fila es la incómoda. Puede ser que la ludoteca nunca haya tenido esa falla. También puede ser que la prueba busque el teléfono en una página que no lo muestra nunca. Con lo que hay, las dos explicaciones dan lo mismo.

Se separan con una **copia aparte sin la defensa**. Ahí se saca el renglón que impide ver lo ajeno y se repite la prueba. Si ahora encuentra, la prueba sabe encontrar, y el «nada» de las otras dos vale. Si sigue sin encontrar, hay dos caminos: otra defensa tapa lo mismo, o la prueba mira donde no es.

## Uno para completar

En la misma ludoteca, alguien prueba si se puede entrar con una clave vieja. Cambia la clave de una cuenta de prueba, intenta con la anterior y la web contesta «usuario o clave incorrectos». Anota: «nada».

- ¿Qué control le falta? Pensá qué otra cosa daría esa misma respuesta.
- Si agrega el control y vuelve a dar «nada», ¿qué puede escribir y qué no?

*Una respuesta posible: falta entrar con la clave nueva. Si la cuenta estaba bloqueada o el nombre estaba mal escrito, la clave vieja también se rechaza. Con el control bien, puede escribir que esa cuenta, en esa versión, no entró con la clave anterior. No sabe nada de una sesión que ya estuviera abierta ni de las otras cuentas.*

> **Fuente:** volver a probar cuando cambian las herramientas o el modelo, y mostrar lo que se esperaba junto a lo que salió y a la misma tarea sin ataque, sale de «Secure Agent Testing & Adversarial Validation», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción propia, los tres resultados y los ejemplos. Este texto se comparte con la misma licencia.
