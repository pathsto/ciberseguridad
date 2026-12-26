# Qué se pidió y qué llegó

## Un cambio que dice que anda

Caso ficticio. Una cocina comunitaria anota las viandas que pide cada persona. Alguien del grupo escribe este pedido:

> Que nadie pueda pedir más de 6 viandas por día.

Al rato llega la propuesta, con un mensaje: «Listo. Agregué el control y sus pruebas. Pasan todas». Puede haberla escrito una persona o un agente. Para decidir si entra da lo mismo: se mira qué cambia y qué lo demuestra.

El cambio viene en un **parche** (*patch*): un archivo de texto con las líneas que salen, con `-`, las que entran, con `+`, y algunas de alrededor, que no cambian y empiezan con un espacio.

```diff
 def anotar(base, persona, dia, cantidad):
+    if cantidad > 6:
+        raise ValueError("Hasta 6 viandas por día.")
     base.execute("INSERT INTO viandas (persona, dia, cantidad) VALUES (?, ?, ?)", (persona, dia, cantidad))
     base.commit()
```

Las pruebas que trae anotan 6 viandas, y entran; después intentan anotar 7, y no entran. Pasan las dos.

## Cuatro preguntas, en orden

**1. ¿Qué se pidió?** Se lee antes que el código, y se escribe un caso que tiene que andar y otro que no. Acá: 6 en un día, sí; 7 en un día, no. ¿Y 5 a la mañana y 5 a la tarde? El pedido dice «por día», así que tampoco.

**2. ¿El cambio lo hace?** `cantidad` es lo que trae **este** envío. Nadie suma lo que esa persona ya pidió ese día. Con 5 y 5, las dos entran, y quedan 10. No hace lo pedido.

**3. ¿Conserva lo que ya andaba?** Sí: no saca ninguna línea, y lo que se podía anotar con 6 o menos se sigue pudiendo.

**4. ¿Trae algo que nadie pidió?** No.

La propuesta **vuelve**, por la segunda. Y el mensaje dice la verdad: las pruebas pasan. El problema es que ninguna hace dos envíos el mismo día.

## Volver, con evidencia

«No me convence» no le sirve a quien tiene que corregir. Una devolución útil trae dos cosas.

**La línea:** `if cantidad > 6:` mira un solo envío.

**Una prueba que lo muestra:** falla con la propuesta como llegó y pasa cuando se corrige.

```python
def test_dos_envios_del_mismo_dia(self):
    anotar(self.base, "Ada", "2026-12-07", 5)
    with self.assertRaises(ValueError):
        anotar(self.base, "Ada", "2026-12-07", 5)
```

`assertRaises` exige que adentro se lance ese error. Con la propuesta, no se lanza, y la prueba falla. Con esta corrección, pasa:

```python
def anotar(base, persona, dia, cantidad):
    ya = base.execute(
        "SELECT coalesce(sum(cantidad), 0) FROM viandas WHERE persona = ? AND dia = ?", (persona, dia)
    ).fetchone()[0]
    if ya + cantidad > 6:
        raise ValueError("Hasta 6 viandas por día.")
    base.execute("INSERT INTO viandas (persona, dia, cantidad) VALUES (?, ?, ?)", (persona, dia, cantidad))
    base.commit()
```

`coalesce(…, 0)` da 0 cuando todavía no hay nada que sumar.

¿Por qué tiene que fallar **antes**? Una prueba que pasa con las dos versiones no distingue la mala de la buena. Y si falla en las dos, no muestra que la corrección sirva.

## Entrar no es ser perfecta

La guía de revisión de Google dice que no existe el código perfecto: lo que se busca es que el cambio mejore el conjunto. Si una propuesta hace lo pedido, conserva lo que había y no trae nada de más, entra, aunque vos hubieras elegido otro nombre para una variable. Devolver por gusto también tiene un costo: alguien vuelve a trabajar y lo pedido llega más tarde.

> **Fuente:** la pregunta de si las pruebas fallan cuando el código está roto, y mirar cada línea, de «Tests» y «Every Line», en [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html); que no hay código perfecto, de [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html), las dos de Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Cambios: traducción, resumen, orden y ejemplo propios. El caso es propio, y su código se corrió en la prueba del laboratorio.
