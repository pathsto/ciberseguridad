# Una regla por campo, y una función que las aplica

## Decir qué se acepta

Antes de escribir código conviene completar una tabla. Para cada campo: si puede faltar, qué largo o qué valores acepta y qué se le dice a quien no cumple. La del centro cultural:

| Campo | ¿Obligatorio? | Se acepta | Si no |
| --- | --- | --- | --- |
| `nombre` | Sí | De 1 a 60 caracteres, los que sean | «Escribí tu nombre.» o «Usá 60 caracteres o menos.» |
| `taller` | Sí | Exactamente uno de los tres | «Elegí un taller de la lista.» |
| `lugares` | Sí | 1, 2, 3 o 4 | «Podés reservar de 1 a 4 lugares.» |

La columna del medio dice **qué se acepta**, no qué se prohíbe. Lo que no figura queda afuera, aunque a nadie se le haya ocurrido. Escribir «que no sea Buceo» es otra cosa: frena Buceo y deja pasar Esquí.

Hay dos preguntas distintas. La **forma**: ¿es un texto de hasta 60 caracteres?, ¿es un número? El **sentido**: ¿tiene lógica para lo que se está haciendo? `lugares=0` es un número bien escrito y no reserva nada.

## Un apóstrofo no es un ataque

A veces alguien propone prohibir signos «por seguridad»: nada de apóstrofos, ni `<`, ni `;`. Eso rechaza a quien se llama D'Arco, y no protege la base ni la página.

Cada protección va en otro lugar. Al hablar con la base, el dato va aparte de la consulta, con un `?`: `INSERT INTO inscripciones (nombre) VALUES (?)`. Así el apóstrofo es una letra más. Al armar la página, la plantilla escribe `<` como `&lt;` y se ve como texto. La validación contesta otra pregunta: si ese dato sirve para lo que hacemos.

## Primero limpiar, después revisar

```python
TALLERES = ["Cerámica", "Coro", "Grabado"]


def limpiar(formulario):
    return {
        campo: formulario.get(campo, "").strip()
        for campo in ("nombre", "taller", "lugares")
    }
```

- **Toma tres campos y nada más.** Si llega un cuarto, `pagado=si`, queda afuera. El servidor decide qué lee.
- **`get(campo, "")`** da un texto vacío si el campo no llegó. Con `formulario[campo]`, Flask corta ahí mismo y contesta **400**, con una página suya que no dice qué campo falta.
- **`strip()`** saca los espacios de las dos puntas. Tres espacios quedan en `""`, y «no vacío» empieza a significar algo.

Lo que devuelve `limpiar` es lo que se revisa **y también lo que se guarda**. Si se revisa una versión y se guarda otra, la regla se cumplió sobre un dato que no quedó en ningún lado.

## La función

```python
def revisar(datos):
    errores = {}
    if not datos["nombre"]:
        errores["nombre"] = "Escribí tu nombre."
    elif len(datos["nombre"]) > 60:
        errores["nombre"] = "Usá 60 caracteres o menos."
    if datos["taller"] not in TALLERES:
        errores["taller"] = "Elegí un taller de la lista."
    if datos["lugares"] not in ("1", "2", "3", "4"):
        errores["lugares"] = "Podés reservar de 1 a 4 lugares."
    return errores
```

- Devuelve un diccionario: la clave es el campo y el valor, el motivo. Si está vacío, no hay errores.
- Entre campos se usa `if` y no `elif`, para juntar **todos** los errores. Si la función terminara en el primero, quien se equivocó en tres campos necesitaría tres intentos.
- `"1"` va entre comillas. De un formulario llegan siempre textos: `lugares` vale `"2"`, no `2`. Recién después de revisarlo, `int(datos["lugares"])` es seguro.
- El motivo dice **qué hacer**. «Dato inválido» no ayuda a corregir.

La función no sabe nada de rutas ni de HTML. Por eso se puede probar sin servidor, con un diccionario escrito a mano: `revisar({"nombre": "", "taller": "Coro", "lugares": "9"})` tiene que devolver dos errores.

## Para completar

Caso ficticio: una biblioteca presta salas de estudio. Llegan `sala`, que es Norte o Sur; `personas`, de 2 a 8, y `motivo`, que **se puede dejar vacío** y tiene hasta 100 caracteres. Pensá qué va en cada `…`. La primera razón está escrita.

```python
def revisar(datos):
    errores = {}
    if datos["sala"] not in …:
        errores["sala"] = "Elegí Norte o Sur."
    if datos["personas"] not in …:
        errores["personas"] = "La sala es para 2 a 8 personas."
    if …:
        errores["motivo"] = "Usá 100 caracteres o menos."
    return errores
```

1. En el primero va `("Norte", "Sur")`, porque son los únicos valores que existen, los ofrezca o no la página.
2. En el segundo va … porque lo que llega es …
3. En el tercero va … y no hace falta preguntar si está vacío, porque …

> **Fuente:** forma y sentido, las reglas por tipo de campo, aceptar en lugar de prohibir y el ejemplo del apóstrofo, adaptado de «Input Validation Strategies» y «Allowlist vs Denylist», en [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El 400 de un campo que falta, de «The Request Object», en el [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object) de Flask, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplos propios. El código se corrió en la prueba del laboratorio.
