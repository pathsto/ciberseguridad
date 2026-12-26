# Lo que el parche no dice solo

## Cuando la que cambia es la prueba

Un parche puede tocar también las pruebas que ya estaban. A veces corresponde. A veces es la manera de que pasen.

La pregunta que separa los dos casos: **¿cambió lo que se pidió, o cambió lo que se controla?**

Caso ficticio: la página de turnos de una pileta. Tres propuestas tocan la misma prueba, que decía esto:

```python
def test_anotarse(self):
    respuesta = self.cliente.post("/turnos", data={"nombre": "Ada", "hora": "10"})
    self.assertEqual(respuesta.status_code, 303)
    self.assertEqual(self.guardados(), [("Ada", 10)])
```

- **Primera.** Se pidió guardar también el carril. La última línea ahora espera `[("Ada", 10, 1)]`. Cambió lo pedido, y la prueba lo sigue: controla lo de antes y el dato nuevo.
- **Segunda.** Se pidió que la página confirme con el nombre. La última línea desapareció. Nadie pidió que los turnos se dejen de guardar, y ahora, si eso pasa, …
- **Tercera.** Se pidió otro color para el botón. El `303` pasó a ser `assertIn(respuesta.status_code, (200, 303, 500))`. La línea sigue ahí, pero …

Completá las dos razones antes de seguir. En las dos, lo que hay que hacer es volver a poner la comprobación como estaba y correr. Si pasa, sobraba el cambio en la prueba. Si falla, encontraste lo que tapaba.

Las líneas con `-` se leen con el mismo cuidado que las que tienen `+`. Una prueba que ya no está no falla nunca.

## Lo que está fuera del parche

Un parche muestra pocas líneas de alrededor. A veces el problema es algo que **no está**, y eso no aparece marcado con ningún signo.

Se busca comparando con lo que ya hay. Si llega una ruta nueva, abrí el archivo entero y mirá cómo hacen lo mismo las rutas vecinas. Si las otras empiezan preguntando algo y la nueva no, ahí hay una pregunta.

Esto importa sobre todo con los permisos. Una aplicación puede tener una **lista de rutas**, cada una con la acción que pide, y negar las que no figuran. Esa lista sabe qué ruta es y si tu cuenta puede hacer esa acción. **No sabe de quién es el dato** que está pidiendo ese número de la dirección. Eso lo tiene que preguntar la función, con el dato en la mano.

Por eso, para probar un permiso no alcanza con quien puede. Hacen falta los que no pueden: otra persona, y nadie.

## Lo que sobra

Se pidió una cosa y llegan tres. Las otras dos pueden andar bien y hasta ser buenas ideas. Igual vuelven, porque alguien las tiene que revisar, probar y mantener, y nadie decidió que hicieran falta. Van en otra propuesta, con su propio motivo. La guía de Google lo dice así: un cambio mínimo, que resuelve **una sola cosa**, con sus pruebas.

Un caso especial es la **dependencia nueva**: un paquete que se suma a la lista de lo que hay que instalar. Trae código que nadie del grupo escribió y que corre con los mismos permisos que la aplicación. A veces trae otros paquetes. Hay que actualizarla y seguir sus avisos. La pregunta es qué hace que no puedan hacer Python o lo que ya está instalado, con pocas líneas. Que tenga su versión y su hash dice que se va a instalar siempre el mismo archivo; no dice que haga falta.

## La descripción es una afirmación

«Pasan todas», «no cambia nada más», «como antes»: el mensaje de una propuesta dice lo que su autora o su autor cree que hizo. Sirve para saber dónde mirar. No es evidencia. Lo mismo vale si la escribió un agente, por seguro que suene.

> **Fuente:** mirar el archivo entero, de «Context», en [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), y el cambio mínimo que resuelve una sola cosa, de «What is Small?», en [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), de Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Cambios: traducción, resumen y ejemplos propios.
