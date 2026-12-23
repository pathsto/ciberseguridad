---
original: 57b6f341ded5
---
# A reference solution

The output is from the lab, with Python 3.14.3 and SQLite 3.53.4 on macOS. Your cases can be different. If one of your outputs is different, write it down and look for the cause.

## 1. Reading Sigma

- **`definition`** describes the log: what level of detail is needed or what has to be configured for it to exist. The converter doesn’t use it: “It is not automatically evaluated by the converters”. It’s for whoever reads it.
- **In a map, “and”; in a list, “or”.** “All elements of a map are joined with a logical 'AND'”. In the example’s `EventID` list, one of the two numbers is enough.
- **`null`** asks for special care and can’t be in a list of values. To say “not `null`” you need a group of its own, which is negated in the condition. The effect depends on the system where the rule runs: “The application of these values depends on the target SIEM system”. A SIEM is the system that gathers the logs and runs the rules.

**The five parts:** it looks for a successful export of `socios`; nearby there had to be a successful `sudo`; the host joins them; the time limit is 0 to 600 seconds, with the edges included; what is excepted is what is known to be by `copias`.

## 2. Eight events

A set that is enough:

```text
nombre,hora,equipo,actor,accion,objeto,resultado,avisa
a los cinco minutos,14:05:00,servidor,tomas,exportar,socios,éxito,sí
justo en el borde,14:10:00,servidor,tomas,exportar,socios,éxito,sí
un segundo tarde,14:10:01,servidor,tomas,exportar,socios,éxito,no
actor vacío,14:05:00,servidor,,exportar,socios,éxito,sí
servicio de copias,14:05:00,servidor,copias,exportar,socios,éxito,no
otro equipo,14:05:00,pc-camion,tomas,exportar,socios,éxito,no
antes del sudo,13:58:00,servidor,tomas,exportar,socios,éxito,no
otra lista,14:05:00,servidor,tomas,exportar,libros,éxito,no
```

They are, in order: at five minutes, exactly on the edge, one second late, empty actor, backup service, another host, before the sudo and another list.

| Case | Which mistake it uncovers |
| --- | --- |
| Exactly on the edge | The time limit ends one second early |
| One second late | The time limit is longer |
| Empty actor | The exception discards what isn’t known |
| Backup service | The exception is missing |
| Another host | Joining by host is missing |
| Before the sudo | The order isn’t looked at |
| Another list | The object condition is missing |

`bash check.sh casos` answers `Los 8 casos coinciden con la hipótesis.` (the 8 cases match the hypothesis). Yours can be different. An export with `fallo` works too.

The repeated line test:

```python
    def test_repetida(self):
        agregar(self.con, id="E1", fuente="base", hora="14:05:00", equipo="servidor",
                actor="tomas", accion="exportar", objeto="socios", resultado="éxito")
        agregar(self.con, id="E2", fuente="base", hora="14:05:00", equipo="servidor",
                actor="tomas", accion="exportar", objeto="socios", resultado="éxito",
                hora_llegada="14:40:00", repite="E1")
        self.assertEqual(avisos(self.con), ["E1"])
```

## 3. The rule and the exception

With `NOT e.actor = 'copias'` one case fails, the one with the empty actor:

```text
FAIL: test_casos (test_regla.PruebasDeLaRegla.test_casos) [actor vacío]
AssertionError: Lists differ: [] != ['E1']
FAILED (failures=1)
```

The table of the three actors:

```text
copias (0, 0)
tomas (1, 1)
None (None, 1)
```

**Why it stayed silent.** With the empty actor, `actor = 'copias'` gives unknown, and `NOT` of something unknown is still unknown. `WHERE` only lets through what is true, so it discards the row. The hypothesis excepts the exports **known** to be by `copias`, and this one isn’t known to be: it should have raised an alert.

The fixed rule:

