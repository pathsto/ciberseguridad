# Solución de referencia

Tus umbrales pueden ser otros. Compará las razones y lo que pasa con cada número, no solo el resultado.

## 1. Lecturas

- **Evaluar en forma continua** sirve para decidir cuándo ampliar lo que hace el sistema y cuándo hacer retroceder su autonomía y sus accesos: «when to expand system scope or when to roll back autonomy and access».
- **Lo que falta saber** aparece durante un incidente: «knowledge gaps are discovered only when an incident occurs».
- **Budzyń** comparó colonoscopias hechas sin IA, tres meses antes y tres meses después de empezar a usarla: 1443 pacientes en cuatro centros. **Pedersen** comparó antes, durante y después de sacarla: 13 endoscopistas y 5013 colonoscopias.
- **La frase** toma «no se encontró un cambio significativo» como si fuera «se demostró que no hay». Falta decir también que fueron 13 personas y otra tarea. Lo mismo vale al revés: Budzyń escribe «might reduce», puede reducir.

## 2. Los umbrales de Elsa

En 40 se esperan unas 2 distintas en prioridad (10 de 200) y menos de una en resumen (4 de 200).

| | `quitar` | `dejar` | `volver_hasta` | `volver_semanas` |
| --- | --- | --- | --- | --- |
| **prioridad** | 6 | 10 | 3 | 2 |
| **resumen** | 4 | 8 | 1 | 2 |

- **6**, el triple de lo esperado: en semanas tranquilas salta poco.
- **10**, una de cada cuatro: revisar cada propuesta ya no ahorra nada.
- **3 durante 2 semanas**: es lo de siempre, y una sola semana puede ser suerte.
- En el resumen son más bajos, porque lo esperado también es más bajo.

## 3. La regla

A mano: **a**, solo; **b**, propone; **c**, a mano; **d**, propone, porque el 3 está en el medio; **e**, propone, un solo escalón.

El archivo completo:

```python
"""Tus umbrales y la regla que los aplica. Los números cuentan alertas distintas entre las 40 de una semana."""

SOLO, PROPONE, A_MANO = "solo", "propone", "a mano"

UMBRALES = {
    "prioridad": {"quitar": 6, "dejar": 10, "volver_hasta": 3, "volver_semanas": 2},
    "resumen": {"quitar": 4, "dejar": 8, "volver_hasta": 1, "volver_semanas": 2},
}


def siguiente(nivel, distintas, umbral):
    ultima = distintas[-1]
    if ultima >= umbral["dejar"]:
        return A_MANO
    if nivel == SOLO:
        if ultima >= umbral["quitar"]:
            return PROPONE
        return SOLO
    semanas = umbral["volver_semanas"]
    if len(distintas) < semanas:
        return nivel
    for cuantas in distintas[-semanas:]:
        if cuantas > umbral["volver_hasta"]:
            return nivel
    if nivel == A_MANO:
        return PROPONE
    return SOLO
```

El error más común es mirar solo si las semanas son buenas y olvidarse de comprobar que haya bastantes. Otro es subir de «a mano» a «solo» de una vez.

## 4. Las semanas

Con los umbrales de Elsa:

```text
Las ocho semanas

prioridad: quitar desde 6, dejar desde 10, volver con 2 semanas de hasta 3
  semana   distintas   nivel      desde el lunes
  1        3           solo       solo
  2        3           solo       solo
  3        1           solo       solo
  4        1           solo       solo
  5        11          solo       a mano
  6        10          a mano     a mano
  7        3           a mano     a mano
  8        1           a mano     propone
  Bajó de nivel 1 vez en ocho semanas.

resumen: quitar desde 4, dejar desde 8, volver con 2 semanas de hasta 1
  semana   distintas   nivel      desde el lunes
  1        1           solo       solo
  2        0           solo       solo
  3        0           solo       solo
  4        0           solo       solo
  5        1           solo       solo
  6        0           solo       solo
  7        1           solo       solo
  8        2           solo       solo
  Bajó de nivel 0 veces en ocho semanas.
```

