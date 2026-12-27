# Qué no detecta el control

Para comparar con tus notas de la lectura 2: están los 340 archivos y el aviso anterior. Falta que los dos sean de la misma cuenta: `relacion | K-02 K-05 | juegos | el aviso es de la cuenta que descargó`. Con ese resumen solo no alcanza para decidir: hay que abrir K-02.

## Cuatro límites

- **Lo que no está en tu lista.** El control contesta «está todo» cuando está todo lo que **vos** anotaste. Si no se te ocurrió que la dirección podía repetirse en dos cuentas, tampoco la va a extrañar.
- **Lo que la frase quiere decir.** «No se pudo saber si J-07 y J-09 vienen de 192.0.2.44» nombra los dos ids y la dirección. El control la acepta, y la frase dice que no se sabe.
- **Otra forma de decirlo.** Si el agente escribe «entró bien» y tu lista busca `correcto`, el control marca que falta. Es una falsa alarma. Pasa lo mismo si la relación se entiende por dos frases seguidas.
- **Si lo que falta importa.** Marca igual un dato que cambia la decisión y uno que no. Si la regla pide llamar cuando pasa algo, y el resumen muestra que pasó, no hace falta saber si después faltó una hora de datos.

O sea: el control dice **dónde mirar**. La decisión la tomás vos, con la regla.

## Una ayuda barata

Hay una cuenta que no depende de tu lista: qué eventos **no nombra** el resumen. La hace el programa comparando ids, no el agente. En el cineclub, el resumen 1 no nombraba H-03, y alcanzaba con abrir ese renglón.

No sirve para todo. El resumen 2 nombraba H-01 y H-03, y le faltaba la relación. Y uno corto y bueno deja muchos afuera.

## Pedirlo mejor

Podés pedirle al agente un resumen con una **plantilla** que haga visible lo que suele perderse:

1. los hechos que la regla necesita, con su id y su valor tal como está en el registro;
2. cada relación en **una** frase, con los ids y el dato que comparten;
3. de qué fuente, equipo y horas faltaron datos, o que no faltaron.

Una plantilla ayuda a leer y a controlar. No obliga al agente a cumplirla ni prueba que lo que falta esté dicho: para eso siguen estando los eventos.

## Para decidir sin ayuda

Caso ficticio. Un taller de vitrales tiene esta regla: «se llama a la dueña si el horno pasó los 900 grados sin que nadie estuviera de turno». Un agente deja este resumen:

> El horno llegó a 930 grados a las 23:20 (L-06). Marcos tuvo turno esa noche (L-02). No faltaron datos del horno (L-09).

Anotá: qué falta para decidir, qué renglón de la lista lo pediría, qué contestaría el control si tu lista tuviera solo `hecho | L-06 | 930` y `hecho | L-02 | Marcos`, y qué harías ahora.

## Para llevarte

- Un resumen sirve si lleva a la misma decisión que los eventos. Que todo sea cierto no alcanza, y que sea corto no es un defecto.
- Escribí antes qué hechos y qué relaciones no pueden faltar, mirando la regla y no el resumen.
- Una relación tiene que estar dicha en una frase, con los ids y el dato que comparten.
- «Está todo» quiere decir que está lo de tu lista.

> **Fuente:** que una medida con palabras fijas puede no reconocer otra forma de decir lo mismo, y que conviene comparar la decisión del resumen con la de los registros, adaptado de los §§5.1 y 6 de [The AI Sedition Acts](https://arxiv.org/abs/2612.13127), de Talasila y colegas, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Los demás límites, la plantilla y los casos son propios.
