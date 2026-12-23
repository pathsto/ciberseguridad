# Solución: tres pruebas y seis cambios

Tus pruebas pueden tener otros nombres, otros datos y otro orden. Lo que tiene que coincidir es qué miran.

## 1. Leer y preparar

1. `setUp()` corre una vez por cada prueba: «llamará para cada prueba que se ejecute» o, más abajo y sin traducir, «will be called once per test». Una falla es una comprobación que no se cumple; cualquier otra excepción es un error: «Any other exceptions will be treated as errors».
2. `response.text`, o `response.get_data(as_text=True)`. `response.data` da lo mismo en bytes.

La lista sale de la consulta de `ver_lista`. El 303, el 422 y `creado_por` están en `cargar_arreglo`. Las reglas y el recorte de los espacios, en `reglas.py`. El estado `nuevo` lo pone la base: está en `esquema.sql`.

## 2. La lista

`poner` y `guardados` no empiezan con `test`, así que `unittest` no las toma como pruebas. Las tres líneas de `setUp`:

```python
        crear_base(self.base)
        app = create_app({"TESTING": True, "BASE": self.base})
        self.cliente = app.test_client()
```

## 3. Las tres primeras pruebas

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

En la lista, los dos estados son distintos porque lo prometido dice «en cualquier estado». Con dos arreglos nuevos, esa parte queda sin mirar.

En el válido se compara la fila entera. Comparar solo el título también pasa, y deja sin mirar el resto.

En el rechazado está mal una sola cosa: el sector es de la lista. Sin la línea de `guardados()`, no se notaría una aplicación que avisa el error y guarda igual.

## 4. Seis cambios

| Cambio | Qué cambia para quien usa la aplicación | Falla con estas tres |
| --- | --- | --- |
| 1 | Los arreglos en curso y cerrados desaparecen de la lista | `test_lista` |
| 2 | Contesta 303 y no queda nada guardado | `test_envio_valido` |
| 3 | Contesta 422 y guarda igual | `test_envio_sin_titulo` |
| 4 | Nada: una función interna tiene otro nombre | ninguna |
| 5 | El detalle se pierde: queda el título en su lugar | `test_envio_valido` |
| 6 | Entra un arreglo con un sector que no existe | **ninguna** |

- En el **2** y el **3**, el código de respuesta es el correcto. Avisa la línea que mira la base. En el 2 hace falta mirarla desde otra conexión, como hace `guardados`, o pedir la lista después: la conexión que escribió vería la fila aunque no se haya confirmado.
- En el **5** depende de qué compares. Si tu prueba mira solo el título, o cuántas filas hay, pasa. Es fácil de olvidar: no cambia el código, ni la cantidad de filas, ni la lista.
- En el **6** depende de qué regla elegiste romper. Si fue el sector, falla la tuya.
- En el **4**, si te falló algo, tu prueba importa `buscar_errores` por su nombre.

## 5. Lo que nadie miraba

Con estas tres se escapa el 6. Falta el otro rechazo:

```python
    def test_envio_con_otro_sector(self):
        respuesta = self.cliente.post("/arreglos", data={
            "titulo": "Portón que no cierra", "detalle": "Queda abierto.", "sector": "Azotea"})
        self.assertEqual(respuesta.status_code, 422)
        self.assertEqual(self.guardados(), [])
```

Al final, el 6 hace fallar `test_envio_con_otro_sector`. El 3 pasa a hacer fallar **dos**, `test_envio_sin_titulo` y `test_envio_con_otro_sector`, porque las dos miran que un rechazo no guarde. Las demás filas quedan igual.

Si no se te escapó ninguno, un ejemplo de lo que podías quitar: en el rechazado, la línea de `guardados()`. Se escapa el 3.

**Qué no demuestra.** Nadie rompió la regla de los 80 caracteres ni la página de cada arreglo, y ninguna de estas pruebas las mira. Si alguien cambiara el 80 por 8, `Portón que no cierra` sería rechazado y se notaría; si lo cambiara por 800, no. Las pruebas tampoco dicen si esas reglas son las que quiere la cooperativa.

`revisar` termina así:

```text
bien   sin cambios, tus pruebas pasan, juntas y de a una
bien   avisan con lo que rompe y no con lo que no
bien   miran también lo que contestó la aplicación
bien   tu tabla
bien   la base de trabajo no cambió
Todo coincide.
```

## 6. El taller de bicicletas

| Cambio | Falla | Por qué |
| --- | --- | --- |
| A | ninguna | `test_rechaza_nueve_bicis` no manda `nombre`. El 422 sigue llegando, por la otra regla |
| B | ninguna | `test_reserva` cuenta las filas y no mira qué tienen |
| C | `test_falta_el_nombre` | Busca el texto exacto del aviso |
| D | `test_falta_el_nombre` | Llega un 303, y el aviso no está |

**Las líneas que cambian.** En `test_rechaza_nueve_bicis`, mandar también un nombre, así lo único malo son las bicicletas. En `test_reserva`, comparar la fila:

```python
    respuesta = self.cliente.post("/turnos", data={"nombre": "Ema", "bicis": "9"})
```

```python
    self.assertEqual(self.guardados(), [("Ema", 2)])
```

**En el C se corrige la prueba.** El taller pidió ese texto, y la regla sigue igual. La falla no es un error de nadie: avisó que cambió algo que se ve, y alguien tuvo que confirmarlo. Mirar el 422 y que no se guarde nada no dependería del texto. Vale dejar también el aviso, con sus palabras nuevas, si se quiere cuidar que la persona sepa qué falta.

**La frase de Lorena no se sostiene.** La prueba existe y pasa, pero pasa también sin la regla. Su nombre dice lo que quiso probar; lo que prueba lo dicen los datos que manda.

## De la lectura 2, «Para completar»

```python
        self.assertEqual(self.guardados(), [])
```

Sin ella, la prueba seguiría pasando si alguien guardara el encargo antes de comprobar el nombre: contestaría 422 y la fila quedaría.
