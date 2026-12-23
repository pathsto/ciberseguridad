# Compará tu razonamiento

## Inventario de referencia: taller ficticio

Este ejemplo supone que hay un solo local. Un día sin recibir pedidos causa una pérdida seria, pero revelar todos los domicilios pondría a las familias en peligro grave. Los niveles dependen de esos supuestos. C es confidencialidad, I integridad y A disponibilidad.

| Activo y familia | Ubicación y recuperación | C | I | A |
|---|---|---|---|---|
| Pedidos, información | Registro en línea; copia de esta mañana en la computadora y de ayer en disco | Moderado: expone compras | Moderado: se prepararían pedidos equivocados | Moderado: se frena el reparto |
| Tarifario, información | Original en pantalla; duplicado vigente en papel | No aplica: público | Moderado: ventas a pérdida | Bajo: queda el papel |
| Domicilios, información | Libreta sin copia | Alto: expone hogares | Alto: pone en peligro al repartidor | Moderado: hay que volver a pedirlos |
| Costos, información | Planilla local y duplicado en disco | Moderado: revela márgenes | Moderado: presupuestos erróneos | Bajo: se puede esperar |
| Correo, cuenta | En línea; contraseña y aplicación del teléfono | Moderado: expone mensajes | Alto: avisos de pago falsos podrían vaciar la caja | Moderado: se pierden pedidos |
| Agenda, cuenta | En línea; correo o código aparte | Moderado: expone horarios privados | Moderado: turnos duplicados | Bajo: hay impresión vigente |
| Teléfono, dispositivo | En el local; se reemplaza el equipo, no la aplicación | Moderado: expone mensajes | Moderado: pierde confiabilidad la agenda local | Moderado: bloquea el correo |
| Computadora, dispositivo | Mostrador; equipo de repuesto | Moderado: guarda compras | Moderado: podría falsear pedidos | Bajo: se usa el repuesto |
| Disco de backup, dispositivo | Armario; nueva copia si queda el original | Moderado: expone compras | Moderado: restauración errónea | Bajo: originales operativos |
| Conexión a internet, servicio | Local; datos móviles alternativos | Moderado: expone hábitos de uso | Moderado: configuración indebida desvía consultas | Bajo: hay alternativa |
| Asistente, servicio | Conexión al correo; requiere nueva autorización | Moderado: expone mensajes | Moderado: un resumen falso cambia pedidos | Bajo: se lee a mano |
| Confianza de clientes, reputación | Comunidad; sin restauración automática | No aplica: opinión pública | Moderado: reseñas falsas dañan ventas | Bajo: si no se ven reseñas quedan referencias personales |

## Dependencias y decisión del mismo caso ficticio

- Agenda → correo **o** código independiente. Pedidos en línea → correo. Correo → contraseña **y** aplicación del teléfono. Asistente → autorización del correo.
- El correo es una llave maestra. En «el correo permite recuperar la agenda», esperaba perder ambos accesos al tachar el correo. Sin embargo, el código independiente permite recuperar la agenda. Para los pedidos en línea no queda otra vía: la copia local no devuelve el acceso. No hay ciclo en estas flechas: ninguna vuelve al punto de partida. No conozco otra vía para reconstruir la libreta.
- Un correo con instrucciones engañosas podría inducir al asistente a enviar avisos falsos. Para proteger la integridad de las comunicaciones, conservaría solo la lectura de la carpeta necesaria y quitaría el envío. Comprobaría en el listado de permisos del caso que ya no figura esa acción. Queda el riesgo de que el resumen sea incorrecto.

## Evidencia en el taller ficticio

- `sha256sum -c SHA256SUMS` (o `shasum -a 256 -c SHA256SUMS`) contrasta los hashes. Una discrepancia en un archivo legible, bajo los supuestos del caso, evidencia un cambio, no su autor ni el campo alterado.
- Para comparar, si fuera `costos.csv`, usaría `cat costos.csv` y `tar -xOzf copias/costos.tar.gz`. Reemplazá ambos nombres por los tuyos. Si esa copia falla, no deduzcas el valor anterior a partir del hash.
- `ls -l *.csv`: el CSV con `-rw-r--r--` habilita lectura extra en su modo. No demuestra divulgación efectiva.
- `tar -tzf copias/costos.tar.gz` y el equivalente para las otras dos copias permiten ubicar la que no se puede listar. El problema de disponibilidad afecta a la copia, no necesariamente al original.

Antes de correr `check.sh` esperaba que coincidieran los tres nombres, porque elegí cada uno por una prueba distinta. Si se confirma, eso no identifica a la persona responsable. Si no, revisaría qué copias probé y si transcribí bien las extensiones.

Los nombres cambian según el sorteo. La comprobación automática no evalúa tus conclusiones. Consultá [sha256sum](https://man7.org/linux/man-pages/man1/sha256sum.1.html) para los hashes y [tar](https://man7.org/linux/man-pages/man1/tar.1.html) para extraer a la salida estándar.
