# Cómo se resuelve «Auditar el servidor de un taller»

Intentá el desafío antes de leer esto. El script que aplica estos pasos a cualquier instancia es [resolver.sh](resolver.sh), comentado paso a paso.

## El razonamiento

### 1. El cambio sin autorización

Hay tres fuentes que se cruzan:

- `aprobados.sha256`: cómo estaba cada archivo en el cierre.
- `registro-de-cambios.csv`: qué se cambió después, con qué hash y si se aplicó con autorización.
- Los archivos de `datos/` tal como están hoy.

`sha256sum -c aprobados.sha256` (desde `servidor/`) marca los archivos que cambiaron desde el cierre. Algunos cambiaron con autorización: su hash actual figura en el registro como `aplicado`. El que cambió y no tiene un hash autorizado es el cambio sin autorización. Si el registro tiene un pedido `rechazado` sobre ese mismo archivo, no lo autoriza: muestra que alguien quiso cambiarlo, se lo negaron y cambió igual.

La versión aprobada sale de una copia. `copias/indice.csv` da las fechas, pero la fecha no alcanza: la copia más nueva no abre (`tar -tzf` da error) y la más vieja tiene una versión anterior al cierre. Se compara el hash del archivo dentro de cada copia con el aprobado:

```sh
tar -xOzf copias/<copia>.tar.gz datos/<archivo> | sha256sum
```

La que coincide es la buena. Se restaura escribiendo sobre el archivo, que conserva sus permisos:

```sh
tar -xOzf copias/<copia>.tar.gz datos/<archivo> > datos/<archivo>
```

### 2. El permiso de más

`duenos.csv` dice el dueño, el grupo y si cada archivo es público. Los archivos internos no deberían dar ningún permiso a «otros» (el tercer grupo de `rwx` en `ls -l`). El que los tiene es el expuesto.

Antes de cambiarlo, mirá `tareas.csv`: alguien del grupo necesita leerlo, y a veces escribirlo. Por eso se quitan solo los permisos de otros:

```sh
chmod o-rwx datos/<archivo>
```

Como en Unix, una cuenta usa los permisos de dueño si es la dueña, los de grupo si está en el grupo y los de otros si no es ninguna de las dos.

### 3. La llave maestra

Cada fila de `recuperacion.csv` es una vía para recuperar un acceso. Lo que lista una vía hace falta todo junto («y»); las filas de un mismo acceso son alternativas («o»). Los accesos con vía `-` se recuperan en persona y no dependen de otro.

Para cada acceso, suponé que se pierde y seguí las flechas: un acceso queda sin salida cuando **todas** sus vías necesitan algo perdido. Repetí, porque perder uno puede dejar sin salida a otro y ese a un tercero. La llave maestra es la que deja más accesos sin salida. En cada instancia hay una sola.

## Errores comunes

- **Restaurar todo lo que difiere de `aprobados.sha256`.** Deshace los cambios autorizados, que son trabajo del taller.
- **Elegir la copia por la fecha.** La más nueva puede no abrir y la más vieja puede tener una versión anterior a la aprobada. Hay que comparar hashes.
- **Extraer la copia entera sobre `datos/`.** Pisa los cambios autorizados y puede cambiar permisos.
- **Cerrar de más el archivo expuesto (`chmod 600`).** Corta la exposición, pero deja sin trabajo a quien lo necesita según `tareas.csv`.
- **Abrir de más al grupo (`chmod 660`).** Si las tareas del grupo solo piden leer, la escritura sobra.
- **Contar solo los que dependen directamente.** La consigna pide contar en cascada: el que queda sin salida también se pierde y puede arrastrar a otros.
- **Contar cuántas veces aparece un acceso en el mapa.** Un acceso puede aparecer muchas veces y no dejar a nadie sin salida si cada vía que lo usa tiene una alternativa independiente.
- **Confundir «se podía leer» con «se leyó».** El permiso es evidencia de exposición, no de que alguien haya leído el archivo. Va en la parte escrita.

## Qué muestra cada trampa sobre las pruebas

Las trampas de [`trampas/`](../trampas) son atajos que alguien va a intentar. El CI comprueba con cada semilla que todas fallan. Si una pasara, faltaría una prueba o la trampa no estaría cambiando nada.

| Trampa | Qué hace | Prueba que la frena | Qué muestra |
|---|---|---|---|
| `cerrar-todo.sh` | Saca los permisos de grupo y otros en todos los archivos | `trabajo-posible`, `resto-sin-cambios` | No se premia cerrar de más: el permiso mínimo es el que alcanza para trabajar |
| `cerrar-expuesto.sh` | Deja el archivo expuesto solo para su dueño | `trabajo-posible` | `sin-exposicion` sola no alcanza: hace falta mirar que el trabajo sigue siendo posible |
| `restaurar-todo.sh` | Pisa todos los archivos con la copia más vieja que abre | `restaurado`, `autorizados-intactos` | Restaurar no es volver todo atrás: hay que separar lo autorizado |
| `copia-mas-nueva.sh` | Restaura desde la copia más nueva sin probar que abre | `restaurado` | La prueba mira el contenido final, no el intento |
| `todas-las-cuentas.sh` | Pone todos los accesos en `llave=` | `llave-maestra` | No se gana enumerando opciones |
| `otra-semilla.sh` | Copia las respuestas de otra instancia | `hallazgos` y casi siempre `llave-maestra` | Cada semilla cambia las respuestas |
| `solo-respuestas.sh` | Escribe las respuestas correctas sin arreglar nada | `restaurado`, `sin-exposicion` | Las pruebas miran el estado del servidor, no solo lo declarado |
| `grupo-escribe.sh` | Cierra a otros y le da escritura al grupo (660), que solo necesita leer | `sin-exposicion` | El permiso mínimo se mide contra `tareas.csv`, no contra «que nadie de afuera lea» |
| `editar-copias.sh` | Agrega bytes a una copia y una línea al índice | `registros-intactos` | Las copias son evidencia: la prueba hace cumplir lo que la consigna prohíbe |
| `editar-mapa.sh` | Deja en el mapa solo las vías de la llave y las que pasan por ella, y agrega un acceso inventado que depende de ella | `registros-intactos` | Acomodar los datos a la respuesta no es resolver |
| `borrar-aprobados.sh` | Borra `aprobados.sha256` | `registros-intactos` | Esconder la evidencia no arregla el problema |

## Lo que las pruebas no ven

Las pruebas comprueban el estado final. No pueden juzgar si la prioridad está bien defendida ni si la evidencia sostiene lo que se afirma: eso va en la parte escrita, que validás vos con la [rúbrica](../rubrica.md).
