# Lo que alguien escribió es texto

## Quedarse en la página

Un formulario, al enviarse, hace algo sin que nadie lo programe: manda los datos a la dirección de su `action` y el navegador pasa a la página que le contesten. Es su **comportamiento por defecto**. Para agregar algo a la página abierta hay que frenarlo:

```js
formulario.addEventListener("submit", function (evento) {
  evento.preventDefault();
  // Acá, lo que haya que hacer.
});
```

Cuando el navegador llama a la función, le pasa un objeto que describe lo que pasó. Acá se llama `evento`. Su `preventDefault()` cancela lo que el navegador iba a hacer.

Conviene escuchar el `submit` del formulario, no el `click` del botón. El navegador primero comprueba los `required`: si falta algo, avisa y el `submit` no ocurre.

## Crear un elemento

Sigue el comedor. En la página hay un formulario con el `id` `agregar` y, adentro, un campo con el `id` `cosa`. Así se suma algo a la lista:

```js
const agregar = document.querySelector("#agregar");
const campo = document.querySelector("#cosa");

agregar.addEventListener("submit", function (evento) {
  evento.preventDefault();
  const nueva = document.createElement("li");
  nueva.dataset.comprado = "no";
  nueva.textContent = campo.value;
  compras.append(nueva);
  agregar.reset();
  mostrar();
});
```

1. **`document.createElement("li")`** crea un elemento, que todavía no está en ningún lado.
2. **`campo.value`** es lo que la persona escribió o eligió.
3. **`compras.append(nueva)`** lo pone al final de la lista; `prepend` lo pone al principio. `append` acepta varios elementos juntos, separados por comas.
4. **`agregar.reset()`** deja el formulario como estaba al abrir la página.
5. **`mostrar()`** se llama otra vez, porque ahora hay algo más para contar y quizá para esconder.

## `textContent` o `innerHTML`

Hay dos formas de poner contenido en un elemento, y se parecen mucho:

- **`textContent`** pone texto. Los signos `<` y `>` son dos letras más.
- **`innerHTML`** toma el string **como HTML**: el navegador lo lee, arma los elementos que encuentre y los pone en la página.

Con «Aceite» dan lo mismo. Por eso una prueba con «Aceite» no sirve para elegir entre las dos. Con `Aceite <sin sal>`, `textContent` muestra `Aceite <sin sal>`. `innerHTML` muestra «Aceite»: el navegador creyó que `<sin sal>` era un tag, no lo conocía y no dibujó nada.

Perder un pedazo de texto ya es un error. Hay algo peor: quien escribe en ese campo pasa a decidir **qué elementos hay en tu página**, y con HTML también se puede meter código, que correría en el navegador de quien la mira. Ese problema tiene nombre, *cross-site scripting* o XSS, y MDN avisa que `innerHTML` es una puerta frecuente. Se estudia a fondo en Seguridad web. Acá alcanza con no abrirla:

**Lo que escribió otra persona se pone con `textContent`.** También si viene de un archivo o de una base: lo que cuenta es quién lo escribió, no por dónde llegó.

`textContent` no revisa ni limpia el texto. Lo muestra entero, como texto. Por eso no hace falta borrar los signos, y borrarlos sería cambiar lo que la persona dijo.

¿Y si una parte tiene que ir en negrita? Se crea ese elemento, `document.createElement("strong")`, y se le pone su `textContent`. La forma la decide tu programa; el texto, quien lo escribió.

## La página ayuda, no decide

`required` y tu programa corren en el navegador de otra persona, que puede cambiarlos o mandar datos sin usar la página. Sirven para responder rápido y avisar un olvido. Cuando haya un servidor, va a tener que revisar todo de nuevo.

## Decidí vos

Vas a agregar filas a la tabla de arreglos. Antes del chequeo, pensá: el arreglo nuevo, ¿qué número tiene que mostrar en la columna «N.º»? ¿Quién lo sabe?

## Para llevarte

- JavaScript cambia la página abierta, no el archivo. Lo que nadie guardó se pierde al recargar.
- Se le entrega al navegador una función, sin paréntesis, para que la llame cuando pase algo.
- Lo que escribió una persona va con `textContent`.
- Esconder algo no lo saca de la página, y revisar un dato en la página no reemplaza revisarlo en el servidor.

> **Fuente:** el ejemplo del formulario y `preventDefault()`, adaptado de «Evitar el comportamiento por defecto» en [Introducción a los eventos](https://developer.mozilla.org/es/docs/Learn_web_development/Core/Scripting/Events); cuándo ocurre el envío, de [`submit`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/submit_event), en inglés; crear y ubicar elementos, de [DOM scripting introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting), en inglés; `textContent` frente a `innerHTML`, de [`textContent`](https://developer.mozilla.org/es/docs/Web/API/Node/textContent) y de «Consideración de seguridad» en [`innerHTML`](https://developer.mozilla.org/es/docs/Web/API/Element/innerHTML). Todas, de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, otro caso y ejemplos propios.
