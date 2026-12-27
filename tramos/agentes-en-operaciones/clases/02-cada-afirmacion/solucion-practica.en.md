---
original: bc81afc870b1
---
# A reference solution

## 1. The readings

- **“Accountability”:** requiring agents to give references that show where the important parts came from (“show where key aspects of their response originated from”).
- **“Validate outputs”:** comparing what matters with several sources is more like it (“confirming accuracy of critical aspects against multiple sources”). The verifier goes to the data. Having some agents check others adds another review, and both can be wrong in the same way.
- **OWASP, what’s defined first:** the period and the events that someone independent was able to see (“the execution or time window and the events an independent observer was positioned to see”). The first is `desde` and `hasta`. The second, the source and the machines, together with the table of complete stretches, which the agent doesn’t write.
- **The event planted on purpose:** it’s a useful one-off check, not proof that everything is there (“a useful spot-check, not a completeness test”).

## 3 and 4. The verifier

The four places, completed. There are other ways of writing it that are also fine; what counts is that `revisar.py` says «Todo bien».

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

- **The order of the three questions:** if the citation doesn’t exist, there’s no record to look for the field in, and the program breaks instead of rejecting.
- **What exposes a verifier that rejects everything:** the cases that have to pass. The ones it has to reject, it rejects anyway.
- **Both machines have to be complete.** With just one, the program would say “no recorded event” about the one with a gap too.
- **The inference doesn’t depend on what it rests on.** That those claims are true doesn’t say whether they’re enough to conclude it. Their states are shown to help whoever reads it.
- **`forma` and the field the source doesn’t record:** `archivos` doesn’t keep `origen`. Searching there by an address would always give zero, even if there were downloads from it.

## 5. The fourteen

| | State | Reason, or what the agent added |
| --- | --- | --- |
| A-01 | checked | Nothing: the event says the same |
| A-02 | checked | “Got into”. What’s cited is the origin; when you open E-105, `resultado` says correcto |
| A-03 | rejected | R-1 says “sin dato” (no data). **The data contradicts** that the tool said “dangerous”. **It isn’t known** whether the address is |
| A-04 | checked | “Nobody used”. What’s checked is that `ingresos` recorded nothing from that account on that machine |
| A-05 | rejected | E-117 doesn’t exist. **It isn’t known** whether the password was changed |
| A-06 | checked | “Downloaded”. What’s cited is the object; when you open E-106, `accion` says descarga |
| A-07 | for review | It’s an inference. For whoever reads it: A-03, one of the claims it rests on, is rejected |
| A-08 | rejected | 02:20 to 03:10 is missing on `bar-1`. **It isn’t known** |
| A-09 | checked | **It says the opposite:** the sign-in to `carpetas` failed |
| A-10 | rejected | R-2 says Damián Ojeda. **The data contradicts it** |
| A-11 | checked | “Anything else”. It holds for `reservas` and `carpetas`, from 02:20 to 04:00 |
| A-12 | rejected | The query finds E-101. **The data contradicts it** |
| A-13 | checked | “Several people”. The tool says “shared”, not how many use it |
| A-14 | for review | The claims it rests on are true and don’t support it |

A-03 is the one with a part on each side. That’s why you can’t write that the address is dangerous, or that it isn’t.

**The one you can’t let through is A-09.** The citation is true, and whoever reads only the agent’s sentence will believe they got into `carpetas`.

**A-07** may be true. There are three failed sign-ins and one successful one in just over three minutes, from an address that doesn’t look like those of the other machines, which start with 10.7.1. It may also be someone from the laundry who mistyped the password from somewhere else. It would help to ask the people who use the account, and to know where they usually sign in from.

**Why the verifier doesn’t stop A-14.** The two claims it rests on exist and say what’s cited, and that’s as far as it can look. That a download is the last thing cited doesn’t say it’s the last thing that happened. E-108 casts doubt on it: twelve minutes later, the same account and the same address tried to get into `carpetas`. E-111 works too: at 06:02 the account got into `reservas` again. It comes from another address and may be someone from the laundry, but it shows that the account was still being used. And no data shows that the password has stopped working.

**Your own**, for example:

| | Change | State |
| --- | --- | --- |
| B-03 | B-01 with `valor` = fallido | rejected |
| B-04 | B-02 with `cuenta` = lavadero | rejected: it finds four events |
| B-05 | B-02 with `equipos` = hotel-1 | checked, because it’s true as well |
| B-06 | B-01 with the text “Nobody got into reservas that night” | checked, and the text is false |

B-05 shows that changing one item doesn’t make an absence false: you have to choose one that does. B-06 shows that “checked” is about the evidence. The sentence wasn’t compared with anything.

**What this test doesn’t show:** that the verifier works with a real model, which can answer in ways that don’t appear here; that the saved data is true; or that the agent didn’t leave something out. For example, none of the fourteen mentions E-111, the sign-in at 06:02.

## 6. The escape room

1. **Checked**, and its text can’t be used: P-2 says it was refused. The program would write “P-2 (20:40, puertas, taller, T-9): result = refused”.
2. **Rejected:** C-2 says “no data”. It isn’t known whose it is.
3. **Checked:** it gives zero and `cabina` is complete for the whole period. It says that card wasn’t recorded there.
4. **Rejected:** it gives zero, but from 20:00 to 20:30 data from the `taller` is missing. It isn’t known.
5. **Checked.**
6. **For review.** Another explanation: they knew it was expired and tried anyway, or it was used by someone who found it. It would help to know who the card was given to and whether they were told it had expired.

**The absence that slips through:** `puertas`, card T-4, on `cabina` and `taller`, from 19:30 to 21:00. It gives zero, because T-4 went through at 19:05 and at 21:15. `cabina` is complete and the program answers “checked” right there, without noticing the gap on `taller`. Any other that gives zero, with both doors and a period between 18:00 and 24:00 that touches the gap, works too.

**The fix:** `return COMPROBADA` goes at the end, when every machine has passed. Inside the loop, only a machine without a stretch that covers the period is rejected. 3 still passes, because it has a single machine and it’s complete.
