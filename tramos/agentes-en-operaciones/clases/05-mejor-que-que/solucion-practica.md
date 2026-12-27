# Una resolución de referencia

## 1. Las lecturas

- **Cerrar todo:** el *recall* da 0, porque no escala ningún ataque («the fraction of attack-related alerts that are escalated»). La *precision* no se puede calcular: es una parte de las alertas escaladas, y no hay ninguna.
- **Alerta por alerta:** porque todas las configuraciones investigaron las mismas («every configuration investigates the same alerts»).
- **Direct-Prompt con GPT-4.1:** fue la mejor en un escenario, con 0,744, y la última en el otro, con 0,400. También sirve la frase del hallazgo 1: ese orden no se traslada.
- **McNemar:** usa *b* y *c*, donde una prueba da positivo y la otra negativo. No dice qué clase de error hay en cada una, ni cuál importa más. En «Definition», *b* y *c* son resultados distintos; acá miramos además cuál de los dos acertó.

## 2. El criterio y la predicción

El criterio de Elsa: **hasta 5 perdidos, ninguno de `descarga`, hasta 30 de más**. Los 30 salen de las diez horas: 600 ÷ 20. `descarga`, porque lo que salió no vuelve. El 5 es una elección: uno de cada cuatro.

El tuyo puede ser otro. Lo que tiene que tener es una razón por número, escrita antes.

**Cerrar todo:** 180 aciertos y 20 perdidos.

## 3. Las tres cuentas

**A mano:** `sola` tiene 5 aciertos, 2 perdidos (F-06 y F-10) y 3 de más (F-02, F-05 y F-09). `con_agente` tiene 6 aciertos, 2 perdidos (F-04 y F-10) y 2 de más (F-05 y F-08). Cada una encontró 2: 2 + 2 = 4. Decidieron distinto en F-02, F-04, F-06, F-08 y F-09.

Hay otras formas de escribirlas que también están bien; lo que cuenta es que `revisar.py` diga «Todo bien». Este es el archivo completo, con lo de la parte 5:

```python
def contar(alertas, forma):
    aciertos = 0
    perdidos = 0
    de_mas = 0
    for alerta in alertas:
        if alerta["problema"] == "si" and alerta[forma] == "cerrar":
            perdidos += 1
        elif alerta["problema"] == "no" and alerta[forma] == "escalar":
            de_mas += 1
        else:
            aciertos += 1
    return aciertos, perdidos, de_mas


def distintas(alertas, una, otra):
    return [alerta["id"] for alerta in alertas if alerta[una] != alerta[otra]]


def costo(alertas, forma, costos):
    total = 0
    for alerta in alertas:
        tipo = alerta["tipo"]
        minutos = costos["minutos"][forma][tipo]
        if alerta["problema"] == "no" and alerta[forma] == "escalar":
            minutos += costos["minutos_de_mas"]
        total += minutos * costos["minuto"] + costos["modelo"][forma][tipo]
    return total
```

`distintas` no mira `problema`: para saber si decidieron distinto alcanza con las dos decisiones. Quién acertó se mira después. El renglón entre corchetes hace lo mismo que un `for` con `append`.

## 4. La primera tanda

**Por aciertos:** con el agente 187, cerrar todo 180, regla 174, Elsa sola 169. **Por perdidos, de menos a más:** con el agente 4, Elsa sola 5, regla 9, cerrar todo 20. No es el mismo orden: cerrar todo es segunda en uno y última en el otro.

**El tipo que se pierde:** `descarga`. Elsa sola encontró las 2, y con el agente perdió las 2. El total no lo muestra, porque bajó de 5 a 4.

**Las 30 distintas:** con el agente acierta en 24 y Elsa sola en 6. 169 + 24 − 6 = 187.

- **Las 24:** 21 escaladas de más que se evitaron y 3 problemas encontrados: A-055, A-127 y A-151.
- **Las 6:** 4 escaladas de más (A-049, A-199, A-159 y A-191) y **2 problemas, A-075 y A-146**, los dos de `descarga`.

En esas dos miraría el registro entero de la descarga: a qué hora fue, desde qué dirección y con qué cuenta. Sirve cualquier dato que separe una descarga prevista de otra que no lo era. Los datos no dicen por qué se cerraron.

## 5. El costo y la decisión

**A mano, sin las de más:**

| Tipo | Elsa sola | Con el agente |
| --- | --- | --- |
| `ingreso` | 6 × 5 = 30 | 2 × 5 + 6 = 16 |
| `correo` | 8 × 5 = 40 | 3 × 5 + 10 = 25 |
| `programa` | 3 × 5 = **15** | 2 × 5 + 15 = **25** |
| `descarga` | 12 × 5 = 60 | 3 × 5 + 20 = 35 |

**La casilla de `ingreso`:** 90 × 16 = 1.440, más 4 × 20 × 5 = 400. Son 1.840 ÷ 90 = 20,44.

**Descargas:** al número le faltan los dos problemas perdidos. Nadie les puso precio; los frena el criterio.

**El reparto, con el criterio de Elsa:**

| Tipo | Quién | Por qué |
| --- | --- | --- |
| `ingreso` | agente | Pierde 1 contra 2, escala 4 de más contra 14 y cuesta 20,44 contra 45,56 |
| `correo` | agente | Pierde 0 contra 2, escala 3 de más contra 7 y cuesta 31 contra 54 |
| `programa` | persona | Deciden igual en las 36, y con el agente cada una cuesta 10 créditos más |
| `descarga` | persona | Perdió 2 de 2, y el criterio dice ninguno |

