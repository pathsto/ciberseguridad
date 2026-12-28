Recibís una página que se ve bien y falla al usarla, el registro de lo que pidió el navegador y un repositorio con varios cambios mezclados. Encontrás por qué falla, la arreglás y guardás cada cambio por separado.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Las partes 1, 2 y 3 usan las clases 1, 2 y 4, para profundizar: podés saltearlas. Hacé la 4, la de los cambios, que es la del objetivo 4. Para esa parte alcanza con leer el comienzo de «El caso» y «El repositorio». Lleva unos 45 minutos.
-->

- **Ayuda permitida: documentación.** Valen las clases 1 a 4 y la documentación de lo que usan. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio. **Los archivos y el registro están preparados:** los escribimos para el caso, con errores puestos a propósito. Las contraseñas, los nombres y los pedidos son inventados.

Un barrio ofrece visitas a la torre donde está su órgano de tubos. Hay una página para anunciarlas y un repositorio de Git con los textos que se imprimen.

### Lo que la página promete

- Se entiende sin la hoja de estilos. Se usa entera con el teclado y siempre se ve dónde está el foco. En una pantalla de 320 píxeles no hay que desplazarse de costado.
- Al abrirla, el aviso `cuantas` dice cuántas visitas se ven. Al elegir un día quedan a la vista las de ese día y solo esas, y el aviso dice cuántas son. «Todos» muestra todas.
- «Contar tu grupo» es una ayuda para sumar personas. Muestra lo que se escribió, tal cual, y el total. No manda nada al servidor y al recargar se pierde. Está bien así: por eso esos campos y el del día no llevan `name`.
- «Reservar» manda nombre, celular y visita a `/reservas`.

`tubos.jpg` mide 280 píxeles de ancho. Muestra el frente del órgano: once tubos de metal, con los más altos en el medio.

### `visitas.html`

```html
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Visitas al órgano</title>
    <link rel="stylesheet" href="organo.css">
    <script defer src="visitas.js"></script>
  </head>
  <body>
    <main>
      <div class="titulo">Visitas al órgano de tubos</div>
      <img src="tubos.jpg" alt="foto1">
      <p><a href="historia.html">Historia del órgano</a></p>

      <h2>Próximas visitas</h2>
      <label for="dia">Qué día querés ver</label>
      <select id="dia">
        <option value="">Todos</option>
        <option value="jueves">Jueves</option>
        <option value="sabado">Sábado</option>
      </select>
      <p id="cuantas"></p>
      <table>
        <caption>Visitas de abril</caption>
        <thead>
          <tr><th scope="col">Día</th><th scope="col">Hora</th><th scope="col">Lugares</th></tr>
        </thead>
        <tbody id="visitas">
          <tr data-dia="jueves"><td>Jueves 1</td><td>18:00</td><td class="completa"></td></tr>
          <tr data-dia="sabado"><td>Sábado 3</td><td>10:00</td><td class="libre"></td></tr>
          <tr data-dia="jueves"><td>Jueves 8</td><td>18:00</td><td class="libre"></td></tr>
          <tr data-dia="sabado"><td>Sábado 10</td><td>10:00</td><td class="completa"></td></tr>
          <tr data-dia="jueves"><td>Jueves 15</td><td>18:00</td><td class="libre"></td></tr>
        </tbody>
      </table>

      <h2>Contar tu grupo</h2>
      <form id="grupo">
        <label for="quien">Quién viene</label>
        <input id="quien" type="text" required>
        <label for="personas">Cuántas personas</label>
        <input id="personas" type="number" min="1" required>
        <button type="submit">Sumar</button>
      </form>
      <ul id="lista"></ul>
      <p id="suma">Personas: 0</p>
      <div class="boton" id="vaciar">Vaciar la lista</div>

      <h2>Reservar</h2>
      <form method="get" action="/reservas">
        <label for="nombre">Nombre</label>
        <input id="nombre" name="nombre" type="text" required>
        <label for="nombre">Celular</label>
        <input id="celular" type="text">
        <label for="visita">Visita</label>
        <select id="visita" name="visita">
          <option value="sabado-3">Sábado 3</option>
          <option value="jueves-8">Jueves 8</option>
          <option value="jueves-15">Jueves 15</option>
        </select>
        <button type="submit">Reservar</button>
      </form>
    </main>
  </body>
</html>
```