```sql
SELECT e.id, e.hora, e.equipo, e.actor
FROM eventos AS e
WHERE e.fuente = 'base'
  AND e.accion = 'exportar'
  AND e.objeto = 'socios'
  AND e.resultado = 'éxito'
  AND e.repite IS NULL
  AND e.actor IS NOT 'copias'
  AND EXISTS (
      SELECT 1
      FROM eventos AS s
      WHERE s.fuente = 'ingresos'
        AND s.accion = 'sudo'
        AND s.resultado = 'éxito'
        AND s.equipo = e.equipo
        AND strftime('%s', e.hora) - strftime('%s', s.hora) BETWEEN 0 AND 600
  )
ORDER BY e.hora;
```

`(e.actor <> 'copias' OR e.actor IS NULL)` is also valid, and works the same in other databases. `NOT IN ('copias')` and `<> 'copias'` on their own have the same fault as `NOT`.

If you subtracted with `julianday(...) * 86400`, the edge may fail: between 14:00:00 and 14:10:00 it gives 600.0000044 and not 600. It’s a number with decimals, and it doesn’t always land exactly. `strftime('%s', ...)` gives whole seconds.

**What this doesn’t show:** that the rule is useful. It shows that it meets the hypothesis. If the hypothesis is bad, so is the rule.

## 4. The other way round

Without the `repite` condition, `test_repetida` fails with `['E1', 'E2'] != ['E1']`. With the eight cases above:

```text
== rotas
bien   una regla que cumple la hipótesis pasa tus pruebas (métodos test_: 2)
bien   version-1 falla en: caso «antes del sudo»
bien   version-2 falla en: caso «actor vacío»
bien   version-3 falla en: caso «otro equipo»
bien   version-4 falla en: caso «justo en el borde»
bien   una regla que cuenta las líneas repetidas falla en tu prueba
Tus pruebas descubren las cuatro versiones rotas y la de la línea repetida.
```

`falla en` means “fails on” and the last line, “your tests uncover the four broken versions and the one with the repeated line”.

| Version | What changed | At the library |
| --- | --- | --- |
| 1 | `<= 600` instead of `BETWEEN 0 AND 600` | Too many alerts: an afternoon `sudo` “explains” exports from the morning |
| 2 | `NOT e.actor = 'copias'` | Silences too much: it loses what has no actor |
| 3 | Doesn’t join by host | Too many alerts: it links a `sudo` on the bus to an export at the branch |
| 4 | `BETWEEN 0 AND 599` | Silences too much: it loses the edge |

The ones that silence too much are the ones nobody will complain about.

## 5. A day of logs

```text
id           hora                  equipo    actor
base.log:4   2026-11-12T13:44:02Z  servidor  tomas
base.log:9   2026-11-12T14:40:00Z  servidor  -
base.log:15  2026-11-12T15:26:08Z  servidor  asistente-catalogo
3 avisos
```

- **The ones that raise no alert:** `base.log:3` is by `copias`. `base.log:5` is 721 seconds after the `sudo`. In `base.log:8`, the `sudo` was on `pc-camion`. `base.log:13` is the repeated line of `base.log:9`. In `base.log:12` both failed. `base.log:14` exports another list.
- **With `NOT`** two come out: `base.log:9` is lost, exactly 600 seconds after a `sudo` by `mostrador` and with no actor. It’s the one that leaves the most questions.
- **15:26.** It meets the hypothesis, which doesn’t ask for it to be the same account. It doesn’t show that the agent used `sudo`: `copias` did, to start its backup. It may be a false positive. First I’d look at whether `tomas` asked for that list and whether the agent had permission to take it out.
- **16:15.** You can’t write that. The `base` signal on `servidor` didn’t arrive at 16:00, so there’s no data for that hour: there could have been an export and we wouldn’t see it. What you can write: “since 16:00 there are no logs from `servidor`’s database; it isn’t known whether anyone exported”.

## 6. Sigma and the card

