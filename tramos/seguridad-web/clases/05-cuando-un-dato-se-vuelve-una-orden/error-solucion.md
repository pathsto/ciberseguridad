# Solución: las notas para la próxima función

Las equivocadas son la **2**, la **4** y la **9**.

## Las tres equivocadas

**2. Guardar bien no dice nada de cómo se usa después.** El `?` del `INSERT` hizo que el texto entrara tal cual. La orden se armaba en otra función, `aplicar_filtro`, que lo leía de la base y lo pegaba. **Evidencia:** en la parte 2, con ese mismo `INSERT`, el filtro `x' OR titulo LIKE '` trajo cinco filas, y Ana tiene tres. **Prueba mínima:** guardar ese filtro con la versión sin arreglar y aplicarlo. **Qué hacía falta para darse cuenta:** buscar dónde se arma la orden, no dónde entra el dato.

**4. Un parámetro es un valor, no una columna.** Con `AND ? < ?`, la base compara el texto `costo` con el valor, sin mirar la columna. El resultado es el mismo para todas las filas. **Evidencia:** la lectura 2 muestra lo mismo con `ORDER BY ?`. **Prueba mínima:** pedir las de costo menor que 10000. Con la lista de campos vuelve la 5; con el campo como parámetro no vuelve ninguna. **Qué hacía falta:** preguntarse si esa parte es un dato o es parte de la orden. No abre una inyección: rompe el filtro sin dar un error.

**9. Sin shell queda otro lector.** El programa de etiquetas también interpreta sus argumentos, y uno que empieza con guiones puede ser una opción. **Evidencia:** el paso intermedio de la parte 4, con la lista y sin `--`, donde una de las dos pruebas seguía fallando. **Prueba mínima:** sacar el `--` e imprimir `--copias=99`: salen 99 etiquetas sin título. **Qué hacía falta:** contar los lectores. La lista saca al shell, y el `--` le habla al programa.

## Las correctas que se les parecen

- **1** habla de algo pegado y está bien, porque lo pegado es propio. La 4 quiere sacar una lista de ese mismo tipo.
- **3** parte de los mismos filtros que la 2. La diferencia es cuándo: antes del arreglo cambiaban la consulta y ahora no.
- **5** es correcta: una prueba que pasa antes y después no nota la diferencia.
- **6** es correcta. El segundo no se rechaza ni se limpia. Se busca, y no está.
- **7** describe lo que la 9 niega. Las dos hablan de la lista sin `--`.
- **8** es correcta. En la lista, el título llega entero, y al programa de etiquetas una comilla no le dice nada.