### `organo.css`

```css
body { background-image: url("papel.png"); }
main { width: 640px; }
label { display: block; }
.titulo { font-size: 2rem; font-weight: bold; }
.boton { border: 1px solid #767676; padding: 0.5rem; }
.completa { background-color: #f3b7b2; }
.libre { background-color: #b7e0bf; }
:focus-visible { outline: none; }
```

### `visitas.js`

```js
const dia = document.querySelector("#dia");
const visitas = document.querySelector("#visitas");
const cuantas = document.querySelector("#cuantas");

function filtrar() {
  let total = 0;
  for (const fila of visitas.rows) {
    if (dia.value !== "" && fila.dataset.dia !== dia.value) {
      fila.hidden = true;
    } else {
      total = total + 1;
    }
  }
  cuantas.textContent = "Visitas: " + total;
}

dia.addEventListener("change", filtrar());

const grupo = document.querySelector("#grupo");
const quien = document.querySelector("#quien");
const personas = document.querySelector("#personas");
const lista = document.querySelector("#lista");
const suma = document.querySelector("#suma");
const vaciar = document.querySelector("#vaciar");
let sumadas = 0;

grupo.addEventListener("submit", function () {
  const item = document.createElement("li");
  item.innerHTML = quien.value + ": " + personas.value;
  lista.append(item);
  sumadas = sumadas + personas.value;
  suma.textContent = "Personas: " + sumadas;
  grupo.reset();
});

vaciar.addEventListener("click", function () {
  lista.textContent = "";
  sumadas = 0;
  suma.textContent = "Personas: 0";
});
```

### El registro del servidor

Está completo. Un solo navegador usó el sitio, y antes de las 10:02 nunca lo había abierto. En la carpeta están los archivos que contestaron 200 y `historia.html`.

```text
10:02:11 "GET /visitas.html" 200
10:02:11 "GET /organo.css" 200
10:02:11 "GET /visitas.js" 200
10:02:11 "GET /tubos.jpg" 200
10:02:12 "GET /papel.png" 404
10:02:12 "GET /favicon.ico" 404
10:05:40 "GET /visitas.html" 304
10:05:40 "GET /tubos.jpg" 304
10:05:41 "GET /papel.png" 404
10:05:52 "GET /reservas?nombre=Ivo&visita=jueves-8" 200
10:06:30 "GET /reservas?nombre=Ivo&visita=jueves-8" 200
```

A las 10:05:40, Ivo volvió a abrir la página. A las 10:05:52 envió el formulario, con su nombre y su celular. A las 10:06:30 recargó lo que el servidor le había contestado. Quedaron **dos reservas iguales**. El programa del servidor guarda una reserva cada vez que recibe un pedido en `/reservas`, con cualquier método.

### El repositorio

Tres personas tienen una copia. Los cambios de la carpeta todavía no están en ningún commit.

```text
$ git log --oneline
bfaa285 Precios nuevos
5cb6057 Pasar el jueves a las 18: a las 17 hay ensayo
c2e9adb Primera versión del folleto, el cartel y la guía
$ git status -s
 M cartel.txt
 M folleto.txt
 M guia.txt
?? pedidos.csv
```

`M` es un archivo registrado que cambió y `??`, uno que Git no registra. Lo que muestra `git diff`, sin los encabezados:

