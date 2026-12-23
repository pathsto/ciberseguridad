# Un registro de cambios en PostgreSQL

Una base propia y temporal, con tres roles, donde se crea un registro de auditoría, se trata de alterarlo y se reconstruye un valor anterior. El caso, una guardería de bonsáis, es ficticio.

**Dónde corre:** en tu máquina virtual con Debian 13, con tu usuario común. Los únicos paquetes que hacen falta son `postgresql` y `python3`. La base vive en `trabajo/`, no abre ningún puerto y no usa la que instala Debian. Deja entrar con cualquier rol sin contraseña: sirve para practicar, porque solo tu usuario llega a ella, y no para guardar nada de verdad.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/15-registros-de-auditoria
bash preparar.sh
```

| Orden | Qué hace |
| --- | --- |
| `bash base.sh registro` | Crea la tabla `cambios`, la función y el trigger de `registro.sql`, como `duena` |
| `bash base.sh entrar app` | Abre la consola con ese rol: `duena`, `app`, `agente` o `postgres`. Se sale con `\q` |
| `bash base.sh entrar app < pasos/1-app.sql` | Corre un archivo con ese rol y muestra cada orden |
| `bash base.sh ronda` | Arma la base `ronda`: cambios al azar, un reclamo y una copia de antes, en `trabajo/ronda/` |
| `bash base.sh entrar duena ronda` | Abre la consola en esa base |
| `bash base.sh apagar` y `encender` | La base queda como estaba |
| `bash check.sh` | Prueba el registro con cada rol y revisa `trabajo/ronda/respuestas.txt` |

`check.sh` muestra una línea por prueba, con **`bien`**, **`MAL`** o **`falta`**, y sale con 0 solo si está todo bien. No deja cambios en los árboles ni en el registro, aunque sí gasta números de `cambios`: después de correrlo vas a ver un salto. No revisa las partes 1 y 5 ni lo que escribiste para Haydée.

Para empezar de nuevo, `bash base.sh apagar`, mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez. Para otra ronda, mové solo `trabajo/ronda/`.

## Sin la máquina virtual

- `guardado/sesiones.txt`: todas las órdenes de las partes 2 y 3, con sus resultados. Abrilo después de escribir tus predicciones.
- `guardado/variantes.txt`: qué pasa si a la función se le cambia una sola cosa.
- `guardado/ronda/`: una ronda completa para la parte 4. Se revisa con `python3 revisar.py guardado/ronda`, en cualquier sistema con Python 3.8 o más nuevo.

Son salidas de verdad, guardadas de una corrida de este laboratorio con PostgreSQL 16.

## Mantenimiento

`bash probar.sh` hace la práctica completa en una carpeta temporal, con un PostgreSQL que arma y borra, sin sudo y sin puertos. Comprueba que las salidas guardadas sean las que da la práctica, salvo la hora. No toca `trabajo/`. En el CI corre dos veces: con el PostgreSQL 16 de la máquina y, por el `Dockerfile`, con el 17 de Debian 13. Quien estudia no necesita Docker.
