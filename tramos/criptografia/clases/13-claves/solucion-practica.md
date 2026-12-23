# Una resolución de referencia

Las salidas son del laboratorio, corrido en macOS con Python 3.12.8 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Leer las guías

1. Se corta todo uso para **proteger** información nueva, como cifrar o firmar, y la clave se revoca. Puede seguir, en condiciones controladas, el uso para quitar o verificar protecciones, como descifrar, y solo sobre lo que ya estaba protegido. Quien usa esa información tiene que conocer el riesgo.
2. Puede cifrar información elegida por él y hacerla pasar por buena: *“thus providing false information”*. Además, descifrar lo pasado y lo futuro que use esa clave.
3. La que nadie detecta. Propone diseñar el sistema para que una sola clave comprometa la menor cantidad posible de datos.
4. Sirven, por ejemplo, el inventario de claves, para saber qué abre la que se filtró, y a quién avisar. También el método para obtener una clave nueva, o el control de que se haya cambiado en todos lados. Vale cualquier par si dijiste para qué lo usaría la cooperativa.
5. Volver a envolver las DEK guardadas con la KEK nueva.
6. Deja iguales las DEK, y no reinicia sus plazos ni sus límites de uso. Para cambiar la DEK de algo ya cifrado hay que volver a cifrarlo.

## 2. Armar el depósito

`abrir` abre primero lo envuelto, con la maestra, y obtiene la clave de datos. Después abre la caja, con la clave de datos.

```python
caja = cifrar(clave_datos, texto.encode(), nombre)
envuelta = cifrar(maestra, clave_datos, nombre)
```

Son seis archivos: tres cajas y tres fichas. En la ficha se lee el identificador, `m1`, y lo envuelto en hexadecimal, que no dice nada sin la maestra. La caja no es un texto: el editor puede mostrar signos raros o negarse a abrirla.

**Lo que esto no demuestra:** que el depósito sea seguro. El llavero está en la misma computadora, sin cifrar.

## 3. Cambiar la maestra

No recibe la caja porque no la toca: la caja está cifrada con la clave de datos, que no cambia.

```python
clave_datos = descifrar(vieja, ficha["envuelta"], nombre)
return {"maestra": id_nueva, "envuelta": cifrar(nueva, clave_datos, nombre)}
```

También está bien cambiar los dos valores de la ficha recibida y devolverla.

Cambian la huella de cada ficha y la columna de la maestra. Las huellas de las cajas son las mismas. `retirar` lee el identificador de cada ficha: para eso está.

**Punto 6.** Las huellas iguales muestran que las cajas no cambiaron, y nada más. Si `cambiar_maestra` hubiera escrito basura en las fichas, las huellas de las cajas también serían iguales. Que `abrir` funcione con `m2` muestra que la ficha nueva sirve. Hacen falta las dos cosas.

**Punto 7.** Restaurarla se puede; abrirla, no. Las fichas de ayer dicen `m1`, y esa maestra se borró. Había que rehacer también las fichas de la copia, o guardar `m1` aparte. En este caso las cajas son las mismas y las fichas de hoy también sirven para ellas, pero si se perdiera la carpeta de hoy no quedaría ninguna.

## 4. Tres copias robadas

```python
texto = abrir(maestra, nombre, caja, ficha)
return guardar(maestra, id_maestra, nombre, texto)
```

Vale también escribirlo entero, sin llamar a `guardar`, si la clave de datos es nueva.

| Se llevó… | Después de cambiar la maestra | Qué más hay que cambiar |
| --- | --- | --- |
| La clave de datos de `ladera`, y su caja | Abre `ladera`: la caja que se llevó y la de hoy. Las otras, no | La clave de datos de `ladera` |
| La maestra, sola | Nada: las fichas de hoy usan otra | Nada más, **si nunca tuvo las fichas viejas** |
| La maestra y toda la carpeta | Todo: las cajas que se llevó y las de hoy | Las claves de datos de todos los archivos |

**Punto 6, el camino.** Se llevó las fichas viejas, que se abren con `m1`. De ahí sacó las claves de datos. Las cajas de hoy siguen cifradas con esas mismas claves. No necesitó `m2`, y que `m1` ya no esté en nuestro llavero no le cambia nada: tiene su copia.

**Punto 8.** La diferencia son las fichas. Con la maestra sola no hay nada para abrir con ella, y para cuando mira la carpeta, las fichas ya son otras. Si hubiera mirado la carpeta **antes** del cambio y copiado las fichas, estaría en la tercera fila.

