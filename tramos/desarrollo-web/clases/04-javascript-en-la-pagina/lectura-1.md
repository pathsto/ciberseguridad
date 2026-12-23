# De Python a JavaScript

## Un programa que viaja con la página

Un servidor manda una página y el navegador la muestra. Hasta ahí, para ver otra cosa hay que pedir otra página. Con **JavaScript** eso cambia: junto con el HTML llega un programa, y lo corre el navegador, en la computadora o el teléfono de quien mira.

Se enlaza así, en el `<head>`:

```html
<script defer src="arreglos.js"></script>
```

- `src` dice qué archivo tiene el programa.
- `defer` lo hace esperar: corre cuando el navegador ya leyó toda la página. Sin `defer`, desde ahí arriba, el programa arranca antes de que existan la tabla y los botones, los busca y no encuentra nada.

Ya sabés programar en Python. Casi todo sirve; cambian la forma de escribirlo y algunas trampas.

## El mismo programa, dos veces

Cuenta cuántos libros de una lista están prestados. Los datos son inventados.

```python
libros = ["prestado", "en estante", "prestado"]


def contar(lista, buscado):
    total = 0
    for estado in lista:
        if estado == buscado:
            total = total + 1
    return total


print("Prestados: " + str(contar(libros, "prestado")))
```

```js
const libros = ["prestado", "en estante", "prestado"];

function contar(lista, buscado) {
  let total = 0;
  for (const estado of lista) {
    if (estado === buscado) {
      total = total + 1;
    }
  }
  return total;
}

console.log("Prestados: " + contar(libros, "prestado"));
```

Los dos muestran `Prestados: 2`. Miralos renglón por renglón:

1. **`const` y `let`** crean una variable. A una `const` no se le puede asignar otro valor; a una `let`, sí. Vas a ver también `var`, más vieja: MDN no la recomienda en código nuevo.
2. **Las llaves** dicen qué está adentro de qué. En Python lo dice la sangría. En JavaScript la sangría es para quien lee: si no coincide con las llaves, mandan las llaves.
3. **`for (const estado of lista)`** recorre los valores. Existe también `for...in`, y no es el `in` de Python: en un array recorre las posiciones, `"0"`, `"1"`, `"2"`.
4. **`===`** compara. `==` también existe, pero antes de comparar puede convertir los valores: `3 == "3"` es verdadero y `3 === "3"`, falso. En esta clase usamos siempre `===`.
5. **`console.log`** muestra un valor en la **consola**, un panel del navegador. Los errores del programa también salen ahí, no en la página.
6. Los renglones terminan con punto y coma. Un comentario empieza con `//`.
7. En MDN vas a ver también `(e) => { … }`: es otra forma de escribir `function (e) { … }`. Acá usamos la segunda.

`else if` se escribe con las dos palabras. `and`, `or` y `not` son `&&`, `||` y `!`.

Si seguís con MDN en español, una advertencia: ahí «arreglo» quiere decir array, una lista. En esta aplicación, un arreglo es una reparación que alguien pidió. Acá decimos «array» para lo primero.

## La trampa del `+`

En Python, `"Prestados: " + 2` da error: hay que escribir `str(2)`. En JavaScript funciona, porque el `+` convierte el número en string y los une. Es cómodo para armar un aviso. Molesta cuando esperabas sumar:

```js
"2" + 1; // "21"
```

No hay ningún error: hay un resultado que nadie quería. Pasa seguido, porque **lo que alguien escribe en un campo llega siempre como string**, aunque parezca un número. `Number("2") + 1` da 3.

## Abrir la consola

Con la página abierta, apretá `F12` y elegí la pestaña «Consola» o «Console». En una Mac, si `F12` hace otra cosa, usá el menú contextual, «Inspeccionar», y después la pestaña. En Safari hay que activar antes las funciones para desarrolladores web, en Ajustes, «Avanzado».

Si un error corta el programa, el renglón rojo dice qué pasó, en qué archivo y en qué línea. Es el primer lugar para mirar cuando algo no responde. Una consola vacía, en cambio, dice solo que ningún error quedó a la vista.

> **Fuente:** variables, bucles, comparación, el `+` y funciones, de [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview), en inglés, y de su edición en español, más vieja, [Una reintroducción a JavaScript](https://developer.mozilla.org/es/docs/Web/JavaScript/Guide/Language_overview); `defer`, de [`<script>`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/script); la consola, de [¿Cuáles son las herramientas de desarrollo del navegador?](https://developer.mozilla.org/es/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools). Todas, de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen, comparación con Python y ejemplos propios.
