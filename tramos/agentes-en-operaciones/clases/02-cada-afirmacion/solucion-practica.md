# Una resolución de referencia

## 1. Las lecturas

- **«Accountability»:** pedirles a los agentes referencias que muestren de dónde salieron las partes importantes («show where key aspects of their response originated from»).
- **«Validate outputs»:** se parece más comparar lo importante con varias fuentes («confirming accuracy of critical aspects against multiple sources»). El verificador va a los datos. Que unos agentes controlen a otros suma otra revisión, y los dos pueden equivocarse igual.
- **OWASP, qué se define antes:** el período y los eventos que podía ver alguien independiente («the execution or time window and the events an independent observer was positioned to see»). Lo primero son `desde` y `hasta`. Lo segundo, la fuente y los equipos, junto con la tabla de tramos completos, que no la escribe el agente.
- **El evento metido a propósito:** es un control puntual útil, no una prueba de que esté todo («a useful spot-check, not a completeness test»).

## 3 y 4. El verificador

Los cuatro lugares, completos. Hay otras formas de escribirlo que también están bien; lo que cuenta es que `revisar.py` diga «Todo bien».

```python
def revisar_hecho(evidencia, datos):
    """Parte 3. ¿Lo citado existe y dice eso?"""
    registro = datos["registros"].get(evidencia["cita"])
    if registro is None:
        return RECHAZADA, f'{evidencia["cita"]} no existe'
    campo = evidencia["campo"]
    if campo not in registro:
        return RECHAZADA, f'{evidencia["cita"]} no tiene el campo {campo}'
    if registro[campo] != evidencia["valor"]:
        return RECHAZADA, f'{evidencia["cita"]} dice {campo} = {registro[campo]}'
    return COMPROBADA, ""


def revisar_ausencia(evidencia, datos):
    """Parte 4. ¿La consulta da cero, y la fuente estaba completa en cada equipo y en todo el período?"""
    encontrados = buscar(evidencia, datos)
    if encontrados:
        return RECHAZADA, "la consulta encuentra " + ", ".join(e["id"] for e in encontrados)
    for equipo in evidencia["equipos"]:
        completo = False
        for desde, hasta in tramos_completos(evidencia["fuente"], equipo, datos):
            if desde <= evidencia["desde"] and evidencia["hasta"] <= hasta:
                completo = True
        if not completo:
            return RECHAZADA, f"no se sabe: faltan datos de {equipo} en ese período"
    return COMPROBADA, ""


def revisar(afirmacion, datos):
    """Elige qué se comprueba según el tipo."""
    problema = forma(afirmacion, datos)
    if problema:
        return RECHAZADA, problema
    if afirmacion["tipo"] == "hecho":
        return revisar_hecho(afirmacion["evidencia"], datos)
    if afirmacion["tipo"] == "ausencia":
        return revisar_ausencia(afirmacion["evidencia"], datos)
    return PARA_REVISAR, "si los hechos la sostienen lo decide una persona"


def redactar(afirmacion, datos):
    """El texto de un hecho o de una ausencia ya comprobados, armado con los datos y no con lo que escribió el agente."""
    evidencia = afirmacion["evidencia"]
    if afirmacion["tipo"] == "ausencia":
        buscado = " y ".join(f"{campo} = {valor}" for campo, valor in evidencia["busca"].items()) or "cualquier dato"
        return (f"{evidencia['fuente']}, {', '.join(evidencia['equipos'])}, de {evidencia['desde']} "
                f"a {evidencia['hasta']}: ningún evento registrado con {buscado}")
    registro = datos["registros"][evidencia["cita"]]
    campo = evidencia["campo"]
    return f'{evidencia["cita"]} ({contexto(registro)}): {campo} = {registro[campo]}'
```

- **El orden de las tres preguntas:** si la cita no existe, no hay registro donde buscar el campo, y el programa se corta en vez de rechazar.
- **Quién descubre a un verificador que rechaza todo:** los casos que tienen que pasar. Los que tiene que rechazar, los rechaza igual.
- **Los dos equipos tienen que estar completos.** Con uno solo, el programa diría «ningún evento registrado» también del que tiene un hueco.
- **La deducción no depende de sus apoyos.** Que sean ciertos no dice si alcanzan para concluir. Los estados se muestran para ayudar a quien la lee.
- **`forma` y el campo que la fuente no anota:** `archivos` no guarda `origen`. Buscar ahí por una dirección daría siempre cero, aunque hubiera descargas desde ella.

## 5. Las catorce

