# Solución: el filtro y la fila nueva

Hay muchos programas correctos. Compará qué se ve en cada caso, no los renglones. Las salidas son de la prueba automática del laboratorio, en Linux, con Chrome 158 y Firefox 161. No lo miramos en Safari, en Edge ni en un teléfono.

## 1. Leer las fuentes

1. `let`, `const` y `var`. Con `const`: intentarlo da un error.
2. `undefined`.
3. El nombre del evento, `"click"`, y la función que se va a llamar.
4. Cuando alguno de los dos campos está vacío. Evita que el formulario se envíe, para poder mostrar un mensaje.
5. Un nombre hecho solo de espacios o de números: el campo no está vacío.

## 2. El mismo programa en dos lenguajes

| Python | JavaScript | Qué cambió |
| --- | --- | --- |
| `macetas = [...]` | `const macetas = [...];` | `const` y el punto y coma |
| `def contar(lista, buscado):` | `function contar(lista, buscado) {` | `function` y una llave |
| `total = 0` | `let total = 0;` | `let`, porque va a cambiar |
| `for estado in lista:` | `for (const estado of lista) {` | `of`, paréntesis y llave |
| `if estado == buscado:` | `if (estado === buscado) {` | `===`, paréntesis y llave |
| `total = total + 1` | `total = total + 1;` | El punto y coma |
| `return total` | `return total;` | El punto y coma |
| `print("Secas: " + str(...))` | `console.log("Secas: " + ...);` | No hace falta `str` |

Los renglones sin pareja son las llaves que cierran. En Python, ese trabajo lo hace la sangría.

```text
Secas: 2
```

Eso muestra Python. JavaScript, con el original y con cada cambio, en Chrome:

```text
original: Secas: 2
cambio 1: Secas: 2
cambio 2: Secas: 0
cambio 3: Secas: 011
cambio 4: Uncaught TypeError: Assignment to constant variable.
```

1. **Nada cambia.** El `return` sigue después de la llave que cierra el `for`. En Python, con esa sangría quedaría adentro del bucle: volvería en la primera vuelta, con 0.
2. **`in` recorre las posiciones,** `"0"`, `"1"` y `"2"`. Ninguna es igual a `"seca"`. No hay error: hay un cero que parece un resultado. En Python, `in` es lo correcto.
3. **El `+` une.** `"0"` y 1 dan `"01"`, y otra vez, `"011"`. En Python, `"0" + 1` corta con un `TypeError`.
4. **Un solo `=` asigna.** Como `estado` es una `const`, JavaScript corta. Con `let` no habría error, y contaría las tres. En Python, `if estado = buscado:` no llega a correr: es un error de sintaxis. El mensaje cambia en cada navegador.

De los cuatro, los peligrosos son el 2 y el 3: terminan bien y dan un número equivocado.

## 3 y 4. El programa

`arreglos.js`, completo:

```js
// 1. Buscar en la página lo que vamos a usar.
const filtro = document.querySelector("#filtro");
const filas = document.querySelector("#filas");
const aviso = document.querySelector("#aviso");

// 2. Armar el texto del aviso.
function resumen(visibles, total) {
  if (visibles === 0) {
    return "Ningún arreglo coincide.";
  } else if (visibles === 1) {
    return "Se ve 1 de " + total + ".";
  } else {
    return "Se ven " + visibles + " de " + total + ".";
  }
}

// 3. Dejar a la vista solo las filas del estado elegido.
function filtrar() {
  const elegido = filtro.value;
  let visibles = 0;
  for (const fila of filas.rows) {
    const coincide = elegido === "" || fila.dataset.estado === elegido;
    fila.hidden = !coincide;
    if (coincide) {
      visibles = visibles + 1;
    }
  }
  aviso.textContent = resumen(visibles, filas.rows.length);
}

filtro.addEventListener("change", filtrar);
filtrar();

// 4. Agregar una fila desde el formulario.
const formulario = document.querySelector("#carga");
const titulo = document.querySelector("#titulo");
const sector = document.querySelector("#sector");

function celda(texto) {
  const td = document.createElement("td");
  td.textContent = texto;
  return td;
}

formulario.addEventListener("submit", function (evento) {
  evento.preventDefault();
  const fila = document.createElement("tr");
  fila.dataset.estado = "nuevo";
  fila.append(celda("sin guardar"), celda(titulo.value), celda(sector.value), celda("Nuevo"));
  filas.prepend(fila);
  formulario.reset();
  titulo.focus();
  filtrar();
});
```

