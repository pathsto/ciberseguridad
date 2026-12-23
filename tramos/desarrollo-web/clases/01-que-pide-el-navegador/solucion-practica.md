# Una resolución de referencia

Las salidas son del laboratorio, corrido dos veces en el CI el 23 de diciembre de 2026 con Python 3.12.3, Chrome 158 y Firefox 161, los dos sin ventana. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Leer y preparar

- La frase de MDN: el navegador pide el HTML, lo procesa y «envía más peticiones para solicitar scripts, hojas de estilo (CSS), y otros datos que necesite».
- `http.server` no se usa para publicar porque su documentación avisa que solo hace comprobaciones básicas de seguridad. Además, sigue enlaces simbólicos, que pueden llevar a archivos de afuera de la carpeta. Acá alcanza porque escucha solo en `127.0.0.1` y entrega una carpeta de práctica.

## 2. Primero la lista, después la página

Leyendo solo el HTML se prevén cuatro pedidos. `nuevo.html` está en un `<a>`: no hace falta para mostrar esta página. La tabla completa:

| Ruta | Previsto | Código | Dónde está escrita |
| --- | --- | --- | --- |
| `/` | sí | 200 | barra |
| `/estilos.css` | sí | 200 | `index.html` |
| `/avisos.js` | sí | 200 | `index.html` |
| `/plano.svg` | sí | 200 | `index.html` |
| `/rayas.svg` | no | 200 | `estilos.css` |
| `/favicon.ico` | no | 404 | ninguno |

- **`/rayas.svg`** es el fondo del título. Lo nombra la hoja de estilos, así que en el HTML no se ve. Si abriste también `estilos.css` antes de hacer la lista, lo habrás previsto: vale `si`.
- **`/favicon.ico`** no está en ningún archivo: lo pide Chrome por su cuenta. Firefox, sin ventana, no lo pidió. Si no te apareció, tu tabla está bien sin esa línea.

La línea `code 404, message File not found` no es otro pedido: explica el que sigue o el anterior.

**Lo que esto no demuestra:** que otro navegador pida lo mismo, ni en el mismo orden.

## 3. La segunda visita

En Chrome llegaron cuatro pedidos: `/`, `/estilos.css`, `/avisos.js` y `/rayas.svg`, los cuatro con **304**. El plano no llegó: Chrome lo sacó de su copia sin preguntar. Su lista dice 200 donde el servidor contestó 304, porque muestra también lo que sacó de sus copias. En Firefox cambió de una corrida a otra: en una llegaron tres 304 y en la otra, ningún pedido.

La diferencia está en las fechas. Este servidor manda la fecha del último cambio y no dice por cuánto tiempo sirve la copia, así que el navegador estima. El plano parece no cambiar desde hace un año y usa la copia; los demás cambiaron hace muy poco: los usa sin preguntar apenas un rato, y después pregunta.

Que un archivo no aparezca en el registro demuestra que, en ese rato, no hubo un pedido que llegara a este servidor. **No** demuestra que la página no lo use, ni que el archivo falte.

## 4. Cambiarle el nombre a un archivo

- **`plano.svg`, visita común.** En Chrome el plano se siguió viendo, sin ningún pedido. Salió de la copia guardada: lo que se ve no prueba lo que hay en el servidor. Si tu navegador preguntó, viste un 404.
- **`plano.svg`, sin usar copias.** `/plano.svg` da **404** y los demás, 200. El texto, los colores y el script siguen andando. Falta el plano, y en su lugar puede verse el texto de `alt`.
- **`estilos.css`, sin usar copias.** `/estilos.css` da **404** y `/rayas.svg` **no se pide**: solo la hoja de estilos lo nombraba. Quedan cuatro pedidos en vez de cinco, sin contar el favicon. La página se ve sin colores ni fondo; el texto, el plano y el script siguen.
- **«No anda la página».** Por ejemplo: ¿qué ves exactamente, nada o una parte? Y en el panel Red, ¿qué pedido falló y con qué código?

## 5. ¿GET o POST?

**Los formularios:**

```text
"GET /?buscar=tanque HTTP/1.1" 200 -
code 501, message Unsupported method ('POST')
"POST /arreglos HTTP/1.1" 501 -
```

