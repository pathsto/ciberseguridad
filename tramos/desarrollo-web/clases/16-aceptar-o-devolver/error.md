# El informe sobre el horno

Caso ficticio. Un taller de cerámica anota con un programa los turnos del horno. Este es el código antes del cambio:

```python
def turnos(base):
    return base.execute("SELECT id, persona FROM turnos ORDER BY id").fetchall()


def reservar(base, persona, dia):
    base.execute("INSERT INTO turnos (persona, dia) VALUES (?, ?)", (persona, dia))
    base.commit()


def cancelar(base, numero, persona):
    base.execute("DELETE FROM turnos WHERE id = ? AND persona = ?", (numero, persona))
    base.commit()
```

`id` es la clave primaria de la tabla. Lo prometido: cada persona cancela solo sus turnos.

Se pidió: **«Que `cancelar` devuelva `True` si borró el turno, y `False` si no borró nada»**. Llegó esta propuesta, que dice «pasan todas las pruebas»:

```diff
--- a/horno.py
+++ b/horno.py
@@ -8,5 +8,6 @@
 
 
 def cancelar(base, numero, persona):
-    base.execute("DELETE FROM turnos WHERE id = ? AND persona = ?", (numero, persona))
+    borrados = base.execute("DELETE FROM turnos WHERE id = ?", (numero,)).rowcount
     base.commit()
+    return borrados == 1
--- a/test_horno.py
+++ b/test_horno.py
@@ -13,9 +13,9 @@
         reservar(self.base, "Ema", "2026-12-09")
 
     def test_cancelar(self):
-        cancelar(self.base, 1, "Ema")
+        self.assertTrue(cancelar(self.base, 1, "Ema"))
         self.assertEqual(turnos(self.base), [])
 
-    def test_cancelar_ajeno(self):
-        cancelar(self.base, 1, "Iris")
-        self.assertEqual(turnos(self.base), [(1, "Ema")])
+    def test_cancelar_dos_veces(self):
+        cancelar(self.base, 1, "Ema")
+        self.assertFalse(cancelar(self.base, 1, "Ema"))
```

`rowcount` es cuántas filas tocó la orden. `setUp` crea una base nueva para cada prueba y reserva el turno 1, de Ema.

Alguien revisó la propuesta y dejó este informe. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada una, decidí si es correcta. Para las equivocadas, escribí **la evidencia que la refuta**, con la línea que lo muestra, y **la prueba mínima**: qué llamarías, con qué base, y qué esperás ver. Para las correctas, escribí qué las sostiene. Se resuelve leyendo.

> **Informe**
>
> 1. Es cierto que las dos pruebas que quedaron pasan con la propuesta.
> 2. `test_cancelar` cambió porque cambió lo pedido: ahora mira también lo que devuelve.
> 3. `cancelar` sigue recibiendo `persona`, así que sigue cuidando los turnos ajenos.
> 4. Con la propuesta, Iris puede cancelar el turno 1, que es de Ema, y recibe `True`.
> 5. `test_cancelar_dos_veces` reemplaza a la que se fue: el turno ajeno sigue probado.
> 6. Si se vuelve a poner `test_cancelar_ajeno` tal como estaba, falla con la propuesta.
> 7. Antes, si Iris intentaba cancelar el turno de Ema, el programa se frenaba con un error.
> 8. Si se devuelven al `DELETE` el `AND persona = ?` y su valor, se cumplen a la vez lo pedido y lo prometido.
> 9. `cancelar(base, 1, "Ema")` no puede borrar dos turnos, porque no hay dos con el mismo `id`.

Con este informe el taller va a decidir si la propuesta entra: lo que no corrijas, lo va a dar por cierto.
