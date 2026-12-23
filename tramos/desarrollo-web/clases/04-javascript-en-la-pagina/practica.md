# El filtro y la fila nueva

**Ayuda permitida: documentación** en las partes 1 a 3 y 5: los textos de la clase y las páginas de MDN que se enlazan. En la parte 4, también, para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día.

**Qué necesitás.** Un navegador al día, un editor de texto y Python 3.10 o posterior, en cualquier sistema. Fijate la versión con `python3 --version`. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

**Los archivos.** Bajá el repositorio y copiá los archivos iniciales a una carpeta nueva, por ejemplo `web04`:

```sh
git clone https://github.com/pathsto/ciberseguridad
mkdir web04
cp ciberseguridad/tramos/desarrollo-web/labs/04-filtro-y-fila/inicial/* web04/
cd web04
```

`git clone` baja el repositorio, `mkdir` crea la carpeta, `cp` copia los archivos y `cd` entra. Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. Los casos y los datos son ficticios.

| Archivo | Qué es |
| --- | --- |
| `arreglos.html` y `nuevo.html` | Las dos páginas de la cooperativa, hechas: la lista y el formulario completo. La lista trae además una carga rápida |
| `estilos.css` | El aspecto de las dos |
| `arreglos.js` | El programa de la lista. **Es el que vas a escribir** |
| `comparar.py`, `comparar.js` y `comparar.html` | El programa de la parte 2, en los dos lenguajes, y la página que corre el segundo |
| `pruebas.html` y `pruebas.js` | La misma lista, con un programa que la usa y revisa tu `arreglos.js` |

Vas a editar `arreglos.js` y, en la parte 2, `comparar.js`. Los demás no hace falta tocarlos. Abrí las páginas con doble clic: la dirección empieza con `file://` y no hace falta un servidor. Después de cada cambio, **guardá el archivo y recargá la página**.

**Si algo falla, no sigas con el paso siguiente.** Abrí la consola con `F12` y leé el primer error: dice el archivo y la línea. Las palabras exactas cambian en cada navegador; estas son de Chrome.

- `____ is not defined`: queda un hueco sin completar.
- La consola está vacía y el filtro no hace nada: mirá el nombre del evento y que `filtrar` vaya sin paréntesis en `addEventListener`.
- `Unexpected end of input` o `Unexpected token`: falta o sobra una llave o un paréntesis. Buscá el par de cada uno.
- `null` en el mensaje: el programa buscó un elemento y no lo encontró. Compará el `id` con el de `arreglos.html`.
- Cambiaste algo y se ve igual: fijate que hayas guardado y que la pestaña sea de la carpeta `web04`.

**Si no podés abrir un navegador o correr Python,** escribí igual el programa y las predicciones, y compará con los resultados que trae la solución. Anotá «leído», no «ejecutado».

## 1. Leer las fuentes (25 min)