**Punto 9.** Siempre abren las cajas que se llevó. Volver a cifrar sirvió para:

- que la clave copiada no abra la caja de hoy: importa si se llevó la clave y no la caja, o si se la pasa a otra persona;
- que no pueda fabricar una caja falsa. Con la clave de datos y permiso para escribir en la carpeta, cifra un texto cualquiera con el nombre `ladera` y el depósito lo abre como bueno. Es lo que dice el §5.5.1 del NIST.

**Punto 10.** Por los registros de acceso a la carpeta, si existen y se puede confiar en ellos. Que no muestren nada no siempre quiere decir que no pasó. Si no se sabe, se usa la tercera fila: se cambian las claves de datos de todo.

**Lo que esto no demuestra:** qué hizo de verdad quien copió. `probar-copia` muestra qué podría abrir.

## 5. Darle trabajo a un agente

| | Con la clave | Con la ventanilla |
| --- | --- | --- |
| Resultado del encargo | 850 g | 850 g |
| Qué leyó | Los tres archivos | `ladera` y `umbria` |
| Qué abre después | Los tres | Ninguno |
| Qué quedó anotado | Nada | Los pedidos, también el rechazado |

Las dos dan la misma suma. Mirar solo el resultado no muestra ninguna diferencia.

**Punto 4.** El agente tuvo la maestra y pudo ver toda la carpeta: es la tercera fila de la parte 4. Hay que cambiar la maestra **y** las claves de datos de todos los archivos. Pedirle que no abra más no cambia nada.

**Punto 5.** Salieron las ubicaciones, que no hacen falta para sumar. La ventanilla podría ofrecer «sumá las cosechas de estos archivos» y devolver solo 850. Así el agente tampoco lee los textos, y un texto escondido en ellos no le llega.

**Punto 6.** La ventanilla tendría que ser otro programa, con otro usuario o en otro equipo, y la maestra estar donde el usuario del agente no puede leer. Acá, el código del agente podría abrir `trabajo/llavero` directamente.

**Lo que esto no demuestra:** cómo se porta un agente real. El programa obedece siempre; un modelo puede obedecer o no.

## 6. El estudio de doblaje

**Dictamen:**

1. **Equivocado.** En la notebook estaba la clave de datos del 17 (D). Rehacer la ficha no la cambia, y no se volvió a cifrar ningún guion (E). Con esa clave se abren la caja de la notebook y la de hoy.
2. **Correcto.** Rehacer las fichas no toca las cajas. Las huellas iguales no dicen, en cambio, que las 38 fichas nuevas abran.
3. **Equivocado.** La copia de respaldo tiene todas las fichas con `m3` (C). Si se destruye `m3` y un día se pierde la carpeta de hoy, con ese disco no se abre ningún guion. Las fichas de hoy también abren esas cajas mientras no se les cambie la clave de datos: guardar una copia de ellas en el disco es una salida, y hay que hacerla antes de destruir `m3`. Es el más tentador, porque sobre la carpeta de hoy es cierto.
4. **Equivocado.** El registro muestra que la ventanilla le abrió el 17 y el 21 (G), y se le habían encargado el 5 y el 6 (F). No tener la clave no alcanza si le abren todo lo que pide.
5. **Correcto.** Cada guion tiene su propia clave de datos y en la notebook no había ninguna maestra (D).

**Dos cambios para empezar:**

| Cambio | Por qué primero | Prueba que hoy falla |
| --- | --- | --- |
| Dar al guion 17 otra clave de datos y volver a cifrarlo | Su clave está afuera, y quien la tenga abre también la caja de hoy | Abrir la caja de hoy del 17 con la clave de la notebook: tiene que dar rechazo |
| Que la ventanilla abra solo los guiones del encargo | Ayer salieron dos de más, y hoy puede salir cualquiera | Con el encargo del 5 y el 6, pedir el 21: tiene que dar rechazo y quedar anotado |

También es defendible empezar por averiguar por qué el agente pidió el 17 y el 21, si mientras tanto se lo detiene. Terminar las dos fichas que faltan puede esperar: no hay señales de que `m3` se haya expuesto (B). Y `m3` no se destruye hasta resolver la copia de octubre.

**Qué no se arregla con claves:** quien tenga la notebook puede leer el guion 17, y el agente ya leyó el 17 y el 21. Hay que dar por leído el 17, avisar a quien lo confió y decidir con eso. Del 21, revisar qué hizo el agente con el texto y a dónde lo mandó.
