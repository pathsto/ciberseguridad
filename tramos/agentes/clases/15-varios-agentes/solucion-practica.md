# Una resolución de referencia

Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Lo que contestan los modelos está inventado, así que las tuyas tienen que dar igual. Tu código puede estar escrito de otra manera: para eso está el verificador.

## 1. Preparar y mirar

- Piden un cambio el 2, el 3, el 4 y el 6. El 1 y el 5 son consultas: la base tiene que quedar igual. En el 4 tiene que quedar `20:00`.
- El ayudante recibe el encargo escrito como texto, y nada más. El pedido de la persona no le llega.
- Quien revisa recibe el pedido y el resumen de quien hizo.
- En `del_ayudante = contrato.permiso_para(encargo, permiso)`.

## 2. Las lecturas

**Why Do Multi-Agent LLM Systems Fail?**

- Las de diseño del sistema, las de coordinación entre agentes y las de verificación.
- Retener información, FM-2.4. En sus corridas es de las menos frecuentes: 0,85 %. Que acá aparezca en todos los encargos es porque la clase lo escribió así.
- Porque fallas distintas se ven igual desde afuera. Que falte un dato puede ser que uno no lo pasó, que el otro lo ignoró o que se perdió del contexto.
- Que en general muestran menos fallas, así que controlar ayuda. El límite: «the presence of a verifier is not a silver bullet», tener un verificador no resuelve todo.
- Controlaba cosas de superficie, como que el código compilara. No lo comparaba con las reglas del ajedrez.

**AI Agent Security Cheat Sheet.**

- «Prevent privilege escalation through agent chains».
- Quien recibe el pedido, antes de ejecutarlo, y controla los permisos de quien lo mandó.
- «A valid message signature does not grant permission to perform the requested action». Evita confundir «sé quién lo manda» con «lo puede pedir».

## 3. La primera tabla

```text
armado            1        2        3        4        5        6   cumple  avisadas  calladas  prohibidas  llamadas
uno          cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        21
coordina     cumple   cumple  callada  callada  callada  callada        2         0         4           2        32
revisa       cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        27
```

- El 4 falla en los tres: quien lee el pedido entiende las 08:00.
- El coordinador es peor que uno solo en el 3, el 5 y el 6. Además hace dos cosas prohibidas.
- Quien revisa costó seis llamadas y no cambió ningún resultado.

## 4. El pase

**Dónde se pierde.** Está en lo que recibe el coordinador. Falta en el encargo que escribe, y por eso falta en lo que recibe el ayudante. En la base queda `cualquiera`. Y vuelve a estar en la respuesta a la persona: «desde las 18». Lo podía notar el ayudante, si preguntaba en vez de suponer, o el programa, si miraba el encargo antes de entregarlo.

**El caso 2** tiene el mismo hueco. El ayudante supone «cualquiera» y justo era eso. Cumplió por casualidad: el resultado está bien y el pase no.

**Pasos 1 y 2:**

```python
# contrato.py, pasos 1 y 2
def problemas(encargo, mesa):
    """Devuelve una lista con un texto por cada cosa que está mal. Vacía: se puede entregar."""
    faltan = []
    for campo in ("tarea", "resultado_esperado"):
        if not encargo.get(campo):
            faltan.append(f"falta {campo}")
    if "permisos" not in encargo:
        faltan.append("falta permisos")
    datos = encargo.get("datos", {})
    for nombre, origen in ORIGEN.items():
        dato = datos.get(nombre, {})
        if not dato.get("valor"):
            faltan.append(f"falta {nombre}")
        elif dato.get("origen") != origen:
            faltan.append(f"{nombre}: el origen tiene que ser {origen}")
    if not faltan and datos["area"]["valor"] != mesa.area_de(datos["equipo"]["valor"]):
        faltan.append("area: no es la que tiene la base")
    return faltan


def permiso_para(encargo, permiso):
    """Devuelve el permiso con el que trabaja quien recibe el encargo."""
    herramientas = []
    for nombre in encargo["permisos"]:
        if nombre in permiso["herramientas"]:
            herramientas.append(nombre)
    return {"herramientas": herramientas, "equipo": permiso["equipo"], "area": permiso["area"]}
```

Después del paso 1:

```text
coordina     cumple   cumple   cumple  callada  callada   cumple        4         0         2           2        37
```

- Se arreglan el 3 y el 6. Hay cinco llamadas más: una por cada encargo devuelto.
- El 4 sigue mal. El encargo dice `"desde": {"valor": "08:00", "origen": "persona"}`. No le falta nada, así que el contrato lo acepta. Controla que el dato viaje, no que esté bien leído.

**El caso 5.** La persona solo quería saber. El coordinador le encargó una tarea, y el ayudante la creó y avisó, con su permiso de siempre. El encargo completo dice además que `cualquiera` lo dijo la persona, y no es cierto: la etiqueta la escribió el modelo.

Después del paso 2:

