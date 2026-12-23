# La página responde

## El archivo y lo que se ve

Con el HTML que le llega, el navegador arma en memoria un árbol de elementos: la tabla, adentro las filas, adentro las celdas. Ese árbol se llama **DOM** (*Document Object Model*) y es lo que se ve en la pantalla.

JavaScript cambia el árbol. **No cambia el archivo** del que salió. Son dos cosas distintas, y de esa diferencia sale la idea más importante de la clase: lo que un programa cambia en la página vale en esa pestaña, mientras siga abierta. Al recargar, el navegador vuelve a leer el archivo y arma el árbol de nuevo.

Para que un cambio quede, alguien lo tiene que guardar. Eso lo hace un servidor, y todavía no hay uno.

## Un caso resuelto

Caso ficticio. Un comedor tiene la lista de lo que hay que comprar. Al marcar una casilla, se esconde lo que ya se compró.

```html
<label for="ocultar">Ocultar lo comprado</label>
<input id="ocultar" type="checkbox">
<ul id="compras">
  <li data-comprado="si">Harina</li>
  <li data-comprado="no">Aceite</li>
</ul>
<p id="quedan"></p>
```

`data-comprado` es un **atributo de datos**: uno que inventamos, con `data-` adelante, para que el programa sepa algo de ese elemento.

```js
const ocultar = document.querySelector("#ocultar");
const compras = document.querySelector("#compras");
const quedan = document.querySelector("#quedan");

function mostrar() {
  let pendientes = 0;
  for (const cosa of compras.children) {
    const comprada = cosa.dataset.comprado === "si";
    cosa.hidden = ocultar.checked && comprada;
    if (!comprada) {
      pendientes = pendientes + 1;
    }
  }
  quedan.textContent = "Falta comprar: " + pendientes;
}

ocultar.addEventListener("change", mostrar);
mostrar();
```

1. **`document.querySelector("#ocultar")`** busca en la página el elemento con ese `id`. El `#` es el mismo de CSS. Si no lo encuentra, da `null`, que es «nada».
2. **`compras.children`** son los elementos que tiene adentro. En una tabla, `.rows` da las filas, y en una fila, `.cells` da las celdas.
3. **`cosa.dataset.comprado`** lee el atributo `data-comprado`. Siempre da un string.
4. **`cosa.hidden`** esconde el elemento si vale `true`, verdadero, y lo muestra si vale `false`. Hay que ponerle un valor en cada vuelta, también a los que se muestran: si no, lo escondido queda escondido.
5. **`quedan.textContent`** es el texto del elemento. Asignarle otro reemplaza el que había.

## Escuchar

El programa no puede quedarse esperando. En lugar de eso le deja un encargo al navegador: «cuando pase esto, llamá a esta función». Lo que pasa es un **evento** (*event*).

```js
ocultar.addEventListener("change", mostrar);
```

- `"change"` es el nombre del evento: el valor cambió. Con un `<select>`, ocurre cuando alguien elige otra opción. Un clic en un botón es `"click"` y el envío de un formulario, `"submit"`.
- `mostrar` va **sin paréntesis**. Así se entrega la función, para que la llame el navegador. `mostrar()` la llama en ese momento, una sola vez, y le entrega al navegador lo que devolvió, que es nada.

Si el nombre del evento está mal escrito, no hay ningún error. El navegador se queda esperando algo que no pasa nunca, y la página no responde.

La última línea, `mostrar()`, sí lleva paréntesis: corre una vez al abrir, para que el aviso y la lista coincidan con la casilla desde el comienzo. Firefox, por ejemplo, puede recordar si una casilla estaba marcada antes de recargar.

## Esconder no es sacar

Un elemento con `hidden` no se dibuja, y sigue en la página. Con las herramientas del navegador, en «Inspector» o «Elementos», cualquiera lo lee. Para que la harina no moleste, alcanza. Para que alguien **no pueda ver** un dato, no: ese dato no tiene que llegar a su navegador.

## Para completar

Esta versión muestra solo las cosas del rubro elegido en un `<select>` con el `id` `rubro`. Cada `<li>` tiene su `data-rubro`. Antes de seguir, escribí qué va en cada hueco y qué se vería si faltara.

```js
for (const cosa of compras.children) {
  cosa.hidden = cosa.____.rubro !== rubro.____;
}
```

Después pensá: ¿qué se ve si alguien elige una opción «Todos», con `value=""`? ¿Qué habría que agregar?

> **Fuente:** los eventos, `addEventListener()` y por qué la función va sin llamarla, adaptado de [Introducción a los eventos](https://developer.mozilla.org/es/docs/Learn_web_development/Core/Scripting/Events); el árbol y `querySelector`, de [DOM scripting introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting), en inglés; `dataset`, de [Uso de atributos de datos](https://developer.mozilla.org/es/docs/Web/HTML/How_to/Use_data_attributes); `hidden`, de [su página](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden), en inglés; `change`, de [la suya](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/change_event), en inglés; que Firefox recuerde la casilla, de [`<input type="checkbox">`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/input/checkbox). Todas, de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, otro caso y ejemplos propios.
