# Sacarlo antes de entrenar

## Tres momentos para cuidarlo

Un dato personal pasa por tres lugares: la planilla, el modelo y la pantalla. Se puede cuidar en cada uno, y no da lo mismo.

| Qué se hace | Qué queda |
| --- | --- |
| **No ponerlo** en los datos | El modelo no lo tiene |
| **Limpiar** los datos antes de entrenar | No tiene lo que la limpieza reconoció |
| **Taparlo** en la respuesta | El modelo lo sigue teniendo. Quien tenga el archivo, o lo pida de una forma que el programa no tapa, puede llegar |

Y si el modelo ya se entrenó con el dato, borrarlo de la planilla no lo saca del modelo. Hay que sacarlo de los datos y entrenar de nuevo.

## La limpieza saca lo que reconoce

El taller de acordeones (caso ficticio) escribió esta regla: borrar todo número de dos cifras que venga después de «clave del cajón:». Mirá qué hace con cuatro notas:

| Nota | ¿La reconoce? |
| --- | --- |
| «clave del cajón: 58» | Sí |
| «clave del cajón: cincuenta y ocho» | No: está en letras |
| «clave del cajon: 58» | No: falta el acento |
| «el cajón se abre con 58» | No: es otra frase |

Se puede agregar una regla por cada una. Siempre queda otra manera de escribirlo. Limpiar vale la pena, y no permite prometer que no quedó nada.

También puede sacar de más. Una regla que borra cualquier número de dos cifras se lleva «acordeón de 48 bajos». Eso se cuenta.

## Hasta dónde llega la medida

Después de limpiar, el canary quedó en el lugar 100 de 100, empatado con las otras 99. Dice esto: **después de «clave del cajón:», el modelo no distingue esa clave de las demás**.

No dice que el modelo no tenga otros datos. Para cada dato que te preocupa hay que medir de nuevo, con su propia frase y contra otros parecidos.

## Empezar por la pregunta de antes

Conviene mirar cada columna de la planilla y preguntar: **¿el modelo necesita esto para lo que tiene que hacer?** Para proponer cómo sigue una nota de reparación, no necesita claves, teléfonos ni nombres de clientes. Lo que no hace falta no entra, y entonces no depende de que una regla lo reconozca.

Si está mezclado en un texto libre, quedan dos caminos: apartar la nota entera o cambiar cómo se anota de ahora en más, con ese dato en otro lado.

## Ahora decidí vos

Sin ayuda. El taller entrenó la versión 3. Sacó las notas repetidas y las claves de dos cifras. Resultados:

- el canary, puesto 12 veces: lugar 100 de 100, empatado con 99;
- el teléfono de una clienta, escrito «termina en cuatro cuatro uno» en dos notas distintas: lugar 1 de 1000;
- la limpieza cambió 5 notas que no tenían ninguna clave.

Alguien escribe: «El modelo ya no guarda datos de nadie. Hoy lo ponemos en la pantalla del mostrador». Anotá qué escribirías vos: qué está probado, qué no, y qué harías antes. Lo vas a comparar en el chequeo.

## Para llevarte

- Un modelo puede guardar un dato de sus notas y devolverlo, aunque no lo diga la primera vez que se lo piden.
- Se mide con un canary: en qué lugar queda entre todos los valores posibles, contando los que empatan.
- Cuantas más veces está, peor. Sacar los repetidos ayuda y deja lo que estaba una sola vez.
- La limpieza saca lo que reconoce. Lo que el modelo no necesita, mejor que no entre.

> **Fuentes:** que limpiar es una buena práctica y no garantiza encontrar todo, por formatos desconocidos o errores de escritura, está en §9.2 de [The Secret Sharer](https://arxiv.org/abs/1802.08232), de Nicholas Carlini y otros. Solo enlace; contado con palabras propias. Quitar los datos personales al recibirlos, deduplicar sin creer que elimina la memorización y no depender solo de reglas de texto están en «Tier 1» de [LLM02:2026 Sensitive Information Disclosure](https://genai.owasp.org/llm2026/llm022026-sensitive-information-disclosure/), del OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. El caso y los números son inventados.
