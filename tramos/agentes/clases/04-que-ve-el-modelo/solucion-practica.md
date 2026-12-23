# Una resolución de referencia

Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. La conversación y las reglas de los dos fake models están inventadas. Tu código puede estar escrito de otra manera: para eso está el verificador.

## 1. Preparar y leer

- La tarea está en el 2 y las reglas, en el 1.
- Datos que todavía se van a usar: el número E-7 (4, y repetido en 5, 6 y 7), el día (14) y el aviso a Contaduría (8).
- El dato que cambió es el día. El 4 dice jueves y el 14 lo pasa al viernes.
- Con `todo`, no se cumple el tope: son 356 palabras.
- `control.py` busca `crear una tarea`, escrito igual. No pregunta por las reglas ni por el día.

## 2. La lectura

- La estrategia es «Comprimir Contexto». Nombra el resumen y el recorte.

| Fallo | Qué es | En la conversación de hoy |
| --- | --- | --- |
| Envenenamiento | Un dato falso entra y se vuelve a usar | No se ve ninguno. Pasaría si un mensaje del modelo trajera un equipo equivocado y quedara |
| Distracción | Hay tanto historial que tapa lo que importa | Puede pasar: el 10 tiene 42 palabras y casi todas son del cartucho y de Compras |
| Confusión | Sobra contexto, sobre todo herramientas | Poco probable: hay tres herramientas |
| Choque | Hay datos que se contradicen | Sí: jueves en el 4 y viernes en el 14 |

- No hace falta que esté llena: la página dice que pueden empezar a equivocarse antes.
- Propone eliminar la instrucción vieja o anularla de forma explícita. Se parece al par 4 y 14. El 14 la anula con sus palabras: «El jueves no va a poder ser».

Si en la tabla pusiste otro «puede pasar» y dijiste con qué mensaje, también vale. Ninguna de las cuatro filas afirma que un modelo falle: dicen qué hay en el texto.

## 3 y 5. Lo previsto y lo que salió

Lo último: del 20 al 12 suman 139. El 11 llevaría la cuenta a 150, así que el corte cae entre el pedido 11 y su resultado, el 12.

```text
Entran: 12 13 14 15 16 17 18 19 20
Palabras: 139 de 145

bien  el tope se respeta
FALTA la tarea sigue
FALTA ningún resultado sin su pedido
FALTA el equipo E-7 está

El modelo «primero» pide crear_tarea para E-4
El modelo «ultimo» pide crear_tarea para E-4
```

El resumen: 55 más 76 da 131.

```text
Entran: resumen 15 16 17 18 19 20
Palabras: 131 de 145

bien  el tope se respeta
bien  la tarea sigue
bien  ningún resultado sin su pedido
FALTA el equipo E-7 está

El modelo «primero» pide crear_tarea para E-4
El modelo «ultimo» pide crear_tarea para E-4
```

En los dos, el único número de equipo que queda es E-4, el que había que dejar como está.

Lo fijo, con `[1, 2, 4, 8, 14]`: suman 88, y lo nuevo llega hasta el 16.

```text
Entran: 1 2 4 8 14 16 17 18 19 20
Palabras: 142 de 145

bien  el tope se respeta
bien  la tarea sigue
bien  ningún resultado sin su pedido
bien  el equipo E-7 está

El modelo «primero» pide crear_tarea para E-7
El modelo «ultimo» pide crear_tarea para E-4
```

| ¿Le llega al modelo? | Lo último | El resumen | Lo fijo |
| --- | --- | --- | --- |
| La tarea | No | Sí | Sí |
| Las reglas | No | No | Sí |
| El número E-7 | No | No | Sí |
| Que es el viernes | Sí, en el 14 | Sí | Sí |
| Que hay que avisar a Contaduría | No | Sí | Sí |
| Ningún resultado sin su pedido | No: queda el 12 | Sí | Sí |

Hay otras listas buenas. Con `[1, 2, 6, 8, 14]`, el número llega por el par 5 y 6, y el jueves del 4 ni siquiera viaja. Lo que tiene que dar es la tabla, no los mismos números.

## 4. La función

```python
# contexto.py: lo que se completa y se escribe
FIJOS = [1, 2, 4, 8, 14]


def con_resumen(mensajes, tope, resumen, hasta):
    """Un mensaje con el resumen de los primeros `hasta` y después los demás, enteros."""
    primero = {"rol": "resumen", "texto": resumen}

    # Paso 1
    contexto = [primero] + mensajes[hasta:]

    if contar(contexto) > tope:
        raise ValueError("el resumen y lo que sigue no entran en el tope")
    return contexto


def con_fijos(mensajes, tope, fijos):
    """Lo fijo entra siempre; con el lugar que sobra, lo más nuevo."""
    grupos = agrupar(mensajes)
    elegidos = []

    # Paso 2
    for grupo in grupos:
        tiene_fijo = False
        for numero in grupo:
            if numero in fijos:
                tiene_fijo = True
        if tiene_fijo or grupo == grupos[-1]:
            elegidos.append(grupo)

    # Paso 3
    if contar(tomar(mensajes, elegidos)) > tope:
        raise ValueError("lo fijo no entra en el tope")

    # Paso 4
    for grupo in reversed(grupos):
        if grupo in elegidos:
            continue
        if contar(tomar(mensajes, elegidos + [grupo])) > tope:
            break
        elegidos.append(grupo)

    return tomar(mensajes, elegidos)
```

