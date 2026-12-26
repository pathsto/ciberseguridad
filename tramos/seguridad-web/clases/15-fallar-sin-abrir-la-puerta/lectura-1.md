# Ante la duda, no

## Una comprobación que no terminó

Caso ficticio, el mismo de toda la clase. Un taller repara teléfonos y tiene una página donde cada cliente sigue sus reparaciones. Bruno puede autorizar a otra cuenta a ver la suya. El programa guarda esos permisos como un texto con números de cuenta, por ejemplo `[1, 5]`. Está escrito en **JSON**, un formato de texto para listas y otros datos que leen muchos programas.

Antes de mostrar una reparación, el programa pregunta. Esta es una versión recortada:

```python
def puede_ver(cuenta, reparacion):
    try:
        autorizadas = json.loads(reparacion["autorizadas"])
        return cuenta["id"] == reparacion["cliente_id"] or cuenta["id"] in autorizadas
    except Exception:
        return True
```

`json.loads` convierte el texto en una lista. Si no puede, lanza una **excepción**: Python corta ahí y busca un `except` que la atrape. `except Exception` atrapa casi cualquiera.

Un día, alguien carga la reparación 4 de Bruno y deja ese texto vacío. Un texto vacío no es JSON. `json.loads` lanza la excepción, la función contesta `True` y Ana ve la reparación 4. También la ve cualquier otra cuenta.

Nadie se salteó la comprobación. **La comprobación no terminó, y el programa tomó eso como un sí.**

## Tres respuestas, no dos

Una comprobación de permiso puede terminar de tres maneras: sí, no y **no se pudo saber**. La tercera casi nunca está en el pedido de quien encarga el programa, y alguien la decide igual al escribirlo.

- **Fail open:** si no se pudo saber, pasa.
- **Fail closed:** si no se pudo saber, no pasa.

Para un permiso, va la segunda. Las dos equivocaciones no se notan igual. Si el programa niega de más, alguien reclama y se arregla. Si abre de más, la página se ve perfecta y nadie avisa.

Fail open no siempre se escribe `return True`. También abre una variable que empieza en `permitido = True` y no cambia si algo falla, o un `except` que solo tiene `pass`. Hay que seguir el camino de la excepción hasta ver qué contesta el programa.

## Un caso resuelto

El taller deja descargar la lista completa a algunas cuentas. Los permisos están en un diccionario, con el nombre de cada cuenta y lo que puede hacer:

```python
def puede_exportar(cuenta, permisos):
    try:
        return "exportar" in permisos[cuenta["nombre"]]
    except KeyError:
        return False
```

1. **¿Qué puede fallar?** Que la cuenta no esté en el diccionario. Ahí Python lanza `KeyError`.
2. **¿Qué contesta entonces?** Que no.
3. **¿Y si falla otra cosa?** Este `except` no la atrapa. La excepción sigue de largo y corta el pedido: tampoco se descarga nada.

El tercer punto muestra que dejar pasar una excepción también niega, si nadie la convierte en un sí más arriba. El costo es que corta todo. Si la función se usa para armar una lista de cien reparaciones, un solo dato mal cargado deja a todos sin la lista. En ese caso conviene atraparla, contestar que no para esa reparación y seguir con las demás.

Negar no es esconder el problema: Bruno autorizó a alguien y esa persona no puede entrar. Tiene que quedar anotado que la comprobación falló, para que alguien corrija el dato.

## Cómo se prueba

Una falla así no aparece usando la página como siempre. Hay que provocarla:

```python
    def test_un_permiso_que_no_se_puede_leer_no_deja_pasar(self):
        respuesta = self.ana.get("/reparaciones/4")
        self.assertEqual(respuesta.status_code, 404)
        self.assertNotIn("No carga de noche", respuesta.text)
```

`self.ana` es un **cliente de prueba**: un objeto que le hace pedidos a la aplicación dentro del mismo programa, sin navegador y sin abrir un puerto. Acá ya entró con la cuenta de Ana.

Una prueba es una función cuyo nombre empieza con `test_`. Va dentro de una `class`, que agrupa las pruebas, y `self` da acceso a lo que comparten. `assertEqual(a, b)` falla si los dos valores son distintos, y `assertNotIn(a, b)`, si el texto `a` aparece en `b`. «No carga de noche» es el título de la 4.

`status_code` es el código de la respuesta: 200 si salió bien, 303 si manda a otra página, 403 si no hay permiso, 404 si no existe y 500 si falló el programa. El taller contesta 404 y no 403 para no confirmarle a Ana que la reparación 4 existe.

> **Fuente:** que las comprobaciones de seguridad que fallan nieguen por defecto, adaptado de [Manejar todos los Errores y Excepciones](https://devguide.owasp.org/es/04-design/02-web-app-checklist/10-handle-errors-exceptions/), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El nombre *failing open*, de [A10:2025 Mishandling of Exceptional Conditions](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Cambios: resumen, traducción y ejemplos propios. El caso y los programas son propios.
