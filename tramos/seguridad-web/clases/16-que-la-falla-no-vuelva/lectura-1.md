# Un aviso señala un lugar

## Lo que llega y lo que falta

Caso ficticio. Un vivero tiene una aplicación con sus pedidos. Un lunes llega este aviso:

> Busqué los pedidos de D'Ávila y la página contestó «Algo falló».

El aviso cuenta un **síntoma**: qué vio una persona, en un lugar. No dice por qué pasa ni dónde más pasa. Para que no vuelva hacen falta cuatro cosas, en este orden:

1. **Reproducirlo con una prueba**, que falle hoy.
2. **Encontrar la causa** y arreglarla.
3. **Buscar la misma causa** en el resto del programa.
4. **Dejar una prueba** que avise si vuelve, ahí o en un lugar nuevo.

Es fácil cortar en el segundo paso. El aviso se cierra y todo parece en orden.

## La prueba que falla por el motivo justo

```python
def test_un_apellido_con_apostrofo(self):
    respuesta = self.cliente.get("/buscar", query_string={"apellido": "D'Ávila"})
    self.assertEqual(respuesta.status_code, 200)
```

Corrida antes del arreglo, dice `AssertionError: 500 != 200`. Es lo que contaba el aviso. Ahora hay una manera de saber cuándo está arreglado que no depende de la memoria de nadie.

Mirá siempre **por qué** falla. `FAIL` quiere decir que comparó y dio distinto. `ERROR` quiere decir que la prueba se cortó antes de comparar: por ejemplo, por un nombre mal escrito. Una prueba cortada también se ve en rojo, y no muestra nada sobre el aviso.

## El mismo origen, otro síntoma

La función pegaba el apellido adentro del texto de la consulta. El apóstrofo de D'Ávila cerraba el texto antes de tiempo y la consulta quedaba mal escrita. El arreglo es pasar el apellido como **parámetro**: la consulta va por un lado, con un `?`, y el dato por otro.

Esa es la **causa**: un dato ajeno forma parte de la orden. Una **variante** es otro lugar con la misma causa.

| | En el vivero |
| --- | --- |
| Síntoma | La búsqueda falla con un apóstrofo |
| Causa | El dato se pega en la consulta |
| Variante | El filtro por barrio también pega su dato. Nadie avisó, porque ningún barrio lleva apóstrofo |
| Parecido que no es variante | La página de envíos falla porque se terminó el espacio en el disco |

Buscar por el síntoma, «páginas que contestan 500», trae los envíos y deja afuera el filtro. Buscar por la causa, «consultas con un dato pegado», hace lo contrario. Por eso conviene escribir la causa en una frase, sin el nombre de la página del aviso. Si la frase dice «la búsqueda anda mal», todavía es el síntoma.

## Lo que recomienda el NIST

El NIST, el instituto de normas técnicas de Estados Unidos, publicó una lista de prácticas para desarrollar software seguro, el SSDF. Dos de ellas son esta clase:

- **RV.3.3**: revisar el software en busca de fallas parecidas, para eliminar la clase entera, y arreglarlas sin esperar a que alguien de afuera avise.
- **PW.8.2**, en su tercer ejemplo: sumar a las pruebas del proyecto las de las fallas que ya se informaron, para que no se vuelvan a introducir.

Las prácticas dicen qué lograr, no con qué herramienta. En las dos lecturas que siguen vas a ver una manera chica de hacerlo.

> **Fuente:** las prácticas RV.3.3 y PW.8.2, de la tabla 1 de [NIST SP 800-218, Secure Software Development Framework (SSDF) 1.1](https://csrc.nist.gov/pubs/sp/800/218/final), de Souppaya, Scarfone y Dodson, 2022; paráfrasis propia, solo se enlaza. El caso del vivero, la prueba y la tabla son propios.