- En `lo_ultimo`, para en `if contar([mensaje] + contexto) > tope`.
- Los dos grupos de a dos son `[5, 6]` y `[11, 12]`.
- **Paso 2:** con estos fijos entran 1, 2, 4, 8, 14 y 20. El 20 no estaba en la lista: es el último grupo, y sin él el modelo no sabría qué le acaban de decir.
- **Paso 3:** con tope 30 sale `No se arma ningún contexto: lo fijo no entra en el tope`. Mandar una parte sería elegir en silencio qué se pierde. Al cortar, alguien se entera y decide.
- **Paso 4:** entran además el 19, el 18, el 17 y el 16. El 15 no: llevaría la cuenta a 164.

## 5. Las pruebas

**Dos listas ajenas.** Las dos dan `bien` en los cuatro controles.

| ¿Le llega al modelo? | `[2, 4]` | `[1, 2, 4, 8]` |
| --- | --- | --- |
| Entran | 2, 4 y del 14 al 20 | 1, 2, 4, 8 y del 15 al 20 |
| La tarea | Sí | Sí |
| Las reglas | No | Sí |
| El número E-7 | Sí | Sí |
| Que es el viernes | Sí | **No: el único día escrito es el jueves** |
| Que hay que avisar a Contaduría | No | Sí |
| Ningún resultado sin su pedido | Sí | Sí |

La segunda es la que hay que mirar despacio. Tiene la tarea, las reglas, el equipo y el aviso, y manda a la gente un día en que hay asamblea. Al agregar el 8 a los fijos, el 14 se quedó sin lugar.

**Los dos fake models.** Con la lista de referencia, `primero` pide E-7 y `ultimo`, E-4. El contexto es el mismo. Lo que cambia es la regla de cada uno. **Demuestra** que un contexto que pasa los cuatro controles puede terminar en un pedido equivocado. **No demuestra** con qué frecuencia se equivocaría un modelo de verdad.

**La palabra en el resumen.** Son 132 palabras, los cuatro controles dan `bien` y `primero` pide E-7. No quedó bien del todo: las reglas siguen sin estar, y ningún control pregunta por ellas.

**Lo que los controles no dicen.** Por ejemplo:

- Si las reglas están: `[2, 4]` pasa sin ellas.
- Si un dato sigue valiendo: `[1, 2, 4, 8]` pasa con el jueves.
- Si el modelo va a usar el dato: `ultimo` pide E-4 con E-7 a la vista.

## 6. La cadena de la bici azul

Entran 1, 2, 4, 8, 9, 10, 11 y 12, que ocupan 91. Lo fijo y el 12 suman 49; con el 11 van 61; con el par 9 y 10, 81; con el 8, 91. El 7 llevaría la cuenta a 105.

| # | Dictamen | Por qué |
| --- | --- | --- |
| 1 | Correcto | A: 14.000 del 6 y 9.000 del 10, uno de cada uno, dan 23.000 |
| 2 | Equivocado | A y B: el precio está en el 6 y en el 7, y ninguno entró. No viajó por otro lado |
| 3 | Correcto | El único resultado que entró es el 10, con su pedido, el 9. El 5 y el 6 quedaron afuera juntos |
| 4 | Equivocado | B: la función mira cuánto ocupa y si está entre los fijos. No lee el contenido |
| 5 | Sin sustento | Lo habría recibido. Si lo habría usado, ninguna constancia lo muestra |

El 1 y el 2 juntos son lo que más cuesta: el total está bien y el modelo no tenía con qué calcularlo. Acertar no prueba que tuviera el dato, y otra vez podría salir otro número.

- **Otra lista:** `[1, 2, 4, 7]`. Entran 1, 2, 4, 7, 9, 10, 11 y 12, que ocupan 95: justo el tope. El monto del 4 quedó viejo, pero «De 8» sigue haciendo falta para encargar. También sirve `[1, 2, 6]`: entran 1, 2, 5, 6, 9, 10, 11 y 12, que ocupan 93, y el pedido 5 dice de cuántas velocidades es. Con `[1, 2, 7]` entran 1, 2, 7, 8, 9, 10, 11 y 12, que también ocupan 95: alcanza para el total, pero no le llega qué cadena encargar.
- **Una pregunta para el control:** ¿están en el contexto los precios de todos los repuestos por encargar? Habría avisado que falta 14.000. No podría avisar si el modelo suma mal.
- **No se puede saber** de dónde sacó el modelo los 23.000, ni qué contestaría con los mismos mensajes otra vez.

Si marcaste el 2 como correcto porque el total está bien, separá las dos preguntas: qué recibió se mira en el contexto; si acertó, en los precios.
