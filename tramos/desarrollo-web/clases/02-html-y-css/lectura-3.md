# El aspecto, y lo que un programa no ve

## Una hoja de estilos

El navegador trae estilos propios: por eso un `<h1>` sale grande aunque nadie lo pida. Una **hoja de estilos** los cambia. Es otro archivo, con reglas como esta:

```css
label {
  display: block;
  font-weight: bold;
}
```

- `label` es el **selector**: dice a qué elementos se aplica.
- Entre llaves van las declaraciones: una **propiedad**, dos puntos, un **valor** y punto y coma. `display: block` pone a la etiqueta en su propio renglón. `padding: 0.5rem` deja aire adentro de una caja y `border-bottom: 1px solid #767676` le dibuja una línea abajo: sirven, por ejemplo, para las celdas de una tabla.

Para elegir solo algunos elementos se les agrega un atributo `class` en el HTML, `<td class="arreglo">`, y en CSS se lo nombra con un punto: `.arreglo`. La clase no cambia qué es la celda. Es un nombre para encontrarla.

Las medidas de esta clase son dos. `px` es un píxel. `rem` es el tamaño de letra de base de la página: si alguien lo agranda en su navegador, todo lo medido en `rem` crece con él.

## Que se vea dónde está el foco

```css
:focus-visible {
  outline: 3px solid #b3261e;
  outline-offset: 2px;
}
```

`:focus-visible` elige el elemento que tiene el foco cuando hace falta mostrarlo, por ejemplo al llegar con `Tab`. `outline` es una línea por fuera del borde.

Es común ver `outline: none`, porque a alguien le pareció feo. Si no se pone otra marca en su lugar, quien usa el teclado deja de saber dónde está.

## Que entre en 320 píxeles

320 píxeles es un ancho chico, de teléfono. También es lo que queda en una ventana de 1280 si se agranda la página al 400 %. Si el contenido es más ancho que la pantalla, hay que desplazarse de costado para leer cada renglón. Tres cosas ayudan:

1. **El `viewport`.** Sin `<meta name="viewport" content="width=device-width">`, un teléfono puede armar la página como si midiera 980 píxeles y mostrarla achicada.
2. **No fijar anchos.** `width: 640px` no entra en 320. `max-width: 40rem` pone un tope y deja que se angoste.
3. **Las palabras sin espacios.** Un código largo no tiene dónde cortarse y empuja a la tabla. `overflow-wrap: anywhere` permite cortarlo en cualquier letra.

Una **consulta de medios** (*media query*) aplica reglas solo si se cumple una condición:

```css
@media (width >= 40rem) {
  th, td {
    padding: 0.5rem 1rem;
  }
}
```

Lo de adentro vale desde 40rem de ancho, 640 píxeles con la letra de tamaño común. Conviene escribir primero lo que sirve para la pantalla angosta y agregar acá lo que necesita lugar.

## El color solo no alcanza

Pintar de gris los arreglos cerrados ayuda a quien distingue ese gris. Si es la única señal, los demás no se enteran, y sin la hoja de estilos nadie. El estado va escrito: «Cerrado». El color acompaña.

## Lo que un programa puede contar

En Python, el módulo `html.parser` recorre un HTML y avisa cada vez que encuentra un tag. Con eso se hace un programa que cuenta campos y busca el `for` de cada uno. Es rápido, no se cansa y se puede correr después de cada cambio.

Ve lo que está **escrito**. No abre la página, no aprieta `Tab` y no sabe castellano. Si un `alt`, el texto que reemplaza a una imagen, dice «foto1», hay un `alt`. Decir si describe la imagen necesita a alguien que la mire.

Por eso «0 fallas» quiere decir «ninguna de las que sé contar». Las pruebas a mano buscan las otras.

## Decidí vos

Tu programa dice que ningún campo quedó sin etiqueta. Antes del chequeo, pensá qué error podría haber igual entre las etiquetas y los campos, y cuál de estas pruebas lo mostraría: sacar los estilos, recorrer con `Tab`, tocar cada etiqueta o angostar a 320.

## Para llevarte

- El elemento se elige por lo que la cosa es. El aspecto se cambia después, en la hoja de estilos.
- Una etiqueta nombra a su campo si `for` e `id` coinciden, no si están cerca.
- Si con `Tab` no se llega, o no se ve adónde se llegó, para alguien esa página no anda.
- Un programa encuentra lo que se puede contar. Lo demás se prueba usando la página.

> **Fuente:** consultas de medios y `viewport`, adaptado de [Diseño web adaptable](https://developer.mozilla.org/es/docs/Learn_web_development/Core/CSS_layout/Responsive_Design); el foco a la vista, de [`:focus-visible`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:focus-visible), en inglés; las palabras largas, de [`overflow-wrap`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-wrap), en inglés. Las tres, de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, otro caso y ejemplos propios. Los 320 píxeles y el 400 %, de [Understanding Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), y no depender del color, de [Understanding Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), en inglés, del W3C; solo se enlazan. Qué hace `html.parser`, de su [documentación](https://docs.python.org/3/library/html.parser.html), en inglés, de Python Software Foundation; solo se enlaza.
