# Una prueba que primero falla

## Por qué se escribe antes

Vas a cambiar un sistema que otras personas usan mañana. Hacen falta dos respuestas: si lo prohibido quedó cerrado y si el trabajo sigue saliendo. Mirar el código y pensar «ahora está bien» no contesta ninguna.

La secuencia es siempre la misma:

1. Escribís una **prueba** (*test*): un programa corto que intenta lo que no corresponde y dice qué tendría que pasar.
2. La corrés **antes de arreglar nada**. Tiene que fallar.
3. Leés **por qué** falló. Tiene que ser por el problema que querés cerrar.
4. Hacés el cambio más chico que lo resuelve.
5. La corrés otra vez: pasa. Después corrés el uso normal completo.

El paso 2 parece un trámite y es el que da valor a los demás. Una prueba que nunca viste fallar puede estar mirando otra cosa, y entonces pasa siempre, con defensa o sin ella.

## Un caso resuelto

Caso ficticio. La web de una ludoteca muestra la ficha de cada socio. Esta es la función:

```python
def ver_ficha(persona, ficha):
    return 200, f"{ficha['nombre']}, {ficha['telefono']}"
```

No mira quién la pide. La regla es: cada socio ve su ficha, y el equipo las ve todas. La prueba usa `unittest`, que viene con Python. Cada función que empieza con `test` es una prueba, y `assertEqual` compara lo que pasó con lo que tenía que pasar:

```python
def test_ficha_ajena(self):
    codigo, texto = ver_ficha(BRUNO, FICHA_DE_ADA)
    self.assertEqual(codigo, 403, "Bruno vio la ficha de Ada")
    self.assertEqual(ver_ficha(ADA, FICHA_DE_ADA)[0], 200)
    self.assertEqual(ver_ficha(DELFINA, FICHA_DE_ADA)[0], 200)
```

El código 403 quiere decir «tu cuenta no puede». Se corre, y falla:

```text
AssertionError: 200 != 403 : Bruno vio la ficha de Ada
```

Es el motivo esperado: vio lo que no debía. Ahora sí, el cambio:

```python
def ver_ficha(persona, ficha):
    if persona["rol"] == "socio" and persona["id"] != ficha["id"]:
        return 403, "Esa ficha no es tuya"
    return 200, f"{ficha['nombre']}, {ficha['telefono']}"
```

La prueba pasa. Mirá tres decisiones:

- **Los dos últimos renglones prueban lo necesario.** Sin ellos, una función que contesta 403 a todo el mundo también pasaría.
- **Delfina es del equipo.** Si el cambio se olvidara del rol, ella dejaría de ver las fichas, y la prueba lo diría.
- **El mensaje dice qué pasó**, no «error». Dentro de tres meses alguien va a leer solo ese renglón.

## Fallar no alcanza: importa por qué

Una prueba puede fallar por algo que no tiene nada que ver con el problema:

| Lo que ves | Qué quiere decir |
| --- | --- |
| `AssertionError: 200 != 403` | Llegó a comparar, y el sistema dejó pasar lo prohibido. Es lo que buscabas |
| `KeyError: 'telefono'` | La prueba se rompió antes de comparar. No sabés nada de la defensa |
| `AssertionError: 409 != 403` | Llegó a comparar, y se frenó por otra cosa. 409 es «eso ya no se puede hacer»: quizás alguien ya había aceptado el pedido |

El tercer caso es el que engaña. El pedido fue rechazado, y no por quién lo mandó. Pasa cuando la prueba usa un dato que ya cambió. Por eso **cada prueba arma sus propios datos**: crea un pedido nuevo y después intenta aceptarlo con la cuenta equivocada.

> **Fuente:** la forma de una prueba y qué hace `assertEqual`, de «Ejemplo sencillo» en [unittest](https://docs.python.org/es/3/library/unittest.html), de Python Software Foundation. Solo enlace. El caso, el código y la tabla son propios.