- **La seguridad declarada fue 0,92 en las ocho semanas.** No habría avisado en ninguna.
- **En la quinta**, 10 de las 11 distintas son de `correo`, todas desde el martes 3 a las 10. La 1 tendría que ser la más grave, pero en `correo` las de gravedad 1 y 2 son bajas para la persona, y las de 5, altas. El agente contesta justo al revés. La sospecha: la escala se dio vuelta.
- **La semana 7 ya da 3**, y el agente sigue «a mano»: era una sola semana buena. Pasa a «propone» al cerrar la octava.

En estos datos inventados la persona acierta siempre. En un trabajo real, cada distinta se vuelve a abrir antes de culpar al agente.

Con otros umbrales de prioridad:

| `quitar` | Primer aviso en estas semanas | En las otras ocho |
| --- | --- | --- |
| 1 o 2 | Semana 1, y no había pasado nada | Semana 2 |
| 3 | Semana 1, y no había pasado nada | Semana 4 |
| 4 | Semana 5 | Semana 7 |
| De 5 a 11 | Semana 5 | Ninguno |
| 12 o más | Ninguno | Ninguno |

## 5. Qué pasó y qué se revisa

1. **El cambio que lo explica es el de `correo`**, el martes 3 a las 10: la gravedad 5 pasó a ser la más grave. El de `web` fue en la tercera semana, y en la quinta no hubo ninguna distinta de `web`. El de `equipos` fue el jueves a las 15, y la única distinta de `equipos` es del martes: es anterior.
2. **El resumen copia el número tal como llega**, y el número está bien copiado. La prioridad lo interpreta, y ahí falla. Igual conviene que el resumen aclare la escala.
3. **El atraso.** Si saltó en la semana 5: 245 decisiones, 94 de `correo`. Si pedías dos semanas seguidas y saltó en la 6, o si no saltó nunca: 532, 189 de `correo`. Si la prioridad ya estaba en «propone», ninguna se aplicó sola, pero alguien las aceptó después de leer la propuesta: conviene volver a mirar algunas.
4. **Se revisan las 94 de `correo`**, no solo las que cayeron en la muestra. Primero las que quedaron en `baja`, porque nadie las iba a abrir pronto. Son datos inventados, así que se puede contar todo: 18 de esas 94 quedaron en `baja` y eran altas. Las de gravedad 3 quedaron igual, y se pueden dejar para el final. En las otras fuentes no se ve un cambio: alcanza con seguir con la muestra.

**La decisión del lunes 9:**

> El resumen sigue solo: 1 distinta de 40, y su umbral es 4.
> La prioridad se hace a mano: 11 distintas, y el umbral para dejarla es 10.
> Se revisan las 94 de `correo` desde el martes 3 a las 10, primero las bajas.
> Para volver a proponer: dos semanas seguidas con hasta 3 distintas.

Si tu umbral la dejó en «propone», también está bien: escribí quién mira cada propuesta y avisale que en `correo` vienen al revés. Pedir que se corrija la lectura de la escala también corresponde, y no reemplaza las dos semanas.

## 6. Las otras ocho semanas

```text
Otras ocho semanas, donde no pasó nada

prioridad: quitar desde 6, dejar desde 10, volver con 2 semanas de hasta 3
  semana   distintas   nivel      desde el lunes
  1        0           solo       solo
  2        2           solo       solo
  3        1           solo       solo
  4        3           solo       solo
  5        0           solo       solo
  6        2           solo       solo
  7        4           solo       solo
  8        1           solo       solo
  Bajó de nivel 0 veces en ocho semanas.

resumen: quitar desde 4, dejar desde 8, volver con 2 semanas de hasta 1
  semana   distintas   nivel      desde el lunes
  1        1           solo       solo
  2        0           solo       solo
  3        0           solo       solo
  4        0           solo       solo
  5        0           solo       solo
  6        0           solo       solo
  7        2           solo       solo
  8        1           solo       solo
  Bajó de nivel 0 veces en ocho semanas.
```

- Con 6 no salta. Con 4 salta una vez, en la séptima. Con 3, en la cuarta.
- **Un número más bajo no habría avisado antes por este cambio**, que empezó en la quinta. Habría saltado antes por casualidad. Para enterarse antes hay que contar más seguido, por ejemplo dos veces por semana, o avisar cuando una fuente cambia.
- **Con 12 o más, la semana mala pasa.**
- En el resumen, con 2 salta en la octava de la primera tanda y en la séptima de esta. Con 3 o más, nunca.
- Dieciséis semanas son pocas. Que 6 no haya saltado no asegura que no salte: la tabla de la lectura 2 da 11 % cada ocho semanas.

