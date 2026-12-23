# Contar y resumir por grupos

Una base de datos chica en SQLite y un programa corto en Python que comprueba tus consultas. No abre conexiones, no necesita permisos de administrador y no cambia nada fuera de `trabajo/`. El taller, las personas y los registros son ficticios.

Hace falta Python 3.7 o más nuevo. Para escribir consultas en el momento, además, la consola de SQLite (`sqlite3`). Para `preparar.sh` y `check.sh`, Bash.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/05-contar-y-resumir
python3 taller.py preparar
sqlite3 -readonly -box -nullvalue NULL trabajo/taller.db
```

`preparar` crea en `trabajo/` la base y un archivo por pedido. Con `-readonly`, la consola no deja cambiar la base. Adentro de la consola, `.tables` muestra las tablas, `.read trabajo/por-cuenta.sql` corre un archivo y `.quit` sale.

| Tabla | Una fila es… |
| --- | --- |
| `visitas` | una visita a una torre |
| `repuestos` | una pieza que se cambió en una visita |
| `intentos` | un intento de entrar al sistema |
| `permisos` | un área que una cuenta puede abrir |
| `rechazos` | uno o más rechazos de una misma tarjeta en un mismo minuto; `veces` dice cuántos |
| `turnos` | un turno en el que trabaja una persona |

Para comprobar una consulta, o las seis:

```sh
python3 taller.py comprobar por-cuenta
bash check.sh
```

El programa no mira cómo está escrita la consulta. Cuenta las filas con Python, sin SQL, y compara el resultado. Lo hace con los datos de la clase y después con otros, distintos en cada corrida.

- **`bien`**: los dos resultados coinciden. Si son las seis, sale con 0.
- **`MAL`** con `no tendría que salir` o `faltan … filas`: la consulta corre y contesta otra cosa. Sale con 1. Si dice que con los datos de la clase da bien y con otros no, abrí `trabajo/otra.db` con la consola y buscá qué fila cuenta distinto.
- **`MAL`** con `SQLite no pudo correr la consulta` o `todavía no tiene una consulta`: revisá el archivo. Sale con 2.

Sin la consola, escribí la consulta en un archivo y corré `python3 taller.py consulta trabajo/prueba.sql`. En Windows el comando puede ser `py` en lugar de `python3`.

Para empezar de nuevo, mové `trabajo/` a otro lugar y corré `preparar` otra vez.

## Mantenimiento

`bash probar.sh` resuelve los seis pedidos en una carpeta temporal, repite las cuentas que citan las lecturas y la solución, prueba otras consultas válidas y comprueba que cada error previsible dé su aviso. Si hay consola, prueba también los comandos de la práctica. No toca `trabajo/`.