```text
cartel.txt
 HOY HAY VISITA AL ÓRGANO
 
-Punto de encuentro: puerta lateral
+Punto de encuentro: puerta de la torre

folleto.txt
@@ -1,7 +1,7 @@
 Visitas al órgano de tubos
 
 Jueves: 18:00
-Sábados: 11:00
+Sábados: 10:00
 
 La visita dura una hora.
 Se sube por una escalera angosta.
@@ -10,4 +10,4 @@ Menores de 12: gratis
 Hay baño en la planta baja.
 Se puede sacar fotos sin flash.
 
-Punto de encuentro: puerta lateral
+Punto de encuentro: puerta de la torre

guia.txt
 Nadie toca los tubos.
 El motor hace ruido: avisar antes.
 Al bajar, contar otra vez.
+Al final, apagar el motor.
```

Y lo que muestra `git show bfaa285`, también sin los encabezados:

```text
folleto.txt
 La visita dura una hora.
 Se sube por una escalera angosta.
-Entrada general: 800
+Entrada general: 950
 Menores de 12: gratis

guia.txt
 Abrir la torre diez minutos antes.
-Contar cuánta gente sube.
+Contar cuánta gente sube. No más de 15 a la vez.
 Nadie toca los tubos.
```

Lo que se sabe:

- Los sábados la visita pasa a las 10 porque desde este mes la torre cierra a las 11.
- La puerta lateral está en obra: por eso cambia el punto de encuentro.
- El motor quedó prendido toda una noche. Por eso se agregó el último renglón de la guía.
- `pedidos.csv` tiene nombres y celulares de quienes reservan. Se usa en esa carpeta todos los días.
- `acceso.txt` está registrado desde `c2e9adb`. Tiene la contraseña del correo de las visitas, `tubo-8812`, que sigue en uso. También hace falta en la carpeta.
- Hoy piden que la entrada general vuelva a 800, porque con 950 vino menos gente. El tope de 15 personas se queda: lo pidieron los bomberos.

## Qué tenés que hacer

1. **Los pedidos**<!-- con-niveles  (para profundizar)-->.
   - **a.** Leé los tres archivos, sin mirar el registro. ¿Qué archivos pide el navegador la primera vez que se abre la página, y cuál los nombra? ¿Qué archivo está nombrado y no se pide?
   - **b.** ¿Qué se pierde con cada uno de los dos 404, y qué sigue andando?
   - **c.** A las 10:05 no figura `organo.css`. ¿Esa vez la página se vio sin estilos? Contestá con una línea del registro.
   - **d.** Explicá por qué quedaron dos reservas. Escribí qué cambia en el formulario y qué cambia en el servidor para que abrir de nuevo esa dirección, desde el historial o con un enlace, no guarde nada. Con esos dos cambios, ¿es imposible que un envío quede guardado dos veces?
2. **La página**<!-- con-niveles  (para profundizar)-->. Además del método, hay **ocho cosas** para arreglar entre `visitas.html` y `organo.css`: seis en el HTML y dos en la hoja de estilos. Una de las seis se repite en varias filas. De cada una escribí cómo queda la línea y qué prueba a mano muestra el problema.
3. **El programa**<!-- con-niveles  (para profundizar)-->. `visitas.js` tiene **cinco errores**, y algunos tapan a otros.
   - **a.** Con el archivo como está, alguien elige «Jueves». ¿Qué filas se ven y qué dice el aviso?
   - **b.** Se corrige un solo error, y ahora elegir «Jueves» esconde filas. Después alguien elige «Sábado». ¿Qué filas se ven y qué dice el aviso?
   - **c.** Se corrige un solo error, otro, y ahora la lista del grupo queda a la vista después de tocar «Sumar». Alguien suma `Coro <norte>` con 3 y después `Ana` con 2. ¿Qué se lee en la lista y qué dice el total?
   - **d.** Escribí los cinco arreglos: qué línea queda y qué caso muestra que hacía falta. Después contestá b y c con todo arreglado.
