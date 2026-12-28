Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** andá directo a la parte 4: es la única que cuenta.
-->

## 1. Los pedidos

**a. La primera vez.** Son cinco archivos:

| Se pide | Quién lo nombra |
| --- | --- |
| `visitas.html` | la dirección que abrió la persona |
| `organo.css`, `visitas.js` y `tubos.jpg` | `visitas.html` |
| `papel.png` | `organo.css`, en `url("papel.png")` |

`historia.html` está nombrado y no se pide: es un enlace, y nadie lo siguió. `/reservas` tampoco se pide hasta que alguien envía el formulario. Si sumaste `favicon.ico`, también está bien: el navegador puede pedirlo solo.

**b. Los dos 404.** Sin `papel.png` falta el dibujo del fondo. Sin `favicon.ico`, el dibujo de la pestaña. Todo lo demás anda: cada pedido tiene su propia respuesta.

**c. No: la segunda vez también se usaron los estilos.** Lo muestra `10:05:41 "GET /papel.png" 404`. Solo `organo.css` nombra ese archivo, así que el navegador lo leyó. Usó la copia que tenía guardada, sin preguntar, y por eso no hay pedido. «No está en el registro» no alcanza para contestar, ni para un lado ni para el otro.

**d. Las dos reservas.** El formulario usa `get`, así que los datos quedan en la dirección. Recargar repite ese `GET`, y el servidor guarda otra vez.

- En el formulario: `<form method="post" action="/reservas">`.
- En el servidor: guardar solo cuando llega un `POST`. Un `GET` a `/reservas` no guarda nada. Sin esto, la dirección vieja, guardada en el historial o en un enlace, sigue creando reservas.
- **No es imposible.** `POST` no promete nada sobre repetir: si el mismo envío llega dos veces, el servidor puede guardar dos. Pasa, por ejemplo, al recargar lo que contestó un `POST`: el navegador suele preguntar antes y, si se acepta, lo manda otra vez. Cómo evitar ese caso se ve en la clase 7.

**El objetivo 1 queda en «logrado»** con los cinco archivos y quién los nombra, los dos 404, la línea de `papel.png`, los dos cambios y el «no» del final. No alcanza con cambiar solo el formulario.

## 2. La página

| | Cómo queda | Qué prueba lo muestra |
| --- | --- | --- |
| 1 | `<h1>Visitas al órgano de tubos</h1>` | Sin la hoja de estilos, el título es un renglón más |
| 2 | `alt="El frente del órgano: once tubos de metal, con los más altos en el medio"` | Leer el `alt` sin ver la foto: «foto1» no dice nada |
| 3 | `<td class="completa">Completa</td>` y `<td class="libre">Hay lugar</td>`, en las cinco filas | Sin la hoja de estilos, la columna «Lugares» queda vacía |
| 4 | `<label for="celular">Celular</label>` | Tocar «Celular»: se activa el campo «Nombre» |
| 5 | `<input id="celular" name="celular" type="text">` | Enviar y mirar qué llega: en el registro no está el celular |
| 6 | `<button type="button" id="vaciar">Vaciar la lista</button>` | Con `Tab` no se llega a «Vaciar la lista» |
| 7 | Sacar `outline: none`, o poner una marca que se vea: `:focus-visible { outline: 3px solid #b3261e; }` | Recorrer con `Tab`: no se ve dónde está el foco |
| 8 | `main { max-width: 40rem; }`, o sacar el ancho | Angostar la ventana a 320: hay que desplazarse de costado |

**También valen** otras palabras en el `alt` y en los lugares, un ícono con texto, `<button>` sin `type` y dejar las clases de color. El color puede quedarse si acompaña al texto.

**Parecen bien y no alcanzan:**

- Agregarle `tabindex="0"` al `<div>`. Recibe el foco, pero ni `Enter` ni la barra lo activan.
- Agregar una consulta de medios y dejar `width: 640px` también para la pantalla angosta.
- Cambiar los colores por otros. Sin la hoja de estilos, la columna sigue vacía.
- Poner un `placeholder` en el celular y dejar mal el `for`.

**El objetivo 2 queda en «logrado»** con las ocho cosas, cada una con su línea y una prueba que la muestre. Puede ser otra prueba, si de verdad se nota ahí.

## 3. El programa

**a. Se ven las cinco filas y el aviso dice «Visitas: 5».** `filtrar()`, con paréntesis, corrió una vez al abrir y no quedó nada para escuchar.

**b. No se ve ninguna fila, y el aviso dice «Visitas: 2».** «Jueves» escondió los sábados. «Sábado» escondió los jueves, y nadie volvió a mostrar los sábados. La cuenta suma los que coinciden, estén a la vista o no.

**c. Se lee «Coro : 3» y «Ana: 2», y el total dice «Personas: 032».** `innerHTML` tomó `<norte>` como un tag y no lo dibujó. El total arrancó en el número 0, y `0 + "3"` da `"03"`. Después, `"03" + "2"` da `"032"`.

**d. Los cinco arreglos:**

| Cómo queda | Qué caso lo muestra |
| --- | --- |
| `dia.addEventListener("change", filtrar);` y, en otro renglón, `filtrar();` | Elegir «Jueves»: no cambia nada |
| `fila.hidden = false;` al comienzo del `else` | Elegir «Jueves» y después «Sábado» |
| `function (evento) {` y, adentro, `evento.preventDefault();` | Tocar «Sumar»: la página se recarga y la lista se pierde |
| `item.textContent = quien.value + ": " + personas.value;` | Sumar `Coro <norte>` |
| `sumadas = sumadas + Number(personas.value);` | Sumar 3 y después 2 |

