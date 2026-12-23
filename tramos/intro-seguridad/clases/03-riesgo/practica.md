**Ayuda permitida:** sin ayuda. Usá solo la clase y su laboratorio. Trabajá a mano, sin automatizar el conteo ni abrir la solución.

# El sábado en el almacén (189 min)

**Caso ficticio.** La dueña no acepta perder un turno entero. Quiere saber qué atender antes de abrir y qué puede esperar al lunes. Las tres listas del almacén se usan para reponer mercadería. Cada cuenta del mapa se necesita durante el turno. Si faltan tres o más a la vez, no pueden abrir. Con una o dos menos siguen vendiendo, aunque pierden algunos pedidos.

Antes de cada prueba escribí qué esperás ver. Después anotá el comando o recorrido, el resultado, la diferencia con tu predicción y lo que no demuestra. No pegues nombres de personas, rutas personales ni datos de cuentas.

## 1. Elegí una prioridad provisional (30 min)

Usá los criterios del kiosco para el próximo mes. Armá tres filas con escenario, probabilidad e indicio, impacto y motivo, respuesta concreta, responsable y prueba. Anotá lo que falte sin inventar datos.

- Cada semana hay diferencias de stock sin aprobar. Se pierden ventas por falta de mercadería, pero el local sigue abierto.
- Una vez este mes se borró el cartel de ofertas. Lo repusieron antes de abrir sin perder ventas.
- No hay historial de pérdida de accesos. La dueña teme perder la cuenta de la que más dependen las demás.

Elegí una fila para atender primero. Dejá escrito qué hallazgo te haría moverla.

## 2. Reconstruí el turno (45 min)

En Linux o macOS, seguí el README de `tramos/intro-seguridad/labs/03-riesgo`. Desde la carpeta del laboratorio, `bash preparar.sh` genera tu ronda. Hacelo una sola vez y entrá con `cd ./trabajo`. Si falla, frená.

Solo podés crear archivos nuevos en `ensayo/`, corregir una lista de `datos/` y completar `respuestas.txt`. Dejá intactas las referencias, los paquetes y el mapa. No uses archivos externos.

```sh
cat cierre.sha256
cat registro.txt
sha256sum datos/*.csv
```

Si no hay `sha256sum`, reemplazalo en toda la clase por `shasum -a 256`. El registro es completo y confiable para esta ronda: cada línea indica el hash y la ruta de un cambio posterior aprobado. Sin línea posterior rige el cierre.

Armá una tabla por ruta con hash actual, cierre, autorización posterior y decisión. Elegí qué conservar y qué restaurar. No modifiques nada todavía.

## 3. Probá dos copias y recuperá una lista (50 min)

Anotá si esperás que ambas sirvan. Listá los dos paquetes con `tar -tzf norte.tar.gz` y `tar -tzf sur.tar.gz`. Para cada uno copiá la ruta interna exacta de la lista pendiente. Usá este modelo dos veces, reemplazando MAYÚSCULAS. Elegí destinos nuevos distintos, por ejemplo norte.csv y sur.csv.

```sh
tar -xOzf PAQUETE RUTA > ensayo/DESTINO && echo listo
```

El aviso `listo` aparece solo si la extracción termina bien. Exigí ese aviso y ningún mensaje de error. Si falla, no uses esa salida. Revisá los nombres y repetí con otro destino nuevo.

Compará `sha256sum ensayo/*.csv` con la referencia elegida. Leé con `cat` cada resultado: esperás una línea de unidades y una cantidad. Si ninguno coincide con el hash aprobado, frená. Si hay uno válido, guardá tu selección en el nombre fijo que revisa el laboratorio:

```sh
cp ensayo/ELEGIDA ensayo/prueba.csv
sha256sum ensayo/prueba.csv
```

Solo tras confirmar el hash, copiá con `cp ensayo/prueba.csv datos/NOMBRE.csv` sobre la única lista pendiente. Cotejá de nuevo los tres hashes contra tu tabla. ¿Qué habrías perdido al restaurar todo el paquete?

## 4. Buscá la llave maestra (44 min)

Con `cat mapa.csv`, dibujá una tarjeta por acceso. En cada una, separá las vías numeradas. Un guion indica una vía en persona independiente. Tomá como perdido un acceso por vez durante todo el turno, incluso si tiene guion. Usá una hoja limpia para cada inicio.

Anotá por ronda los nombres nuevos que pierden todas sus vías. Usá las pérdidas de la ronda anterior y las acumuladas. Parás cuando una vuelta entera no añade nada. Contá cada nombre una vez, sin el inicial. Entregá los siete totales, las rondas del peor caso y una vía que siga sirviendo pese a la pérdida de otra.

Agregá en papel una vía independiente a una cuenta afectada y repetí el peor caso. ¿Alcanza para abrir? No edites el mapa. Conservá el resultado original para la comprobación.

## 5. Comprobá y revisá la matriz (20 min)

Completá `respuestas.txt` con un editor de texto simple. Conservá las cuatro líneas, sin espacios ni comillas, con salto final: `archivo=` seguido del nombre con .csv sin carpeta, `copia=` con el nombre completo del paquete, `llave=` con el acceso inicial y `total=` con el número de pérdidas adicionales.

Predecí qué va a aceptar o rechazar `bash ../check.sh`. Ejecutalo y contrastá. Si falla, documentá la corrección y repetí la prueba. El verificador no evalúa tu razonamiento.

Antes de abrir la solución, entregá tablas, rondas, predicciones, salidas breves y límites. Corregí la prioridad con una prueba y comparala con la segunda opción. Para cada fila indicá qué riesgo queda y cuándo revisarías la decisión.
