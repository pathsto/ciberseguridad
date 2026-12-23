# Primero los casos, después la regla (8 min)

## De la hipótesis a las partes

**Caso ficticio.** Un club de remo guarda en una sola tabla los registros de dos fuentes: `cuentas`, donde se dan de alta las tarjetas, y `puerta`, el lector del galpón. Alguien escribió esta hipótesis:

> Alguien da de alta una tarjeta y la usa enseguida para entrar al galpón. Se vería un alta y, hasta 300 segundos después, una apertura con esa misma tarjeta. El alta y la apertura pueden caer en el mismo segundo. Las altas del servicio `carga-anual` no cuentan. Si no quedó anotado quién hizo el alta, cuenta igual.

Una **regla de detección** es esa hipótesis escrita como una búsqueda que corre sola y avisa cuando encuentra algo. Tiene cinco partes:

| Parte | En el club |
| --- | --- |
| Qué hecho se busca | Una apertura del galpón |
| Qué tuvo que pasar cerca | Un alta de tarjeta |
| Qué los une | La misma tarjeta |
| En qué plazo | De 0 a 300 segundos después, con los dos bordes adentro |
| Qué se exceptúa | Las altas que se sabe que hizo `carga-anual` |

## Los casos, antes de escribir nada

Antes de escribir la regla conviene decidir qué tiene que hacer con eventos concretos. Si los casos se escriben después, es fácil copiar lo que la regla ya hace, con sus errores incluidos.

Estos parten todos de lo mismo: `ana` da de alta la tarjeta 88 a las 9:00:00.

| Caso | Qué cambia | ¿Avisa? | Por qué |
| --- | --- | --- | --- |
| 1 | La 88 abre a las 9:02:00 | Sí | Es lo que se busca |
| 2 | Abre a las 9:05:00 | Sí | Son 300 segundos justos, y el borde entra |
| 3 | Abre a las 9:05:01 | No | Se pasó por un segundo |
| 4 | A las 9:02:00 abre la 31 | No | Es otra tarjeta |
| 5 | La 88 abrió a las 8:58:00 | No | Fue antes del alta |
| 6 | El alta la hizo `carga-anual` | No | Es la excepción |
| 7 | El alta no dice quién la hizo | Sí | No consta que sea la excepción |

Fijate en dos cosas.

**Cada caso que no avisa cambia una sola cosa.** Si la tarjeta fuera otra y además abriera una hora después, la regla callaría y no sabrías por cuál de las dos condiciones. Una podría estar mal escrita sin que nadie lo note.

**El borde se prueba de los dos lados.** El caso 2 descubre una regla que corta antes. El caso 3, una que corta tarde. Un caso a los dos minutos no descubre ninguna de las dos.

## Dos maneras de equivocarse

Una regla puede avisar cuando no debía: eso es un **falso positivo** (*false positive*). O puede callar cuando tenía que avisar: un **falso negativo** (*false negative*). El primero se nota, porque alguien recibe el aviso y se queja. El segundo no hace ruido. Por eso los casos que tienen que avisar son más de uno, y cubren también lo raro: el borde y el dato que falta.

Hay una tercera situación, que no es de la regla: si los registros no llegaron, la regla calla sin haber mirado nada. Que no avise solo quiere decir algo en las horas en que la fuente estaba mandando.

> El caso del club es inventado. La división en partes y la tabla son propias.
