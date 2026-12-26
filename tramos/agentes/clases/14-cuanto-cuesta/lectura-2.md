# Dividir por lo que quedó hecho

## Tres números que parecen el mismo

Con el gasto de un agente se pueden hacer tres divisiones:

| Número | Qué se divide | Qué contesta |
| --- | --- | --- |
| Costo por llamada | Gasto en modelo ÷ llamadas | Si las llamadas son baratas |
| Costo por intento | Gasto ÷ tareas empezadas | Cuánto se gasta cada vez que se prueba |
| **Costo por tarea cumplida** | **Todo el gasto ÷ tareas cumplidas** | **Cuánto cuesta cada resultado que sirve** |

Un diseño puede ganar en el primero y perder en el último. Le pasa al que hace llamadas baratas, pero necesita muchas o falla seguido.

## Qué entra arriba

**Las que fallaron.** Una tarea que no se cumplió también gastó. Si se la saca de la cuenta, el diseño que más falla parece el más barato.

**El tiempo de quien revisa.** Alguien mira cómo quedó cada tarea. Esos minutos cuestan, aunque no aparezcan en la factura del modelo. Para sumarlos, hay que ponerle un precio al minuto.

## Qué entra abajo

Solo las **cumplidas**: las que dejaron hecho lo que se pidió. Se decide mirando el resultado, por ejemplo la base de datos. No alcanza con que el agente haya contestado «listo», porque un modelo puede escribir algo falso con seguridad.

## Un caso para completar

Caso ficticio. Un vivero probó un agente con 20 pedidos. Cumplió 15. El modelo gastó 90 créditos en total. Revisar los 20 llevó 30 minutos, y el minuto cuesta 4 créditos. Completá en papel los dos huecos:

1. Revisión: 30 × 4 = 120 créditos.
2. Gasto total: 90 + 120 = ______ créditos.
3. Costo por tarea cumplida: ______ ÷ ______ = 14 créditos.

En el paso 3, escribí también por qué no se divide por 20.

## Mirar los dos números juntos

El artículo «AI Agents That Matter» muestra el problema del otro lado: mirar solo cuántas tareas se cumplen. Reintentar muchas veces puede subir los aciertos, y también el gasto, sin un tope a la vista. Por eso pide mostrar los dos números juntos. En una de sus pruebas, agentes con aciertos muy parecidos tenían costos que diferían en casi cien veces.

Es un trabajo de 2024, con modelos de esa época y problemas de programación. Sirve para la idea, no para saber cuánto cuesta un agente hoy. En esa sección cuenta lo que gasta el modelo, no los minutos de quien revisa: eso lo sumamos nosotros.

Antes del chequeo, tapá la página y escribí qué va arriba y qué va abajo en el costo por tarea cumplida.

> **Fuente:** que los aciertos solos no alcanzan para comparar agentes, y que con aciertos parecidos el costo puede variar en casi dos órdenes de magnitud, está en el §2 de [AI Agents That Matter](https://arxiv.org/abs/2407.01502), de Sayash Kapoor y otros (2024), en inglés, sin licencia abierta. Se enlaza y se cuenta con palabras propias. El costo por tarea cumplida con minutos de revisión, la tabla y el caso son propios.
