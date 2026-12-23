# Las dos páginas de los arreglos

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase y las páginas de MDN que se enlazan. Sirven para buscar cómo se escribe algo, no para que te den las páginas hechas. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día.

**Qué necesitás.** Un navegador, un editor de texto y Python 3.10 o posterior, en cualquier sistema. Fijate la versión con `python3 --version`. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

**Los archivos.** Bajá el repositorio y copiá los archivos iniciales a una carpeta nueva, por ejemplo `web02`:

```sh
git clone https://github.com/pathsto/ciberseguridad
mkdir web02
cp ciberseguridad/tramos/desarrollo-web/labs/02-dos-paginas/inicial/* web02/
cd web02
```

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. Los casos y los datos son ficticios.

| Archivo | Qué es |
| --- | --- |
| `revisar.py` | El programa que cuenta campos sin etiqueta. Le falta una función |
| `prueba.html` | Un formulario con campos bien y mal etiquetados, para probar el programa |
| `taller.html` y `taller.css` | La página de otra persona, para la parte 5 |

Vos vas a crear `arreglos.html`, `nuevo.html` y `estilos.css` en la misma carpeta. Para ver una página, abrila con doble clic o arrastrala al navegador: la dirección empieza con `file://`. No hace falta un servidor. Después de cada cambio, guardá el archivo y recargá la página.

**Si algo falla, no sigas con el paso siguiente.** Anotá qué hiciste y qué viste.

- Se ve el código en lugar de la página: el archivo se guardó como `arreglos.html.txt` o con formato. Usá un editor de código o de texto sin formato.
- Las `ñ` o los acentos salen mal: falta el `charset` o el archivo no está guardado en UTF-8.
- Los estilos no cambian nada: mirá que `estilos.css` esté en la misma carpeta, con ese nombre exacto en el `<link>`, y que cada `{` tenga su `}`.
- Desde un punto, toda la página sale en negrita o adentro de un enlace: falta un cierre un poco más arriba.
- `NameError: name '____' is not defined`: falta completar la función de `revisar.py`.

**Si no podés abrir un navegador o correr Python,** escribí igual las páginas y las predicciones, y compará con los resultados que trae la solución. Anotá «leído», no «ejecutado».

## 1. Leer las fuentes (20 min)