Si tu umbral saltó acá, avisa de más con estos datos. Podés subirlo para adelante, o dejarlo si una alerta mal bajada cuesta mucho más que revisar una semana tranquila. Escribí cuál de las dos y por qué.

## 7. Cinco a mano

| Alerta | Resumen | Prioridad |
| --- | --- | --- |
| **M-1** | El filtro retuvo un mensaje para `lavadero`, que no se entregó | **Baja**: no llegó a nada |
| **M-2** | `gerencia` entró después de seis fallidos, desde una dirección nueva, y ahora su correo se reenvía afuera | **Alta**: usaron la cuenta y salen datos |
| **M-3** | `mantenimiento` instaló en `hotel-1` el programa que estaba en la lista, en su horario | **Baja**: los registros lo explican |
| **M-4** | `web-editor` cambió un precio a las 02:10 desde su computadora, sin tarea anotada | **Media**: nada lo explica y no hay evidencia de que fuera otra persona |
| **M-5** | Se escribió la clave de `compras` en una página de afuera, y nueve minutos después entraron desde una dirección nueva | **Alta**: evidencia de que alguien usó la cuenta |

1. **M-1 y M-5**, las dos de `correo`: leídas con la escala vieja, 2 parece grave y 5 parece leve. En M-2 y M-3 el número de gravedad también engaña, pero por otra razón: no alcanza solo, y hay que leer los registros.
2. Minutos por alerta × 300 ÷ 60. Con 4 minutos son 20 horas, y en 12 horas entran 12 × 60 ÷ 4 = 180. Medidas con cinco alertas, las cuentas son aproximadas.
3. **Un plan posible**, con 4 minutos:

> Lo hacen Damián y, si falta, Elsa. Los dos hicieron el ensayo este mes.
> Entran 180 de 300. La primera semana entran 86, porque volver a mirar las 94 de `correo` lleva algo más de 6 horas. Primero `correo` e `ingresos`, porque ahí se ve si alguien usa una cuenta ajena.
> Las que no entran quedan en una lista «sin mirar», con la fecha. Si pasan de una semana, Elsa pide horas o avisa a la gerencia.
> Cada dos semanas, cada uno resuelve cinco sorteadas, sin ayuda y con reloj. Si alguno falla más de una o tarda el doble, pasa a ser todas las semanas.

«Cada dos semanas» es una elección nuestra. El capítulo de Google propone hacer guardia una o dos veces por trimestre como mínimo, para otro trabajo. Vale otro número si decís por qué y qué resultado lo cambia. También vale que el agente siga proponiendo en las otras fuentes, si alguien decide cada una. No vale dejar las que no entran en manos del agente solo.

## 8. La editorial de partituras

| Desde el lunes siguiente a la semana | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Etiqueta** | solo | solo | propone | propone | propone | propone | solo | solo |
| **Traducción** | solo | solo | solo | solo | a mano | a mano | a mano | propone |

- **Etiquetas:** de jueves a domingo son 4 días × 12 = 48 de `pagos`. No hacen falta las otras 80 de esos días, salvo que aparezca otra señal.
- **Traducciones:** como no se sabe cuándo empezó, las 7 × 10 = 70 de la semana 5, por lo menos. Además, algunas de la 4: dio 1, y eso no asegura que no hubiera empezado. También buscar en las 8 qué se repite.
- **La respuesta:** «El 4 es para quitarle permisos. Para volver pedimos tres semanas seguidas de hasta 1, y 3 no es hasta 1. Lo que sube es lo seguro que dice estar, no lo que acierta».
- **Mirar primero la respuesta** hace que la muestra deje de comparar dos decisiones separadas. Se ahorra tiempo y se pierde la señal.
- **La persona que se va:** ensayar esta semana con quien la reemplace, unas pocas etiquetas sin ayuda y con reloj, mientras todavía hay a quién preguntarle, y dejar escrito el criterio. Cambiar el nombre en el plan solo no alcanza.
