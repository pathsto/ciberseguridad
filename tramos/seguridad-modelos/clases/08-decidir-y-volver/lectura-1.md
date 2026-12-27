# Cada afirmación con su prueba

## Una frase que nadie puede comprobar

Caso ficticio. Un taller restaura alfombras. Su modelo mira una foto y dice si la alfombra está «sana» o «con polilla». Alguien pide una descripción para decidir si se usa, y recibe esto:

> Modelo de polilla. Muy preciso y probado a fondo. Resistente a fotos tramposas.

Ninguna de las tres frases se puede comprobar. No dicen qué versión, con cuántas fotos ni quién hizo las tramposas. Si mañana falla, tampoco hay a quién preguntarle.

La **ficha** de un modelo (*model card*) es el documento corto que contesta esas preguntas. No hace mejor al modelo. Sirve para que otra persona decida si usarlo, y para volver a mirar cuando algo cambia.

## De la frase a la prueba

Cada afirmación se escribe al lado de la prueba que la sostiene. Si no hay prueba, se saca o se pasa a «no se probó». El taller busca en sus planillas:

| Decía | Qué prueba hay | Con lo que esa prueba sostiene |
| --- | --- | --- |
| «Muy preciso» | 200 fotos sorteadas de mayo: 12 fallas | «Falló 12 de 200, el 6,0 %, entre 3,5 % y 10,2 %» |
| «Probado a fondo» | Ninguna: es una opinión | Se saca. En su lugar va la lista de lo que se probó |
| «Resistente a fotos tramposas» | 10 fotos que preparó quien teje, sin ver los pesos: engañaron 3 | «Con 10 fotos hechas a propósito, sin ver los pesos, falló 3» |

Tres cosas para recordar de esas cuentas. El **denominador** dice sobre cuántos casos: 12 de 200. El **intervalo del 95 %** dice qué tasas son compatibles con lo que salió, y vale para casos sorteados. En la última no va, porque alguien eligió esas fotos: se dice cuántas engañaron y qué sabía quien las hizo.

## El total y cada grupo

El taller separa las mismas 200 fotos por material:

| Grupo | Fallas | Tasa | Intervalo |
| --- | --- | --- | --- |
| Lana | 5 de 170 | 2,9 % | 1,3 % a 6,7 % |
| Seda | 7 de 30 | 23,3 % | 11,8 % a 40,9 % |

Con «6,0 %», quien trae una alfombra de seda decide mal. La plantilla de fichas de Hugging Face lo recomienda: los resultados van separados por los factores que pueden cambiar cómo responde el modelo.

## De qué modelo habla

Las fotos de mayo las contestó la versión 1.3. En junio el taller volvió a entrenar y ahora usa la 1.4. Todo lo de arriba es de la 1.3.

Por eso la ficha empieza con dos datos:

- la **versión** que se probó;
- el **hash** de su archivo, un resumen que cambia si cambia el archivo. Con él, cualquiera comprueba que el archivo que tiene en la mano es el de la ficha.

Una ficha de la 1.3 pegada a la 1.4 puede estar bien escrita y no decir nada del modelo que se usa. Para la 1.4 hay que probar de nuevo.

## Qué lleva

No hay un formato único. La plantilla de Hugging Face tiene, entre otras, estas partes: para qué se usa y para qué no, riesgos y límites, datos, y evaluación. No trae una de ataques. La guía de la AESIA, la agencia española de supervisión de la IA, recomienda documentar qué puntos débiles se encontraron y qué controles se pusieron, por ejemplo frente a datos envenenados. En esta clase la ficha junta las dos cosas:

1. versión, hash y quién responde;
2. para qué es y para qué no;
3. de dónde salen los datos y qué se revisó;
4. resultados, en total y por grupo;
5. ataques probados;
6. qué no se probó;
7. decisión y límites;
8. cuándo volver atrás.

La 6 y la 8 son las que más se olvidan. Son las dos lecturas que siguen.

> **Fuentes:** las partes de la ficha y separar los resultados por factores, en «Uses», «Bias, Risks, and Limitations» y «Evaluation» de la [plantilla comentada de fichas de modelos](https://huggingface.co/docs/hub/model-card-annotated), de Hugging Face, Apache-2.0. Documentar vulnerabilidades y controles, en el §5 de la [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), de la AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: selección, resumen y traducción. La lista de ocho partes es propia. El taller y sus números son inventados.