`titulo.focus()` deja el cursor en el campo, para cargar otro sin usar el mouse. No se pedía.

El error de la consola al empezar es el primer hueco: JavaScript busca una variable que se llame `____` y no existe. Como el programa se corta ahí, tampoco llega a escuchar el filtro.

Lo que se vio al usar la página, en Chrome y en Firefox:

```text
recién abierta: Se ven 3 de 3.
En curso: 2 a la vista. Se ven 2 de 3.
Cerrados: 1 a la vista. Se ve 1 de 3.
Nuevos: 0 a la vista. Ningún arreglo coincide.
Todos: 3 a la vista. Se ven 3 de 3.
después de agregar: 4 a la vista. Se ven 4 de 4.
después de recargar: 3 a la vista. Se ven 3 de 3.
después de ir al formulario y volver por el enlace: 3 a la vista. Se ven 3 de 3.
```

- **Si con «Todos» no se ve nada,** falta el caso del `value=""`: ninguna fila tiene un estado vacío.
- **Si las filas no vuelven,** `hidden` se pone solo cuando hay que esconder. Hay que darle un valor en cada vuelta.
- **Las filas escondidas están en el inspector,** con el atributo `hidden`. Llegaron con la página.

**La carga rápida, antes de programarla.** El navegador sale hacia `/arreglos`, que nadie atiende, y muestra un error. Es su comportamiento por defecto.

**Con «Cerrados» elegido,** el arreglo nuevo se agrega y no se ve: el aviso pasa a decir «Se ve 1 de 5.». Es correcto, y puede confundir. También vale volver a «Todos» después de agregar, si cambian juntas las filas, el aviso y la opción elegida. Lo que está mal es que digan cosas distintas.

**Por qué `sin guardar`.** El número lo tiene que dar quien guarda los arreglos, porque es el único que los ve todos. Si dos personas cargan uno a la vez y cada página inventa el 4, hay dos arreglos con el mismo número. Además, un 4 haría creer que ya está guardado.

## 5. Un arreglo que se llama `<b>gotera</b>`

En Chrome y en Firefox:

```text
textContent, <b>gotera</b>: se ve <b>gotera</b>
textContent, Canilla <la del patio>: se ve Canilla <la del patio>
innerHTML, <b>gotera</b>: se ve gotera en negrita
innerHTML, Canilla <la del patio>: se ve Canilla
```

**Se elige `textContent`.** El título lo escribió una persona, y así se ve tal como lo escribió. Con `innerHTML`, el primero cambia de aspecto y al segundo le falta la mitad, sin ningún aviso. Y quien carga un arreglo estaría decidiendo qué elementos hay en la página de los demás.

«Timbre roto» no sirve para decidir: se ve igual de los dos modos.

**Por qué desaparece la fila.** El programa agregó la fila a la página que el navegador tenía en memoria. No cambió `arreglos.html` ni le avisó a nadie. Al recargar, el navegador vuelve a leer ese archivo, que sigue teniendo tres filas. Para que quede, tiene que viajar a un servidor que la guarde.

El verificador con este programa:

