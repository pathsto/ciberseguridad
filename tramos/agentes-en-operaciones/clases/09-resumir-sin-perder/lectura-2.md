# La lista se escribe antes

## De la regla a la lista

Si primero leés el resumen, es fácil dar por importante lo que el resumen cuenta. Por eso la lista de lo que no puede faltar se escribe **antes**, mirando solo la regla. Tres preguntas alcanzan para armarla:

1. **¿Qué hechos nombra la regla?** Cada uno es un renglón.
2. **¿Qué tiene que ser lo mismo, o venir después?** La misma cuenta, el mismo equipo, un pedido anterior. Cada una es una relación.
3. **Si la respuesta fuera «no hubo», ¿qué fuente tendría que estar completa?**

Caso ficticio. En una ludoteca, la regla es: «se llama al dueño si una cuenta que falló cinco ingresos después entró desde la misma dirección». La lista de antes:

```text
hecho    | ? | fallido  | cinco ingresos fallidos
hecho    | ? | correcto | un ingreso correcto después
relacion | ? |          | la misma cuenta en los fallidos y en el correcto
relacion | ? |          | la misma dirección en los fallidos y en el correcto
hecho    | ? | completo | la fuente no tuvo huecos, si no aparece un correcto
```

El signo de pregunta es el id del evento, que todavía no conocés. Se completa después, con los registros abiertos.

## Cómo la busca un programa

Con los ids puestos, un programa corto, el **control**, puede buscar cada renglón en el resumen:

| Renglón | Qué busca | Ejemplo en la ludoteca |
| --- | --- | --- |
| **hecho** | Una frase que nombre el evento **y** su dato | `J-09` y `correcto` |
| **relacion** | **Una misma frase** que nombre todos los eventos **y** el dato que comparten | `J-07`, `J-09` y `192.0.2.44` |

Lo importante es «una misma frase». Mirá estas dos:

> La cuenta caja falló a las 23:10 (J-07). A las 23:40 hubo un ingreso correcto (J-09).

Los dos ids están. Si el control los buscara en todo el resumen, diría que la relación está. Al pedir que una frase los junte con el dato que comparten, se da cuenta de que falta.

Una **ausencia**, como «no hubo ingresos desde afuera», no tiene un evento que la muestre. El control no puede buscar su id: la leés vos, y mirás si la fuente estaba completa.

## Uno para completar

En la misma ludoteca, otra regla: «si se descargan más de 200 archivos de noche, se llama al dueño, salvo que la misma cuenta lo haya avisado antes». El resumen dice:

> A las 02:15 la cuenta juegos descargó 340 archivos (K-05). Había un aviso de descarga anotado a las 17:00 (K-02).

Completá en tus notas: «Los hechos que la regla necesita están: …. La relación que falta es…. El renglón de la lista sería: relacion | … | … | …. Con este resumen solo, la decisión es… porque…».

> **Fuente:** separar la cuenta de hechos de la cuenta de relaciones, y buscar con palabras e identificadores fijados de antemano, adaptado del §4.4, la tabla 2 y el §6 de [The AI Sedition Acts](https://arxiv.org/abs/2612.13127), de Talasila y colegas, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y una versión más simple para registros. Las tres preguntas, el control y los casos son propios.