```yaml
title: Exportación de la lista de socios poco después de usar sudo
status: experimental
description: Alguien exporta la lista de socios hasta diez minutos después de un sudo en el mismo equipo
correlation:
    type: temporal_ordered
    rules:
        - sudo_con_exito
        - exporta_socios
    group-by:
        - equipo
    timespan: 10m
falsepositives:
    - Una exportación pedida para un envío a los socios, cerca de una tarea de mantenimiento
level: medium
---
title: Uso de sudo con éxito
name: sudo_con_exito
logsource:
    product: amancay
    service: ingresos
detection:
    seleccion:
        accion: sudo
        resultado: éxito
    condition: seleccion
---
title: Exportación de la lista de socios
name: exporta_socios
logsource:
    product: amancay
    service: base
detection:
    seleccion:
        accion: exportar
        objeto: socios
        resultado: éxito
        repite: null
    excepcion_copias:
        actor: copias
    sin_actor:
        actor: null
    condition: seleccion and (sin_actor or not excepcion_copias)
```

`seleccion and not excepcion_copias` reads well, but it lets each system decide what happens with no actor. With `sin_actor` (no actor) it’s written down. `timespan: 600s` is also valid.

**The card:**

- **What it looks for.** Someone using administrator permissions to take the members list.
- **Which logs it needs.** `ingresos` and `base` from the same host. They’re arriving if each hour’s signal is there.
- **Known false positives.** An export requested for a mailing, close to a maintenance task. A `sudo` by `copias` followed by another account that exports, like the one at 15:26.
- **What it doesn’t see.** Someone who waits more than ten minutes; someone who uses `sudo` on one host and exports on another; someone who uses the `copias` account; someone who copies the database file without exporting, because it doesn’t leave that event; an export with the result `desconocido`; and everything that happens in hours with no signal.
- **First step.** Look at which `sudo` there was in the previous ten minutes, by which account and with what command, and find out whether someone asked for that list. A request made before the export, for the same list, explains it. With `mostrador` you don’t know which person it was: it’s a shared account.
- **How it was tested.** Eight cases and a repeated line test, which uncover five broken versions, and four hours of 12 November, with made-up data. How many alerts it raises in a week wasn’t measured.

With the 14:40 alert, the first step leads to `mostrador`, which at 14:30 opened an administrator session with `sudo -i`. It doesn’t say who: the next thing is to see which sign-ins there were around that time.

## 7. The kite workshop

| Deletion | The rule | The hypothesis | Why |
| --- | --- | --- | --- |
| B1 | Alert | Alert | `ana` signed in 240 seconds earlier |
| B2 | **Silent** | **Alert** | It doesn’t say who deleted, and there was a sign-in at 10:00:00 |
| B3 | Silent | Silent | It’s by `limpieza` |
| B4 | Alert | Alert | It’s exactly 600 seconds |
| B5 | Silent | Silent | `beto`’s sign-in failed |

**The condition.** It isn’t the exception: `(b.actor <> 'limpieza' OR b.actor IS NULL)` handles the empty value well. It’s the join, `i.actor = b.actor`. With an empty actor it gives unknown for every sign-in, and `EXISTS` finds none. The same missing piece of data can silence the rule in more than one place.

**The fix:** `AND (i.actor = b.actor OR b.actor IS NULL)`. Changing `=` to `IS` isn’t enough: it would only find sign-ins that don’t say who it was either.

**The two cases.** One that fails before and passes now: a deletion with no actor, five minutes after a sign-in by `ana`; it raises an alert. One that watches the fix: a deletion by `carla` two minutes after `ana`’s sign-in, with no sign-in by `carla`; it raises no alert. Without the second one, someone could delete the whole account condition and the tests would pass.

**Something allowed that will raise an alert:** someone who signs in and deletes old plans because it’s their job. Also a deletion with no actor done by `limpieza`, if there was a sign-in nearby: the rule can’t know.

## The reading to complete

The club’s query is missing the **exception** for `carga-anual`. It goes in the **inner** query, the one for the creation, because what is excepted is who created the card: `AND a.actor IS NOT 'carga-anual'`. Outside, `p.actor` would say who opened the door, which is another question. The Sigma piece in the reading also has a gap: it doesn’t say what happens with a creation with no actor.
