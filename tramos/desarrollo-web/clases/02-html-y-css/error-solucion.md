# Solución: las notas para la próxima página

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. El programa comprueba que haya un `for`, no que sea el correcto.** Mira si el `id` de cada campo está en alguna etiqueta. **Evidencia:** `taller.html` da «0 sin etiqueta» y, al tocar «Nombre», se activa el campo del correo. **Prueba mínima:** en `nuevo.html`, cruzar los `for` de `titulo` y `detalle`. El programa tiene que decir lo mismo que antes, y la primera etiqueta tiene que activar el campo de abajo. **Qué hacía falta para darse cuenta:** preguntarse qué cuenta el programa, no qué nombre tiene el resultado.

**6. Sin el `viewport`, el teléfono puede no usar 320.** Arma la página en un ancho de computadora, muchas veces 980 píxeles, y la muestra achicada. La ventana de la computadora no hace eso, y por eso la prueba sale bien ahí. **Evidencia:** «La etiqueta meta viewport», en MDN, y la medición de abajo. **Prueba mínima:** sacar ese renglón, abrir las herramientas de desarrollo en modo teléfono con 320 de ancho y recargar. Se espera la página entera y diminuta: entra, y no se puede leer sin agrandarla. **Qué hacía falta:** notar que se probó en un aparato y se afirmó algo de otro.

Medido en Chrome, en modo teléfono de 320 píxeles:

```text
arreglos.html con el viewport: se arma con 320 píxeles de ancho
arreglos.html sin el viewport: se arma con 980 píxeles de ancho
```

**7. La prueba pide dos cosas: llegar y ver adónde se llegó.** La nota tiene razón en la primera y se saltea la segunda. **Evidencia:** la parte 4 pide que «se vea dónde está el foco», y en `taller.html` se llega a los campos sin ninguna marca alrededor. **Prueba mínima:** agregar esa regla al final de `estilos.css`, sacar la de `:focus-visible` y recorrer `nuevo.html` con `Tab`: al llegar al botón no se ve ningún cambio. **Qué hacía falta:** releer la prueba completa. Sacar `outline` puede estar bien si otra marca lo reemplaza; esta regla no pone ninguna.

## Las correctas que se les parecen

- **1** es correcta. Sin la hoja quedan los estilos propios del navegador, que dependen de qué es cada elemento.
- **3** también habla de lo que el programa cuenta, y describe bien un límite: es el campo `turno` de `prueba.html`.
- **4** habla del mismo recorrido que la 7, y solo de llegar. En una Mac, un ajuste puede hacer que `Tab` se saltee los botones; el `<div>` no lo recibe con ningún ajuste de esos.
- **5** es correcta. La clase es un nombre para la hoja de estilos: un `<td>` sigue siendo un `<td>`.
- **8** es correcta: el color acompaña a la palabra. Sin la columna, no lo sería.
- **9** es correcta. `required` actúa en el navegador, y a un servidor le pueden llegar datos que no pasaron por esa página.