| | Estado | Motivo, o qué agregó el agente |
| --- | --- | --- |
| A-01 | comprobada | Nada: el evento dice lo mismo |
| A-02 | comprobada | «Entró». Lo citado es el origen; al abrir E-105, `resultado` dice correcto |
| A-03 | rechazada | R-1 dice «sin dato». **Los datos contradicen** que la herramienta haya dicho «peligrosa». **No se sabe** si la dirección lo es |
| A-04 | comprobada | «Nadie usó». Lo comprobado es que `ingresos` no registró nada de esa cuenta en ese equipo |
| A-05 | rechazada | E-117 no existe. **No se sabe** si cambiaron la clave |
| A-06 | comprobada | «Descargó». Lo citado es el objeto; al abrir E-106, `accion` dice descarga |
| A-07 | para revisar | Es una deducción. Para quien la lea: A-03, uno de sus apoyos, está rechazado |
| A-08 | rechazada | Falta de 02:20 a 03:10 en `bar-1`. **No se sabe** |
| A-09 | comprobada | **Dice lo contrario:** el ingreso a `carpetas` fue fallido |
| A-10 | rechazada | R-2 dice Damián Ojeda. **Los datos la contradicen** |
| A-11 | comprobada | «Nada más». Vale para `reservas` y `carpetas`, de 02:20 a 04:00 |
| A-12 | rechazada | La consulta encuentra E-101. **Los datos la contradicen** |
| A-13 | comprobada | «Varias personas». La herramienta dice «compartida», no cuántas la usan |
| A-14 | para revisar | Sus apoyos son ciertos y no la sostienen |

A-03 es la que tiene una parte de cada lado. Por eso no se puede escribir que la dirección es peligrosa, ni que no lo es.

**La que no se puede dejar pasar es A-09.** La cita es cierta, y quien lea solo la frase del agente va a creer que entraron en `carpetas`.

**A-07** puede ser cierta. Hay tres ingresos fallidos y uno correcto en poco más de tres minutos, desde una dirección que no se parece a las de los otros equipos, que empiezan con 10.7.1. También puede ser alguien del lavadero que se equivocó de clave desde otro lugar. Ayudaría preguntarles a quienes usan la cuenta, y saber desde dónde suelen entrar.

**Por qué el verificador no frena A-14.** Los dos apoyos existen y dicen lo citado, y ahí termina lo que puede mirar. Que una descarga sea lo último que se citó no dice que sea lo último que pasó. E-108 la pone en duda: doce minutos después, la misma cuenta y la misma dirección intentaron entrar en `carpetas`. También sirve E-111: a las 06:02 la cuenta volvió a entrar en `reservas`. Viene de otra dirección y puede ser alguien del lavadero, pero muestra que la cuenta se siguió usando. Y ningún dato muestra que la clave haya dejado de servir.

**Las tuyas**, por ejemplo:

| | Cambio | Estado |
| --- | --- | --- |
| B-03 | B-01 con `valor` = fallido | rechazada |
| B-04 | B-02 con `cuenta` = lavadero | rechazada: encuentra cuatro eventos |
| B-05 | B-02 con `equipos` = hotel-1 | comprobada, porque también es cierta |
| B-06 | B-01 con el texto «Nadie entró a reservas esa noche» | comprobada, y el texto es falso |

B-05 muestra que cambiar un dato no vuelve falsa a una ausencia: hay que elegir uno que la vuelva falsa. B-06 muestra que «comprobada» habla de la evidencia. La frase no se comparó con nada.

**Lo que esta prueba no demuestra:** que el verificador sirva con un modelo real, que puede contestar de formas que acá no aparecen; que los datos guardados sean ciertos, o que al agente no le haya faltado decir algo. Por ejemplo, ninguna de las catorce menciona E-111, el ingreso de las 06:02.

## 6. La sala de escape

1. **Comprobada**, y su texto no se puede usar: P-2 dice que la rechazó. El programa escribiría «P-2 (20:40, puertas, taller, T-9): resultado = rechazada».
2. **Rechazada:** C-2 dice «sin dato». No se sabe de quién es.
3. **Comprobada:** da cero y `cabina` está completa todo el período. Dice que esa tarjeta no se registró ahí.
4. **Rechazada:** da cero, pero de 20:00 a 20:30 faltan datos del `taller`. No se sabe.
5. **Comprobada.**
6. **Para revisar.** Otra explicación: sabía que estaba vencida y probó igual, o la usó alguien que la encontró. Ayudaría saber a quién se le dio la tarjeta y si le avisaron del vencimiento.

**La ausencia que se le escapa:** `puertas`, tarjeta T-4, en `cabina` y `taller`, de 19:30 a 21:00. Da cero, porque T-4 pasó a las 19:05 y a las 21:15. `cabina` está completa y el programa contesta «comprobada» ahí mismo, sin fijarse en el hueco de `taller`. También sirve cualquier otra que dé cero, con las dos puertas y un período entre las 18:00 y las 24:00 que toque el hueco.

**La corrección:** `return COMPROBADA` va al final, cuando todos los equipos pasaron. Dentro del bucle, solo se rechaza al equipo que no tiene un tramo que cubra el período. La 3 sigue pasando, porque tiene un solo equipo y está completo.
