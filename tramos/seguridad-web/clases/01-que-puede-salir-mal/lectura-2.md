# Una ruta por vez, leyendo el código

Para comparar con tu hoja: «…y se nota porque el registro tiene su nombre, la partitura y la hora». También sirve otro resultado, si muestra quién fue.

## Qué es una ruta

Una aplicación web recibe **pedidos**. Cada uno trae un **método** y una dirección: `GET` pide ver algo y `POST` manda datos, casi siempre para cambiar algo. La aplicación contesta con un número:

| Respuesta | Qué quiere decir |
| --- | --- |
| 200 | Acá está |
| 302 | Andá a esta otra dirección |
| 403 | Entendí el pedido y no te dejo |
| 404 | Eso no está, o no te digo si está |

Una **ruta** (*route*) une una dirección con la función que la atiende. Cada ruta es una puerta: por ahí entra lo que escribió otra persona. La página del coro es una manera de llegar; un programa puede mandar el mismo pedido sin abrirla. Por eso, que un botón no aparezca no cierra la ruta.

## Una ruta resuelta

**Caso ficticio.** Sigue el sitio del coro. Está hecho con **Flask**, una biblioteca de Python para aplicaciones web:

```python
@app.post("/partituras/<int:numero>/borrar")
def borrar(numero):
    exigir_rol("archivo")
    conectar().execute("DELETE FROM partituras WHERE numero = ?", (numero,))
    conectar().commit()
    return redirect("/partituras")
```

El renglón con `@` registra la ruta. `<int:numero>` es la parte que cambia: un número entero, que la función recibe con ese nombre. `exigir_rol` y `conectar` son funciones del propio sitio.

Con cada ruta se contestan cuatro preguntas:

| Pregunta | En esta ruta |
| --- | --- |
| **¿Quién la usa?** | Quien archiva |
| **¿Qué datos toca?** | Borra una partitura, la del número que llega en la dirección |
| **¿Qué límites cruza?** | Dos: de una persona al programa del coro, y de cualquiera que entró a quien archiva |
| **¿Qué comprueba el código, y dónde?** | El rol, en el primer renglón de la función |

El pedido llega de afuera del límite aunque lo mande quien archiva: el programa no ve quién está sentado del otro lado, solo lo que llega.

## Tres clases de regla

- **Por función:** quién puede usar la ruta. «Solo quien archiva borra».
- **Por dato:** sobre cuáles. «Cada persona ve sus propias ausencias, no las de otra».
- **Por campo:** qué parte. «Quien canta cambia su teléfono, pero no su rol».

Una ruta puede necesitar las tres. ASVS, una lista de OWASP con requisitos para comprobar aplicaciones, pide tenerlas **escritas** antes de mirar si el código las cumple: las dos primeras en su nivel 1 y la tercera en el 2.

## La lista la tiene el programa

El README cuenta las rutas que alguien se acordó de anotar. Las rutas se pueden registrar en más de un archivo y sumarse un viernes a la tarde. La lista que vale es la que usa la aplicación para decidir quién contesta. En Flask se llama `url_map`, y un script la puede leer.

Que una ruta no figure en el README no prueba mala intención. Dice algo más simple: probablemente nadie se preguntó qué puede salir mal ahí.

## Para completar

```python
@app.get("/ausencias/<int:numero>")
def ausencia(numero):
    return render_template("ausencia.html", ausencia=buscar(numero))
```

`render_template` arma la página. Contestá las cuatro preguntas en tu hoja. En la última hay algo que este fragmento no muestra: anotá qué te falta leer.

> **Fuente:** las reglas por función, por dato y por campo, y sus niveles, de V8.1 de [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Cómo se registra una ruta y se recibe una parte variable, de «Routing», en el [Quickstart de Flask](https://flask.palletsprojects.com/en/stable/quickstart/#routing), que solo se enlaza. Las cuatro preguntas y el caso son propios.