El primero son dos renglones. Sin `filtrar();`, el aviso queda vacío al abrir la página, y tiene que decir cuántas visitas se ven.

Con todo arreglado, en **b** se ven los dos sábados y el aviso dice «Visitas: 2». En **c** se lee «Coro <norte>: 3» y «Ana: 2», y el total dice «Personas: 5».

**También valen** `fila.hidden = dia.value !== "" && fila.dataset.dia !== dia.value;`, mostrar todas las filas antes de filtrar o contar las que quedaron a la vista. **No vale** borrar los signos `<` y `>`: la página promete mostrar lo que se escribió. Recargar pierde la lista también con todo arreglado, y eso no es un error: está dicho en el caso.

**El objetivo 3 queda en «logrado»** con las respuestas a, b y c, los cinco arreglos con su caso y las dos predicciones del final.

## 4. Los cambios

**a. Tres commits.** Uno por motivo, aunque dos estén en el mismo archivo:

| Entra | Mensaje, por ejemplo |
| --- | --- |
| `folleto.txt`: Sábados, de 11:00 a 10:00 | Pasar el sábado a las 10: la torre cierra a las 11 |
| `folleto.txt` **y** `cartel.txt`: puerta de la torre | Cambiar el punto de encuentro: la puerta lateral está en obra |
| `guia.txt`: Al final, apagar el motor | Recordar que hay que apagar el motor: quedó prendido una noche |

Para el primero:

```text
git add -p folleto.txt       y al bloque de los sábados, n al otro
git diff --staged            sale "Sábados: 11:00", entra "Sábados: 10:00", y nada más
git commit -m "Pasar el sábado a las 10: la torre cierra a las 11"
```

El orden de los tres no importa. Si empezaste por el punto de encuentro, la respuesta a cada bloque es al revés, también entra `cartel.txt` y tienen que verse sus dos cambios. Vale deshacer una línea a mano, guardar la otra y volver a escribirla. Separar el cartel del folleto **no** vale: es el mismo cambio, y si se deshace uno solo, los dos textos mandan a puertas distintas.

**b. Los dos archivos.** Primero, **cambiar la contraseña del correo**. Tres personas tienen la historia, y `tubo-8812` está ahí. Después:

```text
(escribir pedidos.csv y acceso.txt en .gitignore, uno por renglón)
git rm --cached acceso.txt
git add .gitignore
git commit -m "No registrar los pedidos ni la contraseña del correo"
```

`pedidos.csv` nunca entró: con `.gitignore` alcanza. `acceso.txt` ya estaba registrado, así que sin `git rm --cached` seguiría entrando. Con `--cached`, el archivo queda en la carpeta. **Un commit nuevo no cambia los viejos:** `git show c2e9adb:acceso.txt` sigue mostrando la contraseña. Por eso lo que sirve es que deje de abrir algo. Vale hacerlo en dos commits, y vale hacerlo antes que la parte a.

**c. El precio.** `bfaa285` tiene dos motivos: el precio y el tope de 15.

```text
git revert --no-commit bfaa285
(en guia.txt, volver a escribir "Contar cuánta gente sube. No más de 15 a la vez.")
git add guia.txt
git diff --staged            sale "Entrada general: 950", entra "Entrada general: 800", y nada más
git commit -m "Volver la entrada a 800: con 950 vino menos gente"
```

Con `git revert --no-edit bfaa285` y nada más, la guía pierde el tope de 15 que pidieron los bomberos. El precio quedaría bien, y por eso es fácil no darse cuenta.

**También valen** corregir a mano el 950 en `folleto.txt` y guardarlo en un commit con su motivo, o deshacer el commit entero y devolver el tope en otro commit enseguida. Los cambios de la parte a van antes: con esos archivos sin guardar, Git se niega a hacer el `revert`. No vale reescribir la historia ni volver los archivos a `5cb6057`: se perdería lo demás.

**d. La historia,** si seguiste ese orden:

```text
Volver la entrada a 800: con 950 vino menos gente
No registrar los pedidos ni la contraseña del correo
Recordar que hay que apagar el motor: quedó prendido una noche
Cambiar el punto de encuentro: la puerta lateral está en obra
Pasar el sábado a las 10: la torre cierra a las 11
Precios nuevos
Pasar el jueves a las 18: a las 17 hay ensayo
Primera versión del folleto, el cartel y la guía
```

«Precios nuevos» **sigue ahí**: deshacer suma un commit, no borra ninguno. Los archivos dicen `Entrada general: 800`, `Sábados: 10:00` y «Contar cuánta gente sube. No más de 15 a la vez.».

**El objetivo 4 queda en «logrado»** con un commit por motivo y un mensaje que lo diga; lo que esperabas ver antes de guardar; la contraseña cambiada primero; los dos archivos fuera de los commits nuevos y todavía en la carpeta; el precio en 800 con el tope puesto, y los tres commits del comienzo en la historia.

## Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  En la esencial es el cuarto.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí esa parte y volvé a compararla. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** pedile el caso concreto y seguilo vos.

> **Fuente:** el caso y las soluciones son propios. Los pasos de Git se corrieron en un repositorio con estos textos. El programa de la página se corrió, antes y después de los arreglos, contra una imitación chica de la página hecha para probarlo, no en un navegador. Que `POST` no es idempotente y `GET` sí, de «[Safe, idempotent, and cacheable request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)», en MDN; que `git revert` pide no tener cambios sin guardar, de [su manual](https://git-scm.com/docs/git-revert); que `.gitignore` no saca lo que ya está registrado, de [gitignore](https://git-scm.com/docs/gitignore). En inglés y solo como enlace.
