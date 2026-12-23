# Solución: la explicación del cambio

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. `filtrar()` esconde y muestra las filas que hay; no trae ninguna.** Al recargar, el navegador arma la página desde `arreglos.html`, que tiene tres filas. Después corre `filtrar()`, y encuentra esas tres. **Evidencia:** en la parte 5, después de recargar, el aviso dice «Se ven 3 de 3.». **Prueba mínima:** agregar un arreglo, recargar con «Todos» y contar las filas. Tienen que ser tres. **Qué hacía falta para darse cuenta:** separar que un programa corra otra vez de que recuerde lo que había hecho.

**5. `textContent` no saca nada.** Pone el texto entero, y los signos se ven. Quien los hace desaparecer es `innerHTML`, porque los lee como un tag. La frase acierta en que se ve bien y explica al revés por qué. **Evidencia:** en la celda se lee `<b>gotera</b>`, con los cuatro signos. **Prueba mínima:** agregar `2 < 3` y mirar la celda. Si `textContent` sacara signos, se vería `2 3`. **Qué hacía falta:** mirar qué muestra la celda, letra por letra.

**8. Esa prueba no distingue.** Sin signos, los dos modos muestran lo mismo siempre. Que cinco casos den igual no dice nada sobre los que no se probaron, y son los que importan. **Evidencia:** con `Canilla <la del patio>`, `innerHTML` muestra «Canilla» y `textContent`, el título entero. **Prueba mínima:** ese título, de los dos modos. **Qué hacía falta:** preguntarse, antes de probar, en qué caso las dos opciones darían distinto.

## Las correctas que se les parecen

- **1** es correcta: `hidden` esconde, no saca.
- **2** es correcta. Hay dos filas en curso y una cerrada. Un aviso que dice que no hay nada es una respuesta, no un error.
- **4** es correcta. Habla de lo mismo que la 3, que nada quedó guardado, y saca la conclusión que corresponde.
- **6** es correcta. El navegador acepta cualquier nombre y espera un evento que no llega. Por eso una consola vacía no alcanza.
- **7** es correcta. Sin esa llamada, el navegador sale hacia `/arreglos`.
- **9** es correcta en sus dos partes. El `required` actúa en el navegador de quien carga, y a un servidor le pueden llegar datos que no pasaron por esta página.
