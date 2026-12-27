# Cuando el caso cambia (8 min)

Una declaración vale para lo que se sabía a esa hora. En cada control se vuelve a hacer la misma pregunta: **con lo que se sabe ahora, ¿qué fila se cumple?**

## El nivel sube y baja por hechos

- **Sube** cuando un hecho nuevo cumple una fila más alta. No sube porque pasó mucho tiempo, porque hay nervios o porque alguien importante preguntó.
- **Baja** cuando deja de cumplirse la fila que lo sostenía. Bajar no es cerrar: puede quedar algo sin explicar.
- **Se cierra** cuando es cierto todo lo que se escribió en «para cerrar». Si ese criterio estaba mal, se cambia y se anota por qué, antes de cerrar.

El nivel de antes no estaba mal. Con lo que se sabía a las 15:10, medio era correcto, aunque a las 16:00 haya que subirlo.

## Dirige una sola persona

PagerDuty llama *Incident Commander* a quien dirige y *Scribe* a quien anota. **Quien dirige** junta lo que cada uno sabe, decide el próximo paso y lo reparte. PagerDuty agrega que no hace los arreglos: si está adentro de un arreglo, nadie mira el conjunto.

En una organización de tres personas eso no siempre se puede. La misma página dice que una persona puede cubrir varios roles si el incidente es chico. Lo que no cambia es que en cada momento **dirige una, y se sabe quién**.

**¿Cuándo cambia?** Cuando la otra persona contesta que sí. Entre «¿seguís vos?» y «sí, desde ahora dirijo yo», sigue dirigiendo la primera. Si no, hay unos minutos en los que cada una cree que está a cargo la otra.

## Si el caso toca a quien dirige

Si la cuenta sospechosa es la de quien dirige, **dirige otra persona desde que se sabe**. Hay dos motivos, y ninguno es una acusación:

- **Quien usa esa cuenta podría leer lo que se decide.** Si alguien se la robó, ve los mismos mensajes que su dueño.
- **Nadie puede dar por bueno lo que hizo su propia cuenta.** Aunque diga la verdad, su palabra no alcanza como comprobación.

La persona sigue ayudando: cuenta qué hizo y qué no, por un medio que no use esa cuenta. Lo que deja de hacer es decidir. Por eso la tabla dice **quién autoriza un corte si la primera persona no puede**.

## Para completar

**Caso ficticio.** El teatro de títeres, a las 16:00. Dirige Bruno.

| Qué se sabe a las 16:00 | Nivel | Dirige | Por qué |
| --- | --- | --- | --- |
| Las once entradas repetidas las hizo un programa que se instaló ayer. Ya no se repiten; faltan dos personas por resolver | Medio, por medio-1 | Bruno | Queda algo que alguien tiene que arreglar |
| La lista de compradores se descargó a las 14:05 con la cuenta de Elsa. Ella dice que no fue | Alto, por alto-2 | Bruno | Un hecho cumple una fila más alta |
| La lista se descargó con la cuenta de Bruno. Él dice que no fue | … | … | … |

Completá la última fila en tu hoja, con el motivo en una frase. La respuesta está al final de la solución de la práctica.

> **Fuente:** los dos roles, que quien dirige reparte los arreglos y no los hace, y que una persona puede cubrir varios si el incidente es chico, de [Different Roles](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/different_roles.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Que un incidente puede subir o bajar, y que hace falta prever quién decide si la primera persona no está, de [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), del NCSC, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español; la regla para la cuenta propia, sus motivos y la tabla son propios. **Solo enlace:** que el cambio termina cuando la otra persona lo confirma, de [Managing Incidents](https://sre.google/sre-book/managing-incidents/), de Andrew Stribblehill.