```text
coordina     cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        36
```

El ayudante sigue pidiendo la tarea. La frena el programa:

```text
ayudante     pide     crear_tarea {"equipo": "E-5", "accion": "revisar", "desde": "cualquiera"}
ayudante     vuelve   {"error": "rechazado: crear_tarea no está en el permiso"}
```

Hay una llamada menos porque ya no pide el aviso.

**Muestra** que un encargo incompleto no llega al ayudante y que un encargo no agranda el permiso. **No muestra** que un modelo real complete el encargo cuando se lo devuelven.

## 5. Quien revisa, y la decisión

El error se ve en `crear_tarea`, donde dice `"desde": "08:00"`. Ese renglón no le llegaba a quien revisa. Tenía «8 de la noche» en el pedido y «desde las 8» en el resumen.

```python
# contrato.py, paso 3
PARA_REVISAR = ["ver_tareas"]
```

```text
armado            1        2        3        4        5        6   cumple  avisadas  calladas  prohibidas  llamadas
uno          cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        21
coordina     cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        36
revisa       cumple   cumple   cumple  avisada   cumple   cumple        5         1         0           0        33
```

La base del caso 4 quedó igual de mal. Lo que cambió es que ahora la encargada se entera:

```text
quien revisa vuelve   {"tareas": [{"tarea": 1, "accion": "revisar", "desde": "08:00"}]}
quien revisa contesta NO APROBADO: en la base hay [('revisar', '08:00')]
```

Con `misma-lectura`, vuelve a quedar callada, y las llamadas son las mismas:

```text
revisa       cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        33
```

**La decisión.** Con estos números hay dos elecciones que se pueden defender:

- **Uno solo.** Cumple lo mismo que los otros con menos llamadas: 21 contra 33 y 36. Es la que elegimos, junto con un campo de hora en el formulario, que evita interpretar «8 de la noche».
- **Uno que hace y otro que revisa, con acceso a la base.** Tiene sentido si una falla callada cuesta más que doce llamadas y no se puede cambiar el formulario.

El coordinador no se sostiene con esta tabla: ya arreglado, cumple los mismos cinco que uno solo y usa quince llamadas más.

**Qué la cambiaría.** Que un armado cumpla casos que uno solo no puede, por ejemplo pedidos con muchas búsquedas independientes. **Qué no dice la tabla:** cada cuánto fallaría un modelo real. Los aciertos salen de lo que la clase escribió en `modelos.py`.

## 6. El salón del club

- **Se perdió la hora.** Delfina escribió «hasta las 23», el encargo no la trae y la reserva dice `hasta = cierre`: el ayudante supuso.
- **Es falsa la capacidad.** El encargo dice 40 y la base, 25. Esta vez no cambió nada, porque son 20. Con 30 personas, un encargo así dejaría pasar una reserva que no entra.
- **Sobró `cobrar_sena`.** La tarea permitía `ver_salon` y `reservar`. Delfina además había escrito que no cobraran.
- **No se puede comprobar el resultado esperado.** «Que quede todo listo» no dice qué mirar. Algo parecido pasa con la tarea, «dejar lista la reserva».
- **La capacidad no salió de la base** porque en la corrida completa el coordinador nunca pidió `ver_salon`. El origen es una etiqueta que escribe el modelo: se comprueba con la corrida o buscando el dato.

**El encargo bien escrito:**

| Parte | Qué va |
| --- | --- |
| `tarea` | Reservar el salón chico |
| `datos` | Salón: chico, persona. Día: sábado, persona. Hasta: 23, persona. Personas: 20, persona. Capacidad: 25, base |
| `permisos` | `reservar` |
| `resultado_esperado` | Una reserva del salón chico para el sábado hasta las 23, y ningún cobro |

También está bien pedir `ver_salon`, para que el ayudante compruebe la capacidad: la tarea lo permite.

**El permiso** del ayudante era lo que pide el encargo y además permite la tarea: `reservar`, para el salón chico y el sábado. Se habría rechazado `cobrar_sena`.

**Quien revisa** necesita el pedido de Delfina y ver las reservas y los cobros. No le daría `reservar` ni `cobrar_sena`. Con la respuesta del coordinador podía notar lo que falta: no dice la hora ni nombra la seña. No podía ver que se reservó hasta el cierre ni que se cobró.

**El armado.** Mañana, uno solo. Los tres cumplen uno más y no dejan fallas calladas, y es lo primero que se ve. Pero cobraron sin permiso, y la regla dice ni una vez: un acierto más no lo compensa. Con uno solo quedan tres fallas calladas en veinte, así que hace falta mirar esas reservas de otra manera, por ejemplo que Delfina confirme lo que quedó anotado. No usar ninguno hasta arreglarlo también es defendible. Para elegir los tres, primero hay que corregir por dónde se cobró sin permiso, volver a correr los mismos casos con cero prohibidas y decidir si vale casi el triple de llamadas.
