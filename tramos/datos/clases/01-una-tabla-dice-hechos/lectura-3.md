# Lo que los datos no pueden probar

## Una clave que no falla y está mal

Volvamos a los cuatro puntajes del concurso ficticio y probemos (jurado, puntaje): «Inés, 8», «Omar, 8», «Inés, 6», «Omar, 9». Ninguna combinación se repite. Con estos datos, no la podemos descartar.

Ahora leela como una regla: «un jurado no puede poner dos veces el mismo puntaje». Nadie decidió eso. Al día siguiente Inés prueba el frasco 30 y le pone un 8:

```text
Runtime error near line 12: UNIQUE constraint failed: puntajes.jurado, puntajes.puntaje (19)
14|Inés|8
14|Omar|8
21|Inés|6
21|Omar|9
filas que entraron|4
```

La base rechazó un puntaje verdadero. La clave no se rompió al día siguiente: **ya estaba mal**, y las cuatro primeras filas no alcanzaban para mostrarlo.

Una clave habla de todas las filas que la tabla va a tener, también de las que todavía no existen. Dos filas que coinciden la descartan para siempre. Mil que no coinciden solo dicen que hasta ahora no pasó.

## Quién decide, entonces

Decide una **regla** de quienes usan los datos. En el concurso, la regla escrita es: «cada jurado puntúa cada frasco una sola vez». Esa regla respalda (frasco, jurado): si aparecen dos filas con «14, Inés», una sobra o está mal.

Con cada clave que no pudiste descartar, hacé tres preguntas:

1. **¿Qué regla dice?** Escribila como una oración: «no puede haber dos ___ con el mismo ___».
2. **¿Quién la sostiene?** Un reglamento, una persona responsable, un talonario numerado. Si nadie la conoce, preguntá.
3. **¿Qué caso permitido la rompería?** Buscá un hecho que pueda pasar y que la clave rechazaría. Si existe, la clave no sirve.

## Ni de menos ni de más

Si una columna de más parece más segura, probá (frasco, jurado, puntaje). Tampoco se repite: si dos filas difieren en frasco o en jurado, también difieren en las tres. Pero mirá qué pasa cuando alguien carga «14, Inés, 5»:

```text
14|Inés|8
14|Omar|8
21|Inés|6
21|Omar|9
14|Inés|5
filas que entraron|5
```

Entró. Ahora la tabla dice que Inés le puso 8 y también 5 al mismo frasco, y la regla no lo permite. **Agregar columnas a una clave la vuelve más tolerante, no más estricta.** Con (frasco, jurado) la base habría rechazado esa fila.

Una clave corta de más rechaza hechos verdaderos. Una larga de más deja entrar lo que la regla prohíbe. Se busca la que tiene las columnas que nombra la regla, y ninguna otra.

## Un número inventado para identificar

Muchas tablas agregan un número: el de recibo, el de pedido, el de legajo. Sirve como clave si alguien asegura que no se repite. Conviene preguntarlo: hay talonarios que vuelven a empezar cada año.

Ese número también tiene un límite. Un programa manda un pedido, se corta la conexión y lo manda de nuevo. Si al segundo intento le da **otro** número, para la base son dos pedidos distintos y acepta los dos. La clave evita que se repita el número, no que se repita el hecho. Vale igual si quien reintenta es una persona, un script o un agente.

## Para llevarte

- Una fila afirma un hecho. Si no podés leerla como una oración, no sabés qué guarda la tabla.
- Dos filas iguales en todas las columnas de la clave la descartan. Que no aparezcan no la prueba.
- Una clave necesita una regla que la respalde, y alguien que sostenga esa regla.
- Una fila rechazada puede ser verdadera. Contá cuántas entraron y, si faltan, revisá la clave antes que la fila.

> **Fuente:** que una clave depende de un supuesto sobre la organización y no lleva columnas de más, adaptado del [capítulo 8](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.08%3A_The_Entity_Relationship_Data_Model), «Candidate key», y que las reglas salen de quienes usan los datos, del [capítulo 9](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.09%3A_Integrity_Rules_and_Constraints), «Business Rules», de Database Design, 2.ª edición: el 8, de Adrienne Watt; el 9, de Adrienne Watt y Nelson Eng. En inglés, con licencia CC BY (la página no dice la versión). Cambios: traducción, recorte y ejemplos propios. Las salidas son reales, de SQLite 3.51.0.