```text
bien  arreglos.js carga sin errores
bien  Todos: 3 a la vista
bien  Todos: el aviso dice «Se ven 3 de 3.»
bien  En curso: 2 a la vista
bien  En curso: el aviso dice «Se ven 2 de 3.»
bien  Cerrados: 1 a la vista
bien  Cerrados: el aviso dice «Se ve 1 de 3.»
bien  Nuevos, sin coincidencias: 0 a la vista
bien  Nuevos, sin coincidencias: el aviso dice «Ningún arreglo coincide.»
bien  Todos, otra vez: 3 a la vista
bien  Todos, otra vez: el aviso dice «Se ven 3 de 3.»
bien  al agregar, la página no se va
bien  al agregar uno hay 4 filas
bien  la fila de arriba tiene 4 celdas
bien  la fila de arriba es la nueva: sin guardar, título, sector, Nuevo
bien  el campo del título queda vacío
bien  Todos, con la fila nueva: 4 a la vista
bien  Todos, con la fila nueva: el aviso dice «Se ven 4 de 4.»
bien  Nuevos, con la fila nueva: 1 a la vista
bien  Nuevos, con la fila nueva: el aviso dice «Se ve 1 de 4.»
bien  al agregar con el filtro puesto, lo que se ve coincide con lo elegido: 1 a la vista
bien  al agregar con el filtro puesto, lo que se ve coincide con lo elegido: el aviso dice «Se ve 1 de 5.»
bien  con el título vacío no agrega nada
bien  el título «<b>gotera</b>» se ve tal como se escribió
bien  el título «Canilla <la del patio>» se ve tal como se escribió
bien  el título «Luz & timbre: 2 < 3» se ve tal como se escribió
bien  ningún error mientras se usaba la página

Todo bien.
```

Si dice `MIRÁ`, tu programa usa `innerHTML` en algún lado. No es una falla: con un texto fijo, escrito por vos, no hay problema. Fijate de dónde sale lo que recibe.

Que todo dé bien no demuestra que la página sea cómoda, ni que un servidor vaya a aceptar lo que se cargue.

## 6. Sin ayuda: los saludos de la radio

| Propuesta | Decisión | Motivo | Caso que lo muestra |
| --- | --- | --- | --- |
| A | Se acepta | El texto es fijo y lo escribió quien programa. Nadie de afuera decide nada | Se ve la frase en negrita, siempre igual |
| B | Se devuelve | El nombre y el saludo los dicen otras personas, y se leen como HTML | Con el saludo `Para Ana <la del kiosco>` se ve solo «Para Ana» |
| C | Se devuelve | Asignar `textContent` a la fila reemplaza todo lo que tenía adentro: las tres celdas desaparecen y queda un solo texto | «Ana» y «Feliz cumple» pasan a ser «AnaFeliz cumpleNuevo (leído)» |
| D | Se acepta | Cambia el texto de una celda y no toca lo demás | La celda dice «Leído» y las otras siguen |

**Cómo lograr lo que pedían.** B: crear la fila y las celdas, y poner cada dato con `textContent`. C: hacer lo de D, o agregar « (leído)» solo en una celda.

**La nota.** Es cierto qué propuesta usa cada cosa. Hay dos conclusiones que no se siguen:

- Que `innerHTML` alcance para devolver y `textContent` para aceptar. Lo que decide es quién escribió el texto y qué se pierde al ponerlo. En A no hay riesgo; en C hay un daño sin `innerHTML`.
- Que quien conduzca de noche vea los leídos. D cambia la página abierta en el estudio. En otra computadora no hay ni marcas ni saludos.

Si devolviste A porque preferís crear el `<strong>`, vale como gusto o como regla del equipo. Lo que no se sostiene es decir que ese texto es peligroso.

Si devolviste D porque la marca se pierde al recargar o no llega a la otra computadora, lo que viste es cierto. No distingue a D: pasa igual con las cuatro, porque la página no manda nada. D hace lo que dice, marcar uno como leído en la página abierta. Lo que falla es la promesa de la nota.

**Qué no se puede saber:** cómo elige el programa la fila o la celda en C y en D, si la página se recarga en algún momento del día, y si alguien necesita guardar los saludos. Eso último cambia todo: hoy, al cerrar la pestaña, se pierden.