4. **Los cambios.**
   - **a.** Repartí en commits los cambios de los tres archivos de texto. De cada commit: qué líneas entran y el mensaje, con el motivo. Para el primero que toque `folleto.txt`, escribí también las órdenes y qué esperás ver en `git diff --staged` antes de guardar.
   - **b.** Escribí qué hacés con `pedidos.csv` y con `acceso.txt` para que ninguno siga entrando en commits nuevos y los dos sigan en la carpeta. ¿Qué hay que hacer primero con la contraseña, y por qué no alcanza con un commit?
   - **c.** Devolvé la entrada a 800 sin perder nada de lo demás. Escribí los pasos, qué tiene que mostrar `git diff --staged` antes de guardar y el mensaje. ¿Qué saldría mal si te quedaras con `git revert --no-edit bfaa285` y nada más?
   - **d.** Escribí los mensajes que muestra `git log --oneline` al final, del más nuevo al más viejo, y qué dicen entonces el precio, los sábados y el renglón de contar gente.

## Qué entregás

Un solo texto con las cuatro partes<!-- con-niveles , o con la 4 si hacés la versión esencial-->. No hace falta copiar los archivos enteros: alcanza con las líneas que cambian. Un error de tipeo no importa si se entiende qué hace la línea.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los pedidos, las ocho líneas de la página, el programa corregido con sus casos y los commits con lo que muestra cada uno.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un pedido:** buscá en qué archivo está nombrado.
   - **Una línea del programa:** seguila con un caso, fila por fila.
   - **Un commit:** leé qué líneas salen y cuáles entran, y preguntate si tienen un solo motivo.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuenta el cuarto.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá todas tus partes en un solo mensaje.<!-- con-niveles  En la esencial van sin lo que salteaste.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede inventar un error de más, saltearse uno o decir que probó la página sin haberla abierto. No le creas sin mirar:

- Pedile el caso concreto: qué se elige o se escribe, qué se ve y qué línea lo decide. Hacelo también cuando diga «logrado».
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa exigencias, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### En tu computadora, si querés

Es optativo. Podés copiar los tres archivos en una carpeta vacía, abrir `visitas.html` con el navegador y probar tus arreglos. Vas a ver la página sin la foto. No hace falta para cumplir el desafío.

## Si te trabás

- **No sabés por qué falta un archivo en el registro.** Buscá qué otro pedido solo puede salir si ese archivo se usó. Volvé a la [lectura 2 de la clase 1](../../clases/01-que-pide-el-navegador/lectura-2.md).
- **No encontrás las ocho cosas de la página.** Recorré cada campo y cada botón con `Tab`, y preguntate qué llega al servidor. Volvé a la [lectura 2](../../clases/02-html-y-css/lectura-2.md) y a la [lectura 3 de la clase 2](../../clases/02-html-y-css/lectura-3.md).
- **No sabés qué hace el programa.** Seguilo con cinco filas en un papel y anotá, para cada una, si `hidden` cambió. Volvé a la [lectura 2](../../clases/04-javascript-en-la-pagina/lectura-2.md) y a la [lectura 3 de la clase 4](../../clases/04-javascript-en-la-pagina/lectura-3.md).
- **No sabés dónde cortar un commit.** Preguntate qué volvería atrás junto si te pidieran deshacer solo eso. Volvé a la [lectura 2 de la clase 3](../../clases/03-un-cambio-por-vez/lectura-2.md).
- **El commit que hay que deshacer trae dos motivos.** Miralo antes de guardar, con `--no-commit`. Volvé a la [lectura 3 de la clase 3](../../clases/03-un-cambio-por-vez/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, los archivos y el registro son propios; las salidas de Git son de un repositorio que armamos para el desafío. Qué promete cada método, de «[Safe, idempotent, and cacheable request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)», en MDN. `git revert`, de [su manual](https://git-scm.com/docs/git-revert). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
