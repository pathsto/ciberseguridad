**Ayuda permitida:** sin ayuda en el primer intento de cada tarea y en todo el informe. Usá solo la clase y el laboratorio. Al repetir un comando, podés consultar la documentación local (`man`) para revisar la sintaxis. Trabajá sin web ni asistentes.

# El parte de la imprenta (177 minutos)

**Caso ficticio.** Retomá la nota de la previa. El turno saliente dice que sobran cajas, pero todavía no cotejó las listas con los cambios aprobados. Tu tarea es dejar instrucciones para que el próximo turno sepa qué lista consultar antes de cargar el camión. No contactes a nadie ni pruebes accesos. Solo vas a trabajar con archivos sintéticos propios.

Antes de cada salida, del verificador y de abrir la solución, anotá qué esperás encontrar. Después, registrá qué coincidió y qué tuviste que corregir. No uses datos personales ni pegues rutas, nombres de usuario o capturas.

## 1. Separá dos historias (30 min)

Leé el expediente. Los números sirven para citar cada dato en el parte.

| Dato | Lo que consta |
|---|---|
| D1 | Ayer cambió la persona responsable de despacho. La anterior sigue en la imprenta. |
| D2 | Hoy hay una nota anónima que pide un pago por identificar la lista correcta. |
| D3 | El turno saliente cuenta dos listas con más cajas que al cierre. No hay registro de quién las editó. |
| D4 | La oficina conserva los hashes del cierre y un registro completo de versiones aprobadas después. Para el ejercicio, ambos registros son confiables. |
| D5 | La cuenta dueña, mesa, lee y edita las cuatro listas. El grupo despacho solo debe leerlas. Una cuenta de otra sección, feria, queda fuera de ese grupo y no necesita acceso. |

En una hoja, probá dos explicaciones para la nota: una que involucre a alguien de la imprenta y otra a alguien externo. Para cada una anotá relación con el activo, objetivo, motivo posible, dato a favor, límite y evidencia que te haría descartarla. Considerá que el cambio y la nota podrían tener autores distintos. Escribí también una explicación accidental para la diferencia de cajas.

> **Fuente:** [Su plan de seguridad](https://ssd.eff.org/es/module/avaliando-seus-riscos), Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Adaptación de las preguntas sobre posibles adversarios a un caso ficticio.

## 2. Reconstruí el cierre (35 min)

En Linux o macOS, abrí una terminal en `tramos/intro-seguridad/labs/02-pensamiento-adversarial` de la copia local del camino. Usá una carpeta nueva, sin trabajo anterior. Antes de ejecutar, estimá cuántas diferencias habrá frente al cierre y cuántas quedarán sin explicar.

```sh
bash preparar.sh
cd trabajo/copias
cat ../cierre.txt
cat ../cambios.txt
sha256sum -c ../cierre.txt
sha256sum -c ../cambios.txt
sha256sum *.csv > ../antes.txt
cat ../antes.txt
```

Si necesitás repasar la sintaxis después del intento, usá `man sha256sum` o `man shasum` si están disponibles. Si no tenés `sha256sum`, reemplazalo en las tres líneas por `shasum -a 256`. Ejecutá de a una: una diferencia puede dar un aviso y un estado de error. Si falta un archivo o no se puede leer, detenete y revisá la carpeta.

Acá `cierre.txt` y `cambios.txt` son manifiestos. El segundo contiene solo las versiones aprobadas después del cierre; no incluye pedidos rechazados. Para cada lista, armá una fila con nombre, coincidencia con el cierre, presencia en cambios, coincidencia con la versión aprobada y decisión. Usá «no figura» si corresponde. Comprobá que `antes.txt` tenga cuatro hashes completos, uno por archivo. Guardalo sin cambios: es tu referencia previa al ajuste de permisos.

Identificá el cambio aprobado y el pendiente. ¿Qué parte de D3 pudiste comprobar? Distinguí una diferencia de contenido de una diferencia en la cantidad de cajas. Si querés contar, leé las filas actuales con `cat *.csv`: no recibiste las filas del cierre.

> **Referencia para después de la práctica:** [sha256sum(1)](https://man7.org/linux/man-pages/man1/sha256sum.1.html), Ulrich Drepper, Scott Miller y David Madore, GNU Coreutils, opción `-c`. Los archivos y las comparaciones de la imprenta son ficticios.

## 3. Conservá el trabajo de despacho (47 min)

Seguís en `trabajo/copias`. Dibujá primero las tres ternas que pide D5. Ejecutá `ls -l *.csv` y guardá de cada fila solo el modo y el nombre. Usá los dueños y grupos ficticios de D5, no los de tu máquina. Suponé que las cuentas llegan a la carpeta y solo rigen los permisos básicos.

Para cada archivo, anotá qué puede hacer mesa, una cuenta de despacho que no es dueña y feria. Marcá los permisos que sobran. En las copias afectadas, usá `chmod` con el patrón `chmod clase-permiso archivo.csv`: reemplazá clase por `g` u `o`, permiso por la letra que sobra y archivo por el nombre exacto. No toques las demás copias. Para un segundo intento podés consultar `man chmod` localmente.

Predecí el nuevo modo y si cambiarán los hashes. Después de ajustar los permisos, repetí `ls -l *.csv` y los dos controles con `-c` del paso 2, sin volver a generar `antes.txt`. Desde `trabajo/copias`, registrá los cuatro hashes actuales. Si usaste `shasum -a 256`, mantené ese reemplazo.

```sh
sha256sum *.csv > ../despues.txt
cat ../antes.txt ../despues.txt
sha256sum -c ../antes.txt
```

Compará por nombre los dos hashes completos de cada archivo. Anotá en cada fila si coinciden y verificá tu lectura con el último control. ¿Qué pasaría si alguien volviera a editar la lista que ya difería del cierre? Dejale al turno una prueba de que despacho conserva la lectura y otra de que conservaste los contenidos. Aclará qué no prueba el listado sobre la nota.

> **Referencia para después de la práctica:** [chmod(1)](https://man7.org/linux/man-pages/man1/chmod.1.html), David MacKenzie y Jim Meyering, GNU Coreutils, modos simbólicos. Consigna propia.

## 4. Verificá tus decisiones (30 min)

Volvé con `cd ../..` a la carpeta del laboratorio. En el comando siguiente reemplazá ambos nombres por tus resultados, con extensión y sin ruta. El comando escribe dos líneas en el formulario.

```sh
printf 'aprobado=%s\npendiente=%s\n' NOMBRE1.csv NOMBRE2.csv > trabajo/respuestas.txt
```

Antes de ejecutar `bash check.sh`, anotá qué debería aceptar y por qué. Si falla, compará rótulos y salidas con tu hoja. Corregí en la misma ronda. El verificador controla el formulario, el contenido y los permisos; no evalúa tus hipótesis.

## 5. Reescribí el parte (35 min)

En el campo de la práctica dejá tus dos hipótesis con referencias D1 a D5, la tabla de cotejos, los modos antes y después y la predicción frente al resultado real. Agregá una instrucción breve para el turno: qué versión conservar, cuál consultar con la oficina antes de usar y qué afirmación sobre la autoría evitaste. Para cada hallazgo incluí la prueba y lo que no demuestra.

Anticipá en qué punto podría diferir la solución. Guardá el intento, compará y anotá una corrección o una razón para sostener tu decisión.