Con `GET`, lo que escribiste va en la dirección y queda en el registro. Con `POST`, va en el cuerpo del pedido y en esta línea no se ve; eso no quiere decir que viaje en secreto. El 501 dice que el servidor no sabe atender ese método: `http.server` solo entrega archivos, y no guardó nada. La lista tampoco se filtró al buscar: volvió la misma página, porque nadie programó esa búsqueda.

**Las doce acciones de la ronda 29:**

| N.º | Método | Al repetir | Motivo |
| --- | --- | --- | --- |
| 1 | GET | igual | Solo mira otra parte de la lista |
| 2 | POST | suma | Guarda un arreglo; la segunda vez guarda otro igual |
| 3 | GET | igual | Trae un formulario vacío. Lo que cambia algo es enviarlo |
| 4 | GET | igual | Solo mira |
| 5 | POST | igual | Cambia lo que el servidor recuerda. La segunda vez la sesión ya no estaba |
| 6 | POST | suma | La frase queda dos veces en el detalle |
| 7 | POST | igual | Pide un cambio, pero cerrar uno cerrado lo deja igual |
| 8 | GET | igual | La anotación la hace el servidor por su cuenta: nadie la pidió |
| 9 | GET | igual | Que haya un formulario no cambia nada: buscar es mirar |
| 10 | POST | suma | Mantenimiento recibe dos correos, aunque en la lista no cambie nada |
| 11 | POST | suma | Quedan dos copias |
| 12 | POST | igual | La segunda vez ya no está. Puede contestar otro código, y el resultado es el mismo |

Los cinco `GET` se pueden repetir por lo que promete el método. Los `POST` 5, 7 y 12 también, pero **eso lo sabés porque conocés la acción**: un navegador que solo ve `POST` no tiene cómo saberlo.

## 6. Las inscripciones que se borraron solas

1. **«Alguien entró de noche a borrar a propósito»: el registro la contradice.** Los dos pedidos que borraron son del revisor, y su informe lo confirma. Hizo lo de siempre: visitar enlaces.
2. **«El servidor se cae»: la contradice.** En el mismo segundo entregó otros tres archivos. Y un 404 es una respuesta: quien contesta no está caído.
3. **«El archivo de la foto ya no está»: no alcanza.** El martes la foto se vio sin que la tablet la pidiera, así que salió de su copia. De lo que hay hoy en el servidor, el registro no dice nada.
4. **«Tenía la hoja de estilos y la entregó»: se sostiene**, con el 200 de las 18:02:11.
5. **«Con apagar el revisor queda resuelto»: el HTML la contradice.** Los enlaces que borran siguen ahí para cualquier otro programa que los visite.

**Qué las borró:** los `GET` del revisor a los enlaces «Borrar». **Qué lo permitió:** la aplicación cambia datos al recibir un `GET`. El revisor contaba, con razón, con que un `GET` no pide cambios.

**Qué cambiar:** que «Borrar» sea un formulario con `POST`, y que el servidor borre solo con `POST`. Después, un `GET /inscripciones/14/borrar` no tiene que borrar nada; puede contestar 404, o 405, que quiere decir «ese método acá no». Cambiar solo la página no alcanza: la dirección seguiría borrando. Que no pida cuenta es otro problema y también hay que resolverlo, pero no reemplaza a este arreglo: el programa de alguien con cuenta seguiría los mismos enlaces.

**El menú:** `menu.js` da 404 las dos veces. Lo primero es mirar si el archivo está en la carpeta del servidor y si se llama exactamente así. **La foto:** pedirla sin usar copias, y ver si da 200 o 404.

**Lo que no se sabe:** desde cuándo falta `menu.js`, si alguna vez estuvo, o qué decían las inscripciones borradas.

> **Fuente:** el uso y los límites de `http.server`, de su [documentación](https://docs.python.org/3/library/http.server.html), que solo se enlaza. Que quien publica una dirección tiene que impedir que un método seguro haga un cambio, del §9.2.1 del [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html); el 405 y el 501, de sus §§15.5.6 y 15.6.2. También solo se enlaza. La cita de MDN, de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es).
