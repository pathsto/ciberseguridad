# Cuándo, y lo que no se puede saber (8 min)

Una línea puede llevar además un `Condition`: solo cuenta si se cumple. La condición mira **datos que vienen con el pedido**, por ejemplo una etiqueta que tiene el objeto.

```json
"Condition": {
  "StringEquals": { "s3:ExistingObjectTag/estado": "publicado" }
}
```

Se lee: «cuando la etiqueta `estado` del objeto es `publicado`». En esta clase usamos tres comparaciones:

| Operador | Se cumple si | ¿Usa `*` y `?`? |
| --- | --- | --- |
| `StringEquals` | El dato es igual | No. Un `*` ahí es un asterisco |
| `StringLike` | El dato coincide con el patrón | Sí |
| `StringNotEquals` | El dato **no** es igual | No |

Si hay varios valores en una lista, a las dos primeras les alcanza con uno; `StringNotEquals` pide que no sea ninguno. Si hay varias condiciones, se tienen que cumplir todas.

## Cuando el dato no viene

¿Y si el objeto no tiene la etiqueta? El pedido no trae el dato, y cada operador contesta algo distinto:

- `StringEquals` y `StringLike`: **no se cumple.** No hay nada que comparar.
- `StringNotEquals`: **se cumple.** Lo que no está no es igual a `publicado`.

El efecto depende de dónde esté la condición. Con un archivo sin etiqueta:

| Línea | ¿Se cumple? | Qué pasa |
| --- | --- | --- |
| `Allow` si `estado` es igual a `publicado` | No | No se permite |
| `Deny` si `estado` es distinto de `publicado` | Sí | Se prohíbe |
| `Allow` si `estado` es distinto de `reservado` | **Sí** | **Se permite** |

La tercera parece cuidadosa y deja pasar todo lo que nadie etiquetó.

## Dos rechazos que no son lo mismo

En los dos casos el pedido se rechaza hoy. En S3 y dentro de una cuenta, el mensaje de error de AWS suele decir cuál fue, pero muchos programas muestran solo «acceso denegado». En las políticas se distinguen así:

- **No hay permiso:** ninguna línea lo permite. AWS lo llama *implicit deny*. Si mañana alguien suma un `Allow`, pasa.
- **Está prohibido:** un `Deny` coincide. AWS lo llama *explicit deny*. Si mañana alguien suma un `Allow`, sigue rechazado.

Si algo no tiene que pasar nunca, que hoy se rechace no alcanza: mirá por cuál de los dos.

## Cuando la respuesta es «no lo puedo evaluar»

Las políticas de AWS tienen muchos más elementos. Por ejemplo, `NotAction` quiere decir «todas las acciones menos estas». En esta clase leemos un **recorte**: `Effect`, `Principal`, `Action`, `Resource` y esas tres condiciones, sobre S3 y dentro de una sola cuenta.

Si una política que toca el pedido trae otra cosa, la respuesta es **«no lo puedo evaluar»**, y decimos qué la frenó. No es «no hay permiso»: saltear una línea que no entendemos podría esconder un `Deny`, o un `Allow` enorme.

## Un caso para decidir

**Caso ficticio.** Un coro guarda grabaciones en un depósito. `role/pagina` tiene una sola línea: `Allow`, leer, todo el depósito, si `sala` es distinta de `ensayo`. Alguien sube una grabación y se olvida de ponerle la etiqueta. Anotá si la página la puede leer y qué cambiarías. El chequeo empieza por ahí.

## Para llevarte

- Todo empieza denegado; hace falta un `Allow`; un `Deny` gana siempre.
- Leé todas las líneas de las dos políticas: la de quien pide y la del depósito.
- Un comodín compara letras. Lo que empieza igual también entra.
- Preguntá qué pasa si el dato de la condición no viene.
- «No hay permiso», «está prohibido» y «no lo puedo evaluar» son tres respuestas distintas.

> **Fuentes:** los operadores y qué dan cuando falta el dato, de [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html); varios valores y varias condiciones, de [Conditions with multiple context keys or values](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-logic-multiple-context-keys-or-values.html); los dos rechazos, de [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html); lo que dice el mensaje de error, de [Troubleshoot access denied (403 Forbidden) errors in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshoot-403-errors.html). Son de Amazon Web Services, en inglés, solo enlazadas y con palabras propias. El recorte y el coro son de esta clase.
