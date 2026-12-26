# Cuánto aguanta el orden (7 min)

Una cola con puntajes parece exacta. Antes de confiar en ella hay que hacerle dos preguntas: si con los mismos datos sale siempre el mismo orden, y si el orden cambia mucho cuando un peso cambia poco.

## Los empates también se deciden

`sorted`, de Python, es estable: si dos elementos tienen la misma clave, los deja en el orden en que venían. Eso puede jugar en contra. Probalo si querés:

```python
casos = [("P", 14, "10:20"), ("Q", 14, "09:05")]
al_reves = [("Q", 14, "09:05"), ("P", 14, "10:20")]

por_puntaje = lambda c: -c[1]
print([c[0] for c in sorted(casos, key=por_puntaje)])
print([c[0] for c in sorted(al_reves, key=por_puntaje)])

con_desempate = lambda c: (-c[1], c[2], c[0])
print([c[0] for c in sorted(casos, key=con_desempate)])
print([c[0] for c in sorted(al_reves, key=con_desempate)])
```

```text
['P', 'Q']
['Q', 'P']
['Q', 'P']
['Q', 'P']
```

Las dos primeras listas son distintas, con los mismos casos. Quien abra la cola a la tarde puede ver otro orden que quien la abrió a la mañana, y nadie sabría por qué.

La segunda clave tiene tres partes. Python compara la primera; si empatan, la segunda; si empatan, la tercera. El signo menos está porque `sorted` pone primero lo más chico, y acá va primero el puntaje más alto. La última parte es el identificador, que no se repite: con eso ya no queda ningún empate.

Que el orden sea siempre el mismo no quiere decir que sea bueno. Quiere decir que se puede discutir: si alguien no está de acuerdo, señala un peso o un dato, no la suerte.

## Mover un peso

Los pesos los eligió alguien. ¿Por qué 2 y no 3? Muchas veces no hay una razón fuerte. Entonces conviene ver qué pasa al cambiarlos un poco.

**Caso ficticio.** Una cola tiene lugar para tres casos por turno, y llegaron cuatro. Estos son sus valores de importancia, evidencia y espera: R, 3, 3 y 3; S, 3, 3 y 1; T, 1, 2 y 3; U, 3, 1 y 1.

| Pesos: importancia, evidencia, espera | Primeros tres |
| --- | --- |
| Los elegidos: 2, 1, 2 | R, S, T |
| Importancia 3 | R, S, U |
| Importancia 1 | R, T, S |
| Evidencia 2 | R, S, T |
| Espera 3 | R, T, S |
| Espera 1 | R, S, U |

R y S aparecen en las seis filas. T y U se turnan. Entonces se puede decir:

- «R y S están entre los tres primeros con todos los pesos que probamos.»
- «Entre T y U, la respuesta depende de un peso que nadie puede defender con mucha firmeza.»

La segunda frase no es una falla. Ahorra discutir por un punto y manda a buscar otra cosa: un dato que falta, una hora límite, otra fuente.

Si al mover un poco cada peso cambian los tres, el orden no es tan seguro como parece. Puede que los casos sean parecidos de verdad. En ese caso, conviene decirlo y mirar los que están cerca del corte.

## Un ejemplo de verdad

CISA, la agencia de ciberseguridad de Estados Unidos, publicó cómo calcula un puntaje de 0 a 100 para sus incidentes, con ocho categorías y un peso para cada una. En el documento aclara que los pesos y los valores dependen de cada organización, y que el resultado no es una medida absoluta del riesgo.

> **Solo consulta:** [National Cyber Incident Scoring System](https://www.cisa.gov/sites/default/files/2023-01/cisa_national_cyber_incident_scoring_system_s508c.pdf), de CISA, en inglés: «Overview» y «Formula». [Ordenar](https://docs.python.org/es/3/howto/sorting.html), de la documentación de Python, en español: la parte sobre estabilidad. Paráfrasis. El programa, su salida y el caso son propios.

## Para llevarte

- Primero se junta y después se ordena. Une la identidad conocida, el equipo y el tiempo desde la alerta anterior; la dirección sola se equivoca para los dos lados.
- El orden sale de qué está en juego, qué tan firme es la evidencia y si esperar empeora las cosas. No sale de cuántas alertas hay ni de cuál llegó primero.
- Un dato que falta no es un valor bajo. Se ve en la cola y alguien lo busca.
- Un orden que se repite se puede discutir. Uno que cambia con cualquier peso no alcanza para decidir solo.