En [Estructurar documentos](https://developer.mozilla.org/es/docs/Learn_web_development/Core/Structuring_content/Structuring_documents), de MDN, leé «HTML para estructurar el contenido». En [Diseño web adaptable](https://developer.mozilla.org/es/docs/Learn_web_development/Core/CSS_layout/Responsive_Design), leé «Consultas de medios» y «La etiqueta meta viewport». Contestá con tus palabras y copiá la frase corta en la que te apoyás:

1. ¿Por qué no alcanza con que cada parte se distinga por su color y su tamaño?
2. ¿Qué elementos nombra para el encabezado, la navegación y el contenido principal?
3. ¿Qué dos condiciones pone la primera consulta de medios del texto?
4. ¿Qué ancho supone un teléfono si falta el `viewport`, y por qué?

Si una página no abre, contestá con las lecturas y anotá que no lo cotejaste.

## 2. Dos páginas sin estilos (45 min)

Escribilas a mano, sin copiar y pegar. Todavía no escribas `estilos.css`, pero dejá puesto el `<link>` que lo pide.

**`arreglos.html`, la lista.** Partí del esqueleto de la lectura 1. Tiene que tener:

- idioma, `charset`, `viewport`, un `<title>` propio y el `<link>` a `estilos.css`;
- un `<nav>` con enlaces a las dos páginas;
- un `<main>` con un solo `<h1>` y una tabla con `<caption>`, encabezados `<th>` y estos arreglos:

| N.º | Arreglo | Sector | Estado |
| --- | --- | --- | --- |
| 4 | Canilla del patio, repuesto CANILLA_PATIO_2026_0017_B | Patio | Nuevo |
| 3 | Luz quemada en el pasillo | Escalera | En curso |
| 2 | Pérdida de agua bajo la pileta | Lavadero | En curso |
| 1 | Baldosa floja en la entrada | Entrada | Cerrado |

**`nuevo.html`, el formulario.** Con lo mismo en el `<head>`, otro `<title>` y el mismo `<nav>`. Adentro del `<main>`, un solo `<h1>` y un formulario con `method="post"` y `action="/arreglos"`:

- `titulo`: una línea, obligatorio;
- `sector`: para elegir entre los cuatro sectores de la tabla;
- `detalle`: varias líneas;
- cada campo con su `<label>`, unido con `for`, y su `name`;
- un `<button>` para guardar.

1. **Predicción.** Antes de abrirlas, dibujá en papel cómo se va a ver cada una sin hoja de estilos.
2. Abrilas y compará.
3. Marcá en la página de la lista cinco cosas que se distinguen sin que hayas escrito ningún estilo, y qué elemento lo logra.
4. **Predicción.** En `nuevo.html`, ¿qué va a pasar si apretás el botón con el título vacío? ¿Y con el título escrito? Comprobalo y volvé atrás.

**Para retomar:** guardá las dos páginas y tu dibujo.

## 3. El programa que cuenta (25 min)

1. Leé `revisar.py`. `Lector` recorre la página y arma dos listas. La palabra `class` agrupa funciones que comparten datos, y acá ya viene escrita: alcanza con entender qué deja en `campos` y en `destinos`.
2. **Predicción.** Leé `prueba.html` y completá, para cada campo, si tiene etiqueta y qué va a decir el programa: `nombre`, `correo`, `telefono`, `comentario` y `turno`. ¿Por qué `origen` no aparece?
3. Completá `campos_sin_etiqueta`: reemplazá `____`. Recibe las dos listas y devuelve una lista con el `name` de cada campo cuyo `id` no está en `destinos`, en el orden en que aparecen.
4. Comprobalo:

   ```sh
   python3 revisar.py prueba.html
   ```

5. En uno de los campos, el programa se equivoca. ¿En cuál, y por qué? Relacionalo con las dos formas de unir una etiqueta.
6. **Predicción** y comprobación con tu página: `python3 revisar.py nuevo.html`.

**Para retomar:** guardá `revisar.py` y las dos salidas.

## 4. La hoja de estilos y las cuatro pruebas (45 min)

1. Escribí `estilos.css`, de no más de 80 renglones. No toques el significado del HTML: solo podés agregar atributos `class`. Tiene que tener:
   - un tope de ancho para el contenido, sin fijarlo;
   - renglones en la tabla que ayuden a seguir cada fila;
   - cada etiqueta en su propio renglón y campos que no pasen el ancho de la página;
   - una marca clara del foco;
   - una consulta de medios que dé más aire a la tabla cuando hay lugar.
2. **Predicción.** Copiá la tabla y completá la segunda columna antes de probar. Son cuatro pruebas por página; la de las etiquetas no corresponde en la lista.

   | Prueba | Qué espero | `arreglos.html` | `nuevo.html` |
   | --- | --- | --- | --- |
   | Sin la hoja de estilos se entiende | … | … | … |
   | Con `Tab` se llega a todo y se ve dónde está el foco | … | … | … |
   | Al tocar cada etiqueta se activa **su** campo | … | no corresponde | … |
   | Con 320 píxeles no hay que desplazarse de costado | … | … | … |

3. Probá:
   - **Sin estilos.** Comentá el renglón del `<link>`: `<!-- <link rel="stylesheet" href="estilos.css"> -->`. Recargá, leé la página y sacá el comentario.
   - **Teclado.** Recargá, hacé un clic en una zona vacía del comienzo y seguí solo con `Tab`. Anotá en orden cada elemento que recibe el foco.
   - **Etiquetas.** Tocá el texto de cada una y mirá qué campo queda activo.
   - **320 píxeles.** En Chrome o Edge, abrí las herramientas de desarrollo con `F12` (en Mac, `Cmd` + `Option` + `I`) y tocá el ícono del teléfono; en Firefox, `Ctrl` + `Shift` + `M` (en Mac, `Cmd` + `Option` + `M`). Poné 320 de ancho e intentá desplazarte de costado.
4. Si algo no pasa, corregilo y repetí las cuatro: una corrección puede romper otra prueba. La fila del repuesto suele ser la primera en fallar.
5. Corré el verificador desde la carpeta `web02`, y anotá antes qué esperás que diga:

   ```sh
   sh ../ciberseguridad/tramos/desarrollo-web/labs/02-dos-paginas/check.sh .
   ```

   En Windows: `py ..\ciberseguridad\tramos\desarrollo-web\labs\02-dos-paginas\comprobar.py .`

Cada renglón empieza con `bien` o con `FALLA`. El verificador no abre un navegador: ninguna de las cuatro pruebas la hace por vos.

**Para retomar:** guardá las páginas, la hoja de estilos y la tabla completa.

## 5. La página de otra persona (25 min)

Caso ficticio. Alguien hizo la página para anotarse en un taller de encuadernación y dice que está lista, porque el programa da bien.

1. Corré `python3 revisar.py taller.html` y anotá la salida.
2. Abrila y hacele las cuatro pruebas. Tiene **cinco errores**, y ninguno aparece en esa salida. Para cada uno anotá qué prueba lo mostró, qué viste y qué línea lo causa.
3. Corregilos en `taller.html` y `taller.css` y repetí las pruebas.
4. Elegí uno y escribí por qué el programa no lo ve. ¿Se podría contar con otra regla? ¿Qué dejaría pasar esa regla?

No sigas hasta tener los cinco. Si te falta uno, repetí las pruebas sin mirar el código.

**Para retomar:** guardá la página corregida y tus cinco anotaciones.

## 6. Sin ayuda: la cartelera del cine club (20 min)

En papel. Caso ficticio. La cartelera de un cine club tiene un `<h1>`, un `<h2>` por día, una tabla con las columnas Película, Hora y Entradas («Quedan» o «Agotadas») y un formulario con un campo y un `<button>`. Hoy pasa las cuatro pruebas. Hay cuatro propuestas:

- **A.** En el HTML, agregar `class="par"` a una fila sí y una no. En el CSS, darles un fondo gris muy claro, para seguir mejor los renglones.
- **B.** En el HTML, cambiar los `<h2>` por `<h4>`, porque la letra de los días es demasiado grande.
- **C.** Solo en el CSS, esconder la columna Entradas y escribir en rojo oscuro las funciones agotadas, que ya tienen `class="agotada"`.
- **D.** Solo en el CSS, hacer el botón más alto y de todo el ancho de la página.

Quien coordina anotó: «A y B tocan el HTML, así que cambian el significado: se devuelven. C y D tocan solo el CSS: se aceptan». Entregá:

- tu decisión sobre cada propuesta, con el motivo y la prueba que lo mostraría. Se devuelven las que, aun bien hechas, le quitan algo a alguien; no las que vos harías de otra manera;
- para las que devuelvas, cómo lograr lo que pedían sin perder nada;
- qué parte de la nota es cierta y qué conclusión no se sigue;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
