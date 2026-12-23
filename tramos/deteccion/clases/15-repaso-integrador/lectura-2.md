# La regla que se quedó callada (8 min)

Una regla que avisa de más se nota: alguien se cansa. Una que calla puede pasar meses sin que nadie lo note. Una de las formas de descubrirla es **investigar otra cosa**.

Por eso, con la línea de tiempo armada, conviene hacer una pregunta más por cada hecho: **¿qué regla tenía que avisar por esto, y avisó?**

## Tres silencios distintos

| Qué pasó | Cómo se reconoce | Qué se arregla |
| --- | --- | --- |
| No había datos | El evento no está, y faltan señales a esa hora | La fuente |
| Nadie escribió esa regla | El evento está, y ninguna ficha habla de él | La lista de reglas |
| La regla está y falla | El evento está, y **su ficha dice que tenía que avisar** | La consulta |

La **ficha** es el texto que dice qué tiene que hacer una regla. Sin ella no se puede saber si calló bien: solo se ve que calló.

## Un caso, con una razón para completar

**Caso ficticio.** Un taller de guitarras tiene una regla. Su ficha dice: «avisa si se baja un plano dentro de los 900 segundos de un ingreso con éxito de la misma cuenta». La consulta:

```sql
SELECT b.id
FROM eventos AS b
JOIN eventos AS i ON i.actor = b.actor
WHERE b.accion = 'bajar' AND b.objeto = 'plano'
  AND i.accion = 'ingreso' AND i.resultado = 'éxito'
  AND strftime('%s', b.hora) - strftime('%s', i.hora) BETWEEN 0 AND 90;
```

Tiene cuatro pruebas y pasan todas: una bajada a los 20 segundos avisa; una antes del ingreso, no; la de otra cuenta, no; un ingreso que falló, no.

Investigando otra alerta, aparece esto: `clavija` entró a las 11:00:00 y bajó un plano a las 11:06:40. Son 400 segundos y la regla no avisó.

1. **¿Falla la regla o faltan datos?** Los dos eventos están: falla la regla.
2. **¿Qué renglón no cumple la ficha?** ______
3. **¿Por qué no lo vieron las pruebas?** ______

Completá las dos antes de seguir.

## Primero la prueba, después el arreglo

1. **Escribí el caso que se escapó como una prueba**, lo más corta posible, y correla. **Tiene que fallar.** Si pasa, no encontraste la causa.
2. Cambiá la consulta: solo lo que contradice la ficha.
3. **Corré todas las pruebas**, las nuevas y las viejas. Las de «no tiene que avisar» vigilan que el arreglo no se pase de largo.
4. Corré la regla sobre los registros y mirá qué cambió. Cada alerta nueva tiene que estar explicada.

El orden importa. Si primero cambiás la consulta y después escribís la prueba, la prueba pasa y no sabés si habría descubierto algo.

Pasar todas las pruebas dice que la regla cumple **esos** casos. No dice que ya no se le escape nada: hace un rato también pasaban todas.

Al corregir, buscá otras alertas que la regla haya callado por lo mismo. El caso que encontraste puede no ser el único.

> **Fuente:** explicación, consulta y caso propios. Que las reglas se prueban porque un ataque real puede no verse en los registros como uno espera, y que se revisan con el tiempo, está en [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), del National Cyber Security Centre (Reino Unido), [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español.
