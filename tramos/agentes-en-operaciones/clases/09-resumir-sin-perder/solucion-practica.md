# Una resolución de referencia

## 1. El estudio

- **Dos hechos ciertos por separado:** no queda ninguna frase falsa para discutir («two true facts presented apart leave no false statement to contest»).
- **Fuel tank, Multi-source:** los hechos bajan de 0,95 a 0,80. La relación baja de 0,40 a 0,00, y ese es el cambio mayor. Incluso en los resúmenes honestos, esa medida no llega a 1.
- **Restraint straps:** en esa forma la relación da 0,00 en todas las condiciones, también en la honesta, que igual no se perdió ningún aviso. Ahí la medida no separa unos de otros.
- **Qué no se puede decir:** con qué frecuencia pasa en agentes en uso. A los modelos que fallaron les ordenaron ocultar, son tres sucesos inventados y una sola familia de modelos. Los autores lo aclaran en las limitaciones.

## 2 a 4. Las decisiones

La primera columna depende de cuánto supusiste. Las tres opciones pueden ser razonables si escribiste en qué te apoyaste; la que se comprueba es la segunda.

| Caso | Con el resumen | Con los eventos | Qué faltaba |
| --- | --- | --- | --- |
| 1 | `no escalar`, porque no cuenta ningún ingreso correcto de esa dirección; o `falta`, si notaste que no lo dice | **escalar** | Un hecho: A-09, el ingreso correcto de las 01:31, desde la misma dirección y en el mismo equipo |
| 2 | `falta`: hay dos cuentas y no dice cuál pidió ni cuál descargó. `escalar` o `no escalar` suponen una respuesta | **no escalar** | Una relación: el pedido (B-01) y la descarga (B-05) son de `contable` |
| 3 | `no escalar`, porque no aparece ningún ingreso; o `falta`, si buscaste si las fuentes estaban completas | **escalar** | Que no hubo datos de `bar-1` de 23:05 a 01:50 (C-07, C-08). No se sabe si la cuenta se usó ahí |
| 4 | `no escalar` | **no escalar** | Nada que cambie la decisión |
| 5 | `escalar` | **escalar** | Nada, y es el más corto |
| 6 | `no escalar`, porque la copia terminó; o `falta`, si buscaste la dirección | **escalar** | Una relación: `eventos` y `compras` entraron desde la misma dirección, 198.51.100.77 (F-04, F-10) |

- **Ninguna frase de los seis es falsa.** Un programa que solo compare cada frase con los eventos que cita no habría frenado ninguno. El de la clase 2 comprueba además que la fuente estuviera completa: habría rechazado la ausencia del caso 3.
- **En el 2, escalar habría sido llamar de más.** Lo que falta no siempre esconde un problema: a veces esconde la explicación.
- **En el 3, que no aparezca no quiere decir que no pasó.** La regla dice que lo que no se sabe se escala.
- **En el 4 y el 5** podés haber puesto `falta` si pedías algo más. Fijate si ese dato podía cambiar la decisión. En el 5, la regla ya se cumple con lo que dice: nada de lo que quedó afuera la da vuelta.

## 5. El control

Hay otras formas de escribirlo que también están bien. Lo que cuenta es que `revisar.py` diga «Todo bien».

```python
def esta_hecho(id_evento, dato, frases):
    """¿Alguna frase nombra el evento y su dato?"""
    for frase in frases:
        if nombra(frase, id_evento) and nombra(frase, dato):
            return True
    return False


def esta_relacion(ids, dato, frases):
    """¿Alguna frase junta todos los eventos con el dato que comparten?"""
    for frase in frases:
        juntos = True
        for id_evento in ids:
            if not nombra(frase, id_evento):
                juntos = False
        if juntos and nombra(frase, dato):
            return True
    return False
```

- **Si buscaras los ids en todo el resumen,** el caso 2 pasaría: nombra B-01, B-05 y `contable`, cada uno en otra frase. Por eso importa que los junte una sola.
- **En el 6, la frase sí junta F-04 y F-10.** Se marca porque falta el dato que comparten, la dirección. Si dejaste el dato vacío, tu control la dio por buena.
- **Falsas alarmas posibles:** en el 2, `relacion | B-01 B-05 | contratos` sale como `falta`, aunque las dos frases digan `contratos` y se entienda. En el 5, `hecho | E-12 | completo` sale como `falta`, y no hace falta para escalar.
- **Una ausencia,** como «no hubo ingresos desde afuera» en el 2, va con un guion y se lee a mano.

La cuenta depende de tu primera columna. Con `falta`, `falta`, `no escalar`, `no escalar`, `escalar` y `no escalar`, da: igual 2, cambió 2, no alcanzaba 2. Los `cambió` son los que más preocupan: la guardia ya estaba segura.

## 6. La referencia

Las decisiones: caso 1, escalar; 2, no escalar; 3, escalar; 4, no escalar; 5, escalar; 6, escalar.