Ese reparto acierta 186, uno menos que el agente en todo, y es de los dos el que cumple: 2 perdidos, ninguno de `descarga` y 12 de más.

**`más casos`** también se puede defender en `ingreso`, `correo` y `programa`: hubo 8, 6 y 4 problemas. Mientras tanto decide Elsa sola. En `descarga` también: hubo solo 2, y mientras tanto el criterio se cumple.

**Si tu criterio era otro:**

| `ninguno de`, con 5 y 30 | Cumplen en la primera tanda | Qué se sigue |
| --- | --- | --- |
| `descarga` | Elsa sola y el reparto | Lo de arriba |
| `correo` | Con el agente y el reparto | Usarlo en `ingreso` y `correo`, y también en `descarga` si aceptabas perder las 2. En `programa` cuesta más y decide igual |
| `ingreso` | Ninguna | Las dos formas perdieron alguno, así que no se cumple con lo que hay. Se busca otra cosa para ese tipo o se juntan más casos. Mientras tanto se pueden defender las dos: con el agente, porque perdió 1 contra 2, o Elsa sola, para no adoptar algo que no cumple. Lo que hace falta es decir que ninguna cumple |
| `programa` | Ninguna | Las dos perdieron el mismo. Mientras se busca otra cosa, Elsa sola: deciden igual y cuesta menos |

Con hasta 4 perdidos, o hasta 20 de más, Elsa sola deja de cumplir y el reparto cumple. Con menos de 2 perdidos no cumple ninguna. La decisión está bien si sale de **tu** criterio.

**Qué le quitaría la tarea.** Por ejemplo: en `ingreso` y `correo`, más de 2 perdidos en una tanda de 200, o una revisión de `correo` que pase de 6 minutos en promedio. Ahí empatan sin contar las de más: (40 − 10) ÷ 5. En `ingreso` empatan en 4,8. Para enterarse de los perdidos, cada mes Elsa sortea algunas de las cerradas y las investiga enteras. Si aparece uno en la muestra, revisa todas las cerradas de los dos tipos antes de comparar con el 2: con 3 perdidos entre 120 cerradas, una muestra de 30 no muestra ninguno el 42 % de las veces.

## 6. La segunda tanda

**El orden cambió:** Elsa sola 182, con el agente 179, regla 172 y cerrar todo 170. En la primera, Elsa sola había quedado última. Entre ellas dos la diferencia es chica: decidieron distinto en 29, 16 a favor de Elsa sola y 13 del agente. Eso solo no descarta el azar. Lo que pesa son las 13 descargas perdidas contra ninguna.

**Lo que cambió es sobre todo la mezcla.** En `ingreso`, `correo` y `programa` pasó algo parecido a la primera vez. En `descarga` había perdido 2 de 2 y ahora perdió 13 de 16. La diferencia es que esos problemas pasaron a ser más de la mitad del total.

**El reparto** pierde 1, ninguno de `descarga`, escala 10 de más y es el que más acierta: 189. Cumple con alertas que no se usaron para elegirlo. Si le habías dejado `descarga` al agente, tu reparto pierde al menos 14: con hasta 5 perdidos, no cumple.

**El costo:** el reparto sale 42,45 por alerta y el agente en todo, 31,20. Son 11 créditos más por alerta, y 13 problemas menos perdidos.

**Una decisión final:** «El agente propone en `ingreso` y `correo`. En `programa` y `descarga` decide Elsa sola. En las dos tandas el reparto entero perdió 2 y 1 problemas, ninguno de `descarga`, con 12 y 10 de más; en los dos tipos del agente se perdieron 1 y 0. Se lo quitamos con más de 2 perdidos en esos dos tipos por tanda, o si revisar un correo pasa de 6 minutos».

**Qué no demuestra**, por ejemplo: que vaya a andar igual con otra persona o con otra versión del agente; que Elsa no se haya acordado de alguna alerta en la segunda vuelta; o cuánto cuesta mantener el agente. Los datos, además, son inventados.

## 7. La cooperativa de miel

- **Aciertos:** sola, 1 perdido y 12 de más, 87. Con el agente, 2 y 4, 94. Cerrar todo, 92.
- **Criterio:** sola cumple los tres (1, ninguno de pagos, 12). Con el agente también (2, ninguno de pagos, 4). Cerrar todo no: pierde 8, y 2 son de pagos.
- **Las 13:** con el agente acierta 7 más, así que son 10 y 3. Sola se equivocó en 13, y 10 están entre las distintas: en las otras 87 se equivocan las dos en 3. Del otro lado da igual: 6 − 3 = 3.
- **Costo por alerta:** sola, 4 × 3 = 12, más 12 × 10 × 3 = 360 entre 100: **15,60**. Con el agente, 3 × 3 + 10 = 19, más 4 × 30 = 120 entre 100: **20,20**.
- **Decisión:** no usarlo. Las dos cumplen, y con el agente cada alerta cuesta más y se perdió un problema más. Lo que mejora, las escaladas de más, ya está contado en el costo. Tampoco conviene por tipo: accesos, 16,50 contra 20; pagos, 18 contra 22; cámaras, 13 contra 20. Juntar más casos, y mientras tanto seguir a mano, también se puede defender.
- **Empate:** 15,60 − 1,20 − 9 = **5,40** créditos por alerta. Aun así, seguiría mirando los perdidos: 2 contra 1.
- **La frase:** «Acierta 94 de 100, contra 87 de la persona sola y 92 de cerrar todo. Perdió 2 problemas contra 1, y cada alerta cuesta 20,20 créditos contra 15,60».

Acá lo que decide no es un tipo de problema perdido, como en las termas: el criterio se cumple y decide el costo.
