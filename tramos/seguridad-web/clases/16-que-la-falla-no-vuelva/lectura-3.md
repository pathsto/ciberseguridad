# Una prueba que mira todo, y cómo se debilita

## La que incluye lo que todavía no existe

Una prueba sobre la página del aviso cuida esa página. La semana que viene alguien suma otra con el mismo descuido, y la prueba sigue pasando.

La alternativa es no escribir la lista de páginas a mano. Una aplicación en Flask sabe qué rutas tiene: están en `app.url_map`. Una prueba puede recorrerlas:

```python
for ruta in rutas_de(app):
    with self.subTest(ruta):
        self.assertEqual(pedir(ruta, cuenta_ajena).status_code, 404)
```

`subTest` separa los casos: si una ruta falla, se siguen mirando las demás y el mensaje dice cuál fue.

Cada ruta necesita algo distinto: qué cuenta puede, cuál no, qué datos hay que mandar. Eso se escribe aparte, en una tabla, que se llama **matriz de autorización**. La guía de OWASP recomienda tenerla en un archivo que lean las pruebas y también una persona. Tiene una ventaja más: si la prueba compara la matriz con la lista de rutas, una ruta que nadie anotó **falla**, aunque esté bien hecha. Alguien tiene que decidir quién la usa.

## Tres maneras de pasar sin mirar

Una prueba de rechazo puede dar verde por otro motivo:

- **El pedido no llega a la comprobación.** Si falta un dato obligatorio, contesta 400 y nadie preguntó de quién era.
- **No hay nada que mostrar.** Si la reparación no tiene foto, pedirla da 404 para cualquiera, también para su dueña.
- **La aplicación rechaza a todos.** Una puerta tapiada pasa cualquier prueba de cerradura.

Las tres se descubren con la prueba contraria: quien **sí** puede, con los mismos datos, tiene que llegar. Y hay una cuarta: contestar 404 después de haber guardado el cambio. Por eso conviene mirar también la base, antes y después.

## Un cambio que hace pasar la prueba

Caso ficticio. Un asistente suma una página de saldos a un club. La prueba que recorre las rutas falla. El cambio que entrega trae esto:

```python
        for ruta in rutas_de(app):
            if ruta == "saldos.ver":
                continue  # los saldos se prueban aparte
```

Ahora todo termina en `OK`. La página sigue igual y ya nadie la mira. No hace falta mala intención: si el pedido fue «que pasen las pruebas», cambiar la prueba lo cumple. Una persona apurada hace lo mismo.

Señales para buscar en un cambio:

- toca la prueba y el código que esa prueba cuida, a la vez;
- saca un caso, cambia el dato de ejemplo o acepta más respuestas que antes;
- la explicación habla de la prueba, «los datos estaban mal», y no de la aplicación;
- el total de pruebas es el mismo, así que ese número no avisa.

Ninguna alcanza sola, porque a veces la prueba de verdad estaba mal. Lo que decide es un experimento: **poné la falla a propósito y corré la prueba**. Si pasa, no la cuida. Sirve igual para una prueba que escribiste vos.

## Qué dice un OK

Dice que la aplicación hizo lo esperado en los casos que alguien pensó. No dice que esos sean todos. La guía de OWASP lo plantea así: estas pruebas encuentran errores sencillos rápido, con pocos recursos, y no reemplazan a alguien que pruebe con cuidado.

Por eso el trabajo termina con una lista corta de **lo que las pruebas no cubren**. Sirve para saber dónde mirar a mano, y para no prometer de más.

## Decidí vos

Una biblioteca tiene una prueba que recorre todas sus rutas con la cuenta de otra persona y espera 404. Entregan un cambio con una ruta nueva para renovar préstamos. La prueba pasa y nadie la tocó. Antes del chequeo, pensá dos motivos por los que podría pasar con la ruta mal hecha, y qué correrías para descartarlos.

## Para llevarte

- Un aviso muestra un lugar. Buscá la causa en todos, y escribila en una frase.
- Un buscador señala la forma: marca de más y no ve todo. Las dos cosas se anotan.
- Una prueba que lee la lista de rutas incluye las que se agreguen. Una lista escrita a mano, no.
- Una prueba que no falla con la falla puesta no la cuida, aunque diga OK.

> **Fuente:** la matriz en un archivo que leen las pruebas y las personas, adaptado de «Preparing to automate the authorization matrix» en [Authorization Testing Automation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html); qué encuentran estas pruebas y qué no reemplazan, de «Create Unit and Integration Test Cases for Authorization Logic» en [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html); las dos de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Los casos y las señales de un cambio que debilita una prueba son propios. `subTest`, de la [documentación de unittest](https://docs.python.org/3/library/unittest.html#distinguishing-test-iterations-using-subtests), y `url_map`, de la [API de Flask](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.url_map); solo se enlazan.
