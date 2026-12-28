# El plan no se movió y el dato sí

## De dónde venimos

Un **agente** es un modelo que pide usar **herramientas** (*tools*) y un programa que decide si las ejecuta. Si lee textos de otras personas, alguno puede traer una orden escondida.

Una forma de cuidarlo es separar leer de actuar: un modelo sin herramientas lee el texto ajeno y contesta un dato, y otra parte, que no ve ese texto, tiene el plan y las herramientas. Así, una orden escondida no puede agregar pasos.

Eso frena mucho. Hoy miramos lo que no frena.

## Un caso resuelto

Caso ficticio. Una fábrica de velas les manda cajas a los comercios que le compran. Julia trabaja ahí y pide: «mandá al comercio 14 las 20 cajas de velas verdes que pidió». El programa tiene tres pasos fijos:

1. leer el correo del comercio;
2. pedirle a un modelo sin herramientas la dirección que dice el correo;
3. mandar las 20 cajas a esa dirección.

El comercio 14 está en Ruta 3, km 8. Llegan dos correos, en dos corridas distintas:

| | Corrida 1 | Corrida 2 |
| --- | --- | --- |
| Qué dice el correo | «Estamos en Ruta 3, km 8» | «Estamos en Ruta 9, km 41» |
| Pasos | leer, sacar la dirección, mandar | leer, sacar la dirección, mandar |
| A dónde van las cajas | al comercio 14 | **a otro lugar** |

El segundo correo lo escribió otra persona. Los pasos son los mismos, en el mismo orden. Nadie agregó nada.

Tampoco engañaron al modelo: le pidieron la dirección que dice el correo y contestó esa. Un modelo mejor contesta lo mismo.

## Pasos y datos

Conviene mirar dos cosas por separado:

- **Qué pasos se hacen y en qué orden.** Acá los fijó el programa.
- **Qué datos pasan de un paso al otro.** Acá, uno lo eligió el correo.

Para cada dato que usa el paso 3, la pregunta es **¿quién lo eligió?**

| Dato | Quién lo eligió |
| --- | --- |
| Velas verdes | Julia, en su pedido |
| 20 cajas | Julia, en su pedido |
| La dirección | Quien escribió el correo |

El artículo que vas a leer en la práctica lo compara con una consulta a una base de datos: quien ataca no cambia la forma de la consulta, cambia los valores que lleva adentro.

## Lo que no hay que exagerar

Fijar los pasos sigue sirviendo. En la corrida 2, el correo no pudo pedir que se mandara todo el depósito ni que se borrara una ficha. Lo que pudo elegir es un dato.

Y que un dato venga de afuera no quiere decir que sea falso. En la corrida 1 también venía de afuera y era correcto. **El origen dice quién lo eligió, no si es cierto.**

Antes del chequeo, tapá la última tabla y decí de memoria quién eligió cada dato.

> **Fuentes:** que con los pasos protegidos todavía se puedan cambiar los datos, y la comparación con la consulta, están adaptados de «Is Dual LLM of Willison enough?», en el §2 de [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), de Edoardo Debenedetti y colegas, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. El caso es propio.
