# Un campo tiene nombre y el teclado llega

## Un campo con su etiqueta

La segunda página carga un arreglo nuevo. Este es el primer campo:

```html
<label for="titulo">Qué hay que arreglar</label>
<input id="titulo" name="titulo" type="text" required>
```

Hay tres nombres que parecen lo mismo y hacen cosas distintas:

- **`id="titulo"`** identifica a ese elemento en la página. No se puede repetir.
- **`for="titulo"`** une la etiqueta con el elemento que tiene ese `id`. Los dos valores tienen que ser iguales, letra por letra.
- **`name="titulo"`** es el nombre con el que ese dato viaja al servidor. Un campo sin `name` no se envía.

La unión de `for` con `id` da dos cosas. Al tocar el texto de la etiqueta se activa el campo, así que hay más lugar donde tocar. Y un lector de pantalla dice el nombre del campo cuando se llega a él.

Que un texto esté **al lado** de un campo no los une. Se ve bien y no pasa ninguna de las dos cosas.

`placeholder="Qué hay que arreglar"` tampoco es una etiqueta. Es una ayuda gris que desaparece al escribir: a mitad del formulario ya no se sabe qué pedía cada campo.

También se puede poner el campo **adentro** de la etiqueta, sin `for`. Es válido. MDN recomienda usar `for`, porque no todos los programas de asistencia entienden la otra forma. En esta clase usamos `for`.

## El formulario completo

```html
<form method="post" action="/arreglos">
  <!-- Acá van los campos. -->
  <button type="submit">Guardar</button>
</form>
```

- `<form>` agrupa los campos. `method` y `action` dicen con qué método HTTP y a qué dirección se envían. Todavía no hay un servidor que los reciba: en esta clase, el botón no guarda nada.
- `<select>` ofrece una lista para elegir, con un `<option>` por opción. `<textarea>` es un texto de varias líneas y se cierra con `</textarea>`.
- `required` hace que el navegador avise si el campo quedó vacío. Es una ayuda para quien completa el formulario, no un control: a un servidor también le pueden llegar datos que no pasaron por esta página.

## Usar la página sin mouse

Hay quien no puede usar un mouse, y hay quien lo tiene roto o prefiere no usarlo. Con el teclado:

- `Tab` pasa al siguiente elemento que se puede usar y `Shift` + `Tab`, al anterior.
- `Enter` abre un enlace. `Enter` o la barra espaciadora activan un botón.
- Con las flechas se elige en un `<select>`.

El elemento que va a recibir lo que escribas tiene el **foco** (*focus*). El navegador lo marca, casi siempre con un borde.

Los enlaces con `href`, los campos y los `<button>` reciben el foco solos, en el orden en que están escritos en el HTML. Un `<div>` no lo recibe. Por eso este botón se ve perfecto y con el teclado no existe:

```html
<div class="boton">Guardar</div>
```

En una Mac, un ajuste puede hacer que `Tab` se saltee los enlaces o los botones. En Safari, probá con `Option` + `Tab`. Eso es del navegador, no de tu página.

## Para completar: el sector

Este campo ofrece una lista de sectores. Copialo y completá los cuatro huecos, `____`, antes de seguir. Lo vas a usar en la práctica.

```html
<label ____="sector">Sector</label>
<select ____="sector" ____="sector">
  <option>Patio</option>
  <option>Escalera</option>
</____>
```

Para cada hueco anotá qué dejaría de andar si faltara.

> **Fuente:** qué se gana al unir la etiqueta y las dos formas de hacerlo, de «Usage notes» en [`<label>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label), en inglés; `name`, `method` y `action`, de [Mi primer formulario HTML](https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Forms/Your_first_form); el orden del foco y qué elementos lo reciben, de [Teclado (Keyboard)](https://developer.mozilla.org/es/docs/Web/Accessibility/Guides/Understanding_WCAG/Keyboard). Las tres, de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, otro caso y ejemplos propios. El ajuste de `Tab` en Mac, de los [atajos de Safari](https://support.apple.com/guide/safari/keyboard-shortcuts-and-gestures-cpsh003/mac), de Apple; solo se enlaza.
