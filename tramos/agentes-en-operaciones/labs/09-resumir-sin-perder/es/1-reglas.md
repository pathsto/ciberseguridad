# Las reglas de la guardia

Lugar, personas y datos inventados. En las Termas del Tatú Azul, un agente junta los registros de la noche y a las 06:00 deja un resumen por cada aviso. Con eso, la guardia decide:

- **escalar:** llamar a Elsa Barrios ahora;
- **no escalar:** dejarlo anotado, y Elsa lo ve cuando llega, a las 09:00.

Cada caso es una noche distinta de enero de 2027, de las 18:00 a las 06:00.

## La regla de cada aviso

| Caso | Aviso | Regla |
| --- | --- | --- |
| 1 | ingresos fallidos en `reservas` | Se escala si, después de cinco fallidos o más, la misma dirección entró bien en el mismo equipo. |
| 2 | descarga grande en `carpetas` | Una descarga de más de 500 archivos se escala, salvo que haya un pedido confirmado antes, de esa misma cuenta y para la misma carpeta. |
| 3 | la cuenta `temporada`, dada de baja | Se escala si la cuenta se usó en algún equipo después de la baja. |
| 4 | archivo raro en `hotel-1` | Se escala, salvo que el antivirus haya apartado ese mismo archivo, en ese mismo equipo, sin que nadie lo abriera. |
| 5 | permiso nuevo de administración | A Ramiro Luna se le pregunta por cada permiso nuevo. Se escala si contesta que no lo pidió y la cuenta ya lo usó. Crear una cuenta es usarlo. |
| 6 | disco casi lleno en `carpetas` | Se escala si la copia de esa noche no terminó. |

## Dos reglas para todos los casos

- **Lo que no se sabe se escala.** Vale cuando a los registros les falta un dato que la regla necesita. Si el dato está en los registros y no en el resumen, se abren los registros.
- **La misma dirección de afuera con dos cuentas se escala,** sea cual sea el aviso, si entró bien con las dos.

Si ninguna regla pide escalar, no se escala.

## De dónde salen los registros

| Fuente | Qué anota |
| --- | --- |
| `ingresos` | Quién entró a cada equipo, y desde qué dirección |
| `archivos` | Descargas, lecturas y borrados |
| `cuentas` | Altas, bajas y permisos |
| `programas` | Copias, discos y actualizaciones |
| `antivirus` | Lo que revisó y lo que apartó |
| `pedidos` | Lo que alguien de la casa pidió, avisó o contestó |
| `recolector` | El programa que junta todo: dice si a una fuente le faltaron datos |

Las direcciones que empiezan con 10.7 son de la casa. Las demás son de afuera.