En [Una reintroducción a JavaScript](https://developer.mozilla.org/es/docs/Web/JavaScript/Guide/Language_overview), de MDN, leé «Variables», «Estructuras de control» y «Funciones»; ahí, «arreglo» es un array. En [Introducción a los eventos](https://developer.mozilla.org/es/docs/Learn_web_development/Core/Scripting/Events), leé «Uso de addEventListener()» y «Evitar el comportamiento por defecto». Contestá con tus palabras y copiá la frase corta en la que te apoyás:

1. ¿Con qué tres palabras se declara una variable, y con cuál no se le puede asignar otro valor?
2. ¿Qué devuelve una función que no tiene `return`?
3. ¿Qué dos cosas recibe `addEventListener()` en el ejemplo del botón?
4. En el ejemplo del formulario, ¿cuándo se llama a `preventDefault()`, y qué evita?
5. La página dice que esa comprobación es débil. ¿Qué dejaría pasar?

Si una página no abre, contestá con las lecturas y anotá que no lo cotejaste.

## 2. El mismo programa en dos lenguajes (30 min)

1. Abrí `comparar.py` y `comparar.js` uno al lado del otro. Cuentan macetas secas. Para cada renglón de Python, anotá el de JavaScript que hace lo mismo y **qué cambió en la escritura**. ¿Qué renglones de JavaScript no tienen pareja?
2. **Predicción.** ¿Qué va a mostrar cada uno? Corré `python3 comparar.py`. Para el otro, abrí `comparar.html` y mirá la consola.
3. Estas son cuatro versiones de `comparar.js`. Cada una tiene **un solo cambio** respecto del original. Antes de probar ninguna, escribí qué va a salir en la consola con cada una, y por qué:

   | Versión | Cambio |
   | --- | --- |
   | 1 | `return total;` con cuatro espacios más de sangría, sin moverlo de renglón |
   | 2 | `for (const estado in lista)` |
   | 3 | `let total = "0";` |
   | 4 | `if (estado = buscado)` |

4. Probalas de a una: hacé el cambio, guardá, recargá `comparar.html`, anotá y **volvé al original** antes de la siguiente.
5. Elegí dos. ¿Qué habría pasado con el mismo cambio en Python? Si no estás seguro, probalo en `comparar.py`.

**Para retomar:** guardá la comparación y la tabla con lo previsto y lo observado.

## 3. El filtro (30 min)

Abrí `arreglos.html`. Se ve la lista y el filtro todavía no anda.

1. Mirá la consola y relacioná el error con el código.
2. Leé `arreglos.js` entero. En `arreglos.html`, buscá qué `value` tiene cada opción de «Mostrar» y qué `data-estado` tiene cada fila.
3. **Predicción.** Con el filtro terminado, ¿cuántas filas se van a ver y qué va a decir el aviso con cada opción?

   | Elijo | Filas que espero | Aviso que espero | Filas que vi | Aviso que vi |
   | --- | --- | --- | --- | --- |
   | Todos | … | … | … | … |
   | En curso | … | … | … | … |
   | Cerrados (un solo arreglo) | … | … | … | … |
   | Nuevos (sin coincidencias) | … | … | … | … |

4. Completá los cuatro huecos, `____`:
   - `coincide` es verdadero si la fila se tiene que ver. «Todos» tiene `value=""`: con esa opción, coinciden todas.
   - `fila.hidden` es verdadero si la fila se tiene que esconder.
   - Si coincide, hay una más a la vista.
   - Falta el nombre del evento.
5. Probá las cuatro opciones y completá la tabla. Volvé a «Todos» al final: ¿aparecieron las tres?
6. Con «Cerrados» elegido, abrí el inspector del navegador («Inspector» o «Elementos») y buscá las filas que no se ven. ¿Están?

**Para retomar:** guardá `arreglos.js` y la tabla.

## 4. Agregar una fila (45 min)

Antes de escribir, probá la carga rápida como está. **Predicción:** ¿qué pasa al escribir un título y apretar «Agregar»? Comprobalo y volvé atrás.

Ahora escribí el programa, al final de `arreglos.js`. No hay guía paso a paso: esto es lo que tiene que cumplir.

- Al enviar la carga rápida, la página no se va.
- La fila nueva aparece **arriba de todo**, porque la lista va del más nuevo al más viejo. Tiene cuatro celdas:
  - en «N.º», el texto `sin guardar`;
  - el título y el sector que se cargaron;
  - `Nuevo`.
- Lleva su `data-estado`, como las otras, para que el filtro la reconozca.
- Lo que se ve y el aviso siempre coinciden con la opción elegida en «Mostrar», también justo después de agregar.
- El campo del título queda vacío para el siguiente.
- Con el título vacío no se agrega nada. El `required` ya está en el HTML.

1. Escribí primero, en papel o en comentarios, los pasos en orden.
2. **Predicción.** Antes de probar, completá qué esperás en estos casos. Después, probalos.

   | Caso | Qué espero | Qué vi |
   | --- | --- | --- |
   | Título «Timbre roto», con «Todos» | … | … |
   | Después, elegir «Nuevos» | … | … |
   | Otro arreglo, con «Cerrados» elegido | … | … |
   | Título vacío | … | … |

3. Contestá: ¿por qué dice `sin guardar` y no el número 4? ¿Qué podría salir mal si lo inventara el programa?

**Para retomar:** guardá `arreglos.js`, los pasos y la tabla.

## 5. Un arreglo que se llama `<b>gotera</b>` (30 min)

1. Buscá en tu programa el renglón que pone el título en su celda. Vas a probarlo de dos modos: con `textContent` y con `innerHTML`.
2. **Predicción.** Completá la segunda y la tercera columna antes de probar.

   | Título | Con `textContent` espero | Con `innerHTML` espero | Vi con `textContent` | Vi con `innerHTML` |
   | --- | --- | --- | --- | --- |
   | `Timbre roto` | … | … | … | … |
   | `<b>gotera</b>` | … | … | … | … |
   | `Canilla <la del patio>` | … | … | … | … |

3. Probá los tres títulos de cada modo. Después de cambiar el programa, guardá y recargá.
4. **Elegí uno** y dejalo en el programa. Escribí el motivo y qué fila de la tabla lo muestra. ¿Cuál de los tres títulos no te servía para decidir?
5. **Predicción.** Agregá un arreglo. ¿Qué va a pasar al recargar? ¿Y al ir a «Cargar un arreglo» y volver con el enlace «Arreglos»? Comprobá las dos cosas.
6. Explicá, en dos o tres frases, por qué desaparece la fila. Nombrá qué cambió tu programa y qué no.
7. Corré el verificador desde la carpeta `web04`. Anotá antes qué esperás que diga:

   ```sh
   sh ../ciberseguridad/tramos/desarrollo-web/labs/04-filtro-y-fila/check.sh .
   ```

   En Windows: `py ..\ciberseguridad\tramos\desarrollo-web\labs\04-filtro-y-fila\comprobar.py .`

   Usa tu programa en Chrome, Chromium o Edge, sin abrir una ventana. Si no encuentra ninguno, o si no arranca, abrí `pruebas.html` con tu navegador: hace las mismas pruebas y muestra el resultado al pie. Cada renglón empieza con `bien` o con `FALLA`.
8. Usá la página una vez más, con la consola abierta: filtrá, agregá y filtrá. Tiene que quedar **sin errores**.

Si volvés con el botón «Atrás», la fila puede seguir ahí. Algunos navegadores guardan un rato la página tal como la dejaste. No es un lugar donde quede guardado: recargá y vas a ver.

**Para retomar:** guardá `arreglos.js`, la tabla, la explicación y la salida del verificador.

## 6. Sin ayuda: los saludos de la radio (20 min)

En papel. Caso ficticio. Una radio comunitaria tiene una página con una tabla de saludos: Quién, Saludo y Estado. Quien conduce la abre en la computadora del estudio y copia ahí, con un formulario, los saludos que llegan por teléfono. El programa de la página los agrega a la tabla y no manda nada a ningún lado. Hay cuatro propuestas:

- **A.** Cuando no hay saludos, `aviso.innerHTML = "<strong>Todavía no hay saludos.</strong>";`
- **B.** Al agregar, `fila.innerHTML = "<td>" + quien.value + "</td><td>" + saludo.value + "</td><td>Nuevo</td>";`
- **C.** Para marcar uno como leído, sobre la fila: `fila.textContent = fila.textContent + " (leído)";`
- **D.** Para marcar uno como leído, sobre la celda del estado: `estado.textContent = "Leído";`

Quien coordina anotó: «A y B usan `innerHTML`: se devuelven. C y D usan `textContent`: se aceptan. Y con D, quien conduzca el programa de la noche, desde su casa, va a ver cuáles ya se leyeron». Decidí cada propuesta por lo que ella dice que hace («Al agregar», «Para marcar uno como leído»), y contestá aparte lo que la nota promete. Entregá:

- tu decisión sobre cada propuesta, con el motivo y qué se vería en un caso que lo muestre;
- para las que devuelvas, cómo lograr lo que pedían;
- qué parte de la nota es cierta y qué dos conclusiones no se siguen;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
