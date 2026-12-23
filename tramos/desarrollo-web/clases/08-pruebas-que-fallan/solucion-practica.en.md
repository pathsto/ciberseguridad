---
original: 717947e39f94
---
# Solution: three tests and six changes

Your tests may have other names, other data and another order. What has to match is what they look at.

## 1. Read and get ready

1. `setUp()` runs once for each test: “will be called once per test”. A failure is a check that isn’t met; any other exception is an error: “Any other exceptions will be treated as errors”.
2. `response.text`, or `response.get_data(as_text=True)`. `response.data` gives the same thing in bytes.

The list comes from the query in `ver_lista`. The 303, the 422 and `creado_por` are in `cargar_arreglo`. The rules and the trimming of spaces, in `reglas.py`. The status `nuevo` is set by the database: it’s in `esquema.sql`.

## 2. The list

`poner` and `guardados` don’t start with `test`, so `unittest` doesn’t take them as tests. The three lines of `setUp`:

```python
        crear_base(self.base)
        app = create_app({"TESTING": True, "BASE": self.base})
        self.cliente = app.test_client()
```

## 3. The first three tests

```python
    def test_lista(self):
        self.poner("Luz quemada en el pasillo", "nuevo")
        self.poner("Canilla que gotea", "cerrado")
        respuesta = self.cliente.get("/arreglos")
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Luz quemada en el pasillo", respuesta.text)
        self.assertIn("Canilla que gotea", respuesta.text)

    def test_envio_valido(self):
        respuesta = self.cliente.post("/arreglos", data={
            "titulo": "Portón que no cierra", "detalle": "Queda abierto.", "sector": "Garaje"})
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(self.guardados(), [{
            "titulo": "Portón que no cierra", "detalle": "Queda abierto.", "sector": "Garaje",
            "estado": "nuevo", "creado_por": 1}])

    def test_envio_sin_titulo(self):
        respuesta = self.cliente.post("/arreglos", data={
            "titulo": "", "detalle": "Queda abierto.", "sector": "Garaje"})
        self.assertEqual(respuesta.status_code, 422)
        self.assertEqual(self.guardados(), [])
```

In the list, the two statuses are different because what was promised says “in any status”. With two new repairs, that part goes unchecked.

In the valid one, the whole row is compared. Comparing only the title also passes, and leaves the rest unchecked.

In the rejected one only one thing is wrong: the area is on the list. Without the `guardados()` line, you wouldn’t notice an application that reports the error and stores it anyway.

## 4. Six changes

| Change | What changes for whoever uses the application | Fails with these three |
| --- | --- | --- |
| 1 | Repairs in progress and closed ones disappear from the list | `test_lista` |
| 2 | It answers 303 and nothing is stored | `test_envio_valido` |
| 3 | It answers 422 and stores it anyway | `test_envio_sin_titulo` |
| 4 | Nothing: an internal function has another name | none |
| 5 | The detail is lost: the title is left in its place | `test_envio_valido` |
| 6 | A repair with an area that doesn’t exist gets in | **none** |

- In **2** and **3**, the status code is the right one. The line that looks at the database is what warns you. In 2 you have to look at it from another connection, as `guardados` does, or request the list afterwards: the connection that wrote the row would see it even if it hadn’t been confirmed.
- In **5** it depends on what you compare. If your test only looks at the title, or at how many rows there are, it passes. It’s easy to forget: neither the code, nor the number of rows, nor the list changes.
- In **6** it depends on which rule you chose to break. If it was the area, yours fails.
- In **4**, if something failed, your test imports `buscar_errores` by its name.

## 5. What nobody was looking at

With these three, 6 slips through. The other rejection is missing:

```python
    def test_envio_con_otro_sector(self):
        respuesta = self.cliente.post("/arreglos", data={
            "titulo": "Portón que no cierra", "detalle": "Queda abierto.", "sector": "Azotea"})
        self.assertEqual(respuesta.status_code, 422)
        self.assertEqual(self.guardados(), [])
```

At the end, 6 makes `test_envio_con_otro_sector` fail. 3 now makes **two** fail, `test_envio_sin_titulo` and `test_envio_con_otro_sector`, because both check that a rejection stores nothing. The other rows stay the same.

If none slipped through, an example of what you could remove: the `guardados()` line in the rejected one. Then 3 slips through.

**What it doesn’t show.** Nobody broke the 80-character rule or the page of each repair, and none of these tests looks at them. If someone changed the 80 to 8, `Portón que no cierra` would be rejected and you’d notice; if they changed it to 800, you wouldn’t. Nor do the tests say whether those rules are the ones the cooperative wants.

`revisar` ends like this. If you prepared your copy in English, you’ll see the same lines in English:

```text
bien   sin cambios, tus pruebas pasan, juntas y de a una
bien   avisan con lo que rompe y no con lo que no
bien   miran también lo que contestó la aplicación
bien   tu tabla
bien   la base de trabajo no cambió
Todo coincide.
```

## 6. The bicycle workshop

| Change | Fails | Why |
| --- | --- | --- |
| A | none | `test_rechaza_nueve_bicis` doesn’t send `nombre`. The 422 still arrives, because of the other rule |
| B | none | `test_reserva` counts the rows and doesn’t look at what’s in them |
| C | `test_falta_el_nombre` | It looks for the exact text of the message |
| D | `test_falta_el_nombre` | A 303 arrives, and the message isn’t there |

**The lines that change.** In `test_rechaza_nueve_bicis`, send a name too, so that the bicycles are the only thing wrong. In `test_reserva`, compare the row:

```python
    respuesta = self.cliente.post("/turnos", data={"nombre": "Ema", "bicis": "9"})
```

```python
    self.assertEqual(self.guardados(), [("Ema", 2)])
```

**In C, the test is what you correct.** The workshop asked for that text, and the rule is still the same. The failure isn’t anyone’s error: it warned that something visible changed, and someone had to confirm it. Looking at the 422 and at nothing being stored wouldn’t depend on the text. It’s also fine to keep the message, with its new words, if you want to make sure the person knows what’s missing.

**Lorena’s sentence doesn’t hold up.** The test exists and passes, but it also passes without the rule. Its name says what Lorena wanted to test; what it does test is told by the data it sends.

## From reading 2, “To complete”

```python
        self.assertEqual(self.guardados(), [])
```

Without it, the test would still pass if someone stored the order before checking the name: it would answer 422 and the row would be left there.