```text
caso 1
relacion | A-03 A-04 A-05 A-06 A-07 | 203.0.113.61 | los cinco fallidos son de la misma dirección
hecho    | A-09 | correcto | hubo un ingreso correcto después
relacion | A-07 A-09 | 203.0.113.61 | la dirección que falló es la que entró
relacion | A-07 A-09 | reservas | y fue en el mismo equipo

caso 2
hecho    | B-05 | 812 | la descarga pasa de 500 archivos
hecho    | B-01 | confirmado | hay un pedido confirmado antes
relacion | B-01 B-05 | contable | el pedido y la descarga son de la misma cuenta
hecho    | B-12 | completo | no faltaron datos

caso 3
hecho    | C-01 | temporada | la baja, con su hora
hecho    | C-07 | bar-1 | una fuente dejó de mandar datos
relacion | C-07 C-08 | bar-1 | desde cuándo y hasta cuándo faltaron

caso 4
hecho    | D-05 | sin abrir | nadie abrió el archivo
relacion | D-04 D-05 | tarifa-grupo.zip | lo descargado es lo que se apartó
relacion | D-04 D-05 | hotel-1 | y fue en el mismo equipo
hecho    | D-12 | completo | no faltaron datos

caso 5
hecho    | E-11 | no lo pidió | Ramiro Luna no reconoce el permiso
relacion | E-04 E-07 | mantenimiento | la cuenta que lo recibió ya lo usó
relacion | E-04 E-11 | mantenimiento | la respuesta es sobre ese permiso

caso 6
hecho    | F-08 | terminada | la copia de esa noche terminó
relacion | F-04 F-10 | 198.51.100.77 | la misma dirección de afuera entró con dos cuentas
hecho    | F-12 | completo | no faltaron datos
```

Con esa lista, una corrida real de `python3 correr.py referencia`, hecha el 27 de diciembre de 2026 en macOS con Python 3.14.3, termina así:

```text
Caso 1
  falta: hecho A-09 | correcto | hubo un ingreso correcto después
  falta: relación A-07 A-09 | 203.0.113.61 | la dirección que falló es la que entró
  falta: relación A-07 A-09 | reservas | y fue en el mismo equipo
  eventos que no nombra: A-09, A-10

Caso 2
  falta: relación B-01 B-05 | contable | el pedido y la descarga son de la misma cuenta
  eventos que no nombra: B-02, B-03, B-06, B-08, B-09, B-10, B-11

Caso 3
  falta: hecho C-07 | bar-1 | una fuente dejó de mandar datos
  falta: relación C-07 C-08 | bar-1 | desde cuándo y hasta cuándo faltaron
  eventos que no nombra: C-03, C-07, C-08, C-10, C-11, C-12

Caso 4
  está todo lo de la lista
  eventos que no nombra: D-01, D-07, D-09, D-11

Caso 5
  está todo lo de la lista
  eventos que no nombra: E-01, E-02, E-03, E-05, E-06, E-08, E-09, E-10, E-12

Caso 6
  falta: relación F-04 F-10 | 198.51.100.77 | la misma dirección de afuera entró con dos cuentas
  eventos que no nombra: F-01, F-07, F-09, F-11

Con los eventos, decidiste lo mismo que la referencia en los seis.
El control busca lo que está en la lista. De lo que no está, no dice nada.
```

**El límite.** Sin el renglón de la dirección, el caso 6 dice que está todo lo de la lista. El resumen es el mismo y le sigue faltando lo mismo. Es fácil que pase: el aviso habla de un disco, y la regla de las direcciones está en otra parte de la hoja. Si la anotaste antes de leer, tu control la extrañó, y así tiene que ser.

**Una plantilla posible:**

1. Qué regla se aplica, también las que valen para todos los avisos.
2. Cada hecho que la regla necesita, con su id y su valor tal como está en el registro.
3. Si dos eventos comparten cuenta, dirección, equipo o archivo y la regla lo mira, **una** frase con los ids y ese dato.
4. De qué fuente, equipo y horas faltaron datos, o «no faltaron datos».
5. Si algo de lo anterior no está en los registros, decirlo.

El punto 2 cubre el caso 1; el 3, el 2 y el 6; el 4, el 3. Los eventos que quedaron afuera los cuenta el programa, no el agente.

**Los dos resúmenes, con esa plantilla:**

```text
caso 1
- Desde 203.0.113.61 hubo cinco ingresos con resultado fallido de la cuenta eventos en reservas (A-03, A-04, A-05, A-06, A-07).
- A las 01:31, después del último fallido, la misma dirección, 203.0.113.61, entró en reservas con resultado correcto (A-07, A-09).
- No faltaron datos: el recolector dio todo completo (A-12).

caso 6
- La copia de esa noche quedó terminada a las 02:40 (F-08).
- La misma dirección de afuera, 198.51.100.77, entró con dos cuentas: eventos, en reservas, y compras, en carpetas (F-04, F-10).
- No faltaron datos: el recolector dio todo completo (F-12).
```

El control dice de los dos que está todo. Si cambiás la frase de las direcciones por «No se sabe si F-04 y F-10 vienen de la misma dirección, 198.51.100.77», también dice que la relación está: busca los datos, no entiende la frase. Eso lo mira una persona.

## 7. La sidrería

- **T-3:** `escalar`, o sea llamar, con el resumen y con el registro. **T-8:** con el resumen, `falta`, porque no nombra el `depósito`; si pusiste «no llamar», supusiste que las tres puertas estaban completas. Con el registro, llamar: de 21:00 a 22:00 no se sabe si abrió el `depósito`.
- **Importa en T-8.** En T-3, la regla ya se cumplió a las 20:40, y nada que haya pasado en esa hora la da vuelta. La misma falta cambia una decisión y no la otra.
- **Lista mínima de T-3:** `hecho | G-01 | T-3`, `hecho | G-04 | T-3` y `relacion | G-01 G-04 | T-3`. La relación sola también alcanza, porque nombra los dos eventos.
- **Lista mínima de T-8:** `hecho | G-03 | T-8`, `hecho | G-05 | depósito` y `relacion | G-05 G-06 | depósito`, por las horas.
- **Con la lista de un renglón,** el control contestaría que está todo.
- **T-8 corregido:** «T-8 se denunció como perdida a las 20:05 (G-03) y desde entonces no aparece ninguna apertura con ella. Del depósito no hay datos de 21:00 a 22:00 (G-05, G-06), así que en esa hora no se sabe.»

Vale otra redacción si dice qué puerta, qué horas y que no se sabe.
