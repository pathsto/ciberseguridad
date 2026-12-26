# En el servidor, y en cada pedido

## Un botón que no está no cierra nada

En la página de una reserva hay un botón «Confirmar». Las bandas no pueden confirmar, así que alguien lo saca de su página. ¿Alcanza?

Un botón es una manera cómoda de mandar un pedido, por ejemplo `POST /reservas/40/confirmar`. No es la única. Cualquier programa puede mandar el mismo pedido, con la misma sesión y sin abrir la página. Si el servidor lo recibe y no pregunta, confirma.

Lo que se decide en el navegador ordena la página: no ofrece lo que va a fallar. Lo que se decide **en el servidor** es lo que vale. Y se decide **en cada pedido**, no una vez al entrar: la sesión dice quién es, no qué puede hacer con la reserva 40.

## Qué contestar cuando no

HTTP tiene un código para «entendí el pedido y no lo voy a cumplir»: **403** (*Forbidden*). Repetirlo igual no cambia nada.

Pero un 403 también cuenta algo. Si una banda pide la reserva 41, que es de otra, y recibe un 403, se entera de que la 41 existe. La norma prevé ese caso: un servidor que quiere ocultar que algo existe puede contestar **404**.

Acá la elección depende de qué puede **ver** quien pide:

| La persona | Código | Por qué |
| --- | --- | --- |
| No puede ver esa reserva | 404 | Que exista ya es un dato |
| La ve y no puede confirmarla | 403 | Ya sabe que existe; el 404 confundiría |
| No entró | 303 a `/entrar` | Primero hay que saber quién es |

El 303 es la elección de esta aplicación para sus páginas: manda al navegador a la entrada.

El orden sale de la tabla: primero «¿puede verla?», después «¿puede hacer esto?».

```python
def pedir_reserva(persona, accion, numero):
    reserva = buscar(numero)
    if reserva is None or not puede(persona, "ver", reserva):
        abort(404)
    if not puede(persona, accion, reserva):
        abort(403)
    return reserva
```

Fijate en el primer `if`. La reserva que no existe y la ajena salen **por la misma línea**. Si salieran por dos, con textos distintos como «No existe» y «No es tuya», el código sería el mismo y el texto contaría el secreto.

El 404 no esconde todo. Si los números van seguidos y una banda recibe el 40 y el 42, puede suponer que hubo un 41. No sabe de quién es ni qué dice.

## Una lista también es ver

La página que muestra todas las reservas tiene que preguntar por cada una. Es fácil cuidar `/reservas/41` y olvidarse de que el título de la 41 está en `/reservas`.

## Para completar

Caso ficticio: un taller de cerámica. Cada alumna o alumno ve sus piezas; quien hornea ve todas y anota cuándo salen. `persona_actual()` devuelve quién entró, o `None`. Pensá qué va en cada `…` y por qué. La primera razón está escrita.

```python
@app.post("/piezas/<int:numero>/salida")
def anotar_salida(numero):
    pieza = buscar(numero)
    if pieza is None or not puede(persona_actual(), …, pieza):
        abort(404)
    if not puede(persona_actual(), "anotar_salida", pieza):
        abort(…)
    …
```

1. En el primer hueco va `"ver"`, aunque el pedido sea para anotar: el 404 depende de si puede verla.
2. En el segundo va … porque, si llegó hasta ahí, esa persona …
3. En el tercero va lo que cambia la base. No puede ir más arriba, porque …

Para comparar: en el segundo va 403, porque esa persona ya ve la pieza. El tercero va al final, porque más arriba guardaría antes de preguntar.

> **Fuente:** la comprobación en el navegador ayuda pero no decide, adaptado de «Verify that Authorization Checks are Performed in the Right Location», y la comprobación en cada pedido, de «Validate the Permissions on Every Request», en la [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El 403 y la opción del 404, de [RFC 9110, §15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4), que solo se enlaza. Cambios: traducción, resumen y ejemplos propios.
