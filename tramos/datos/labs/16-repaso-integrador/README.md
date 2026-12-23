# Una base con varias fallas

La base de un taller de sombreros, ficticio, que trae varias fallas: en los datos, en los permisos y en la copia. Hay que encontrarlas, repararlas y comprobar que lo demás sigue andando.

**Dónde corre.** La parte de SQLite, en cualquier computadora con Python 3.8 o más nuevo y SQLite 3.35 o más nuevo, sin instalar nada. La de PostgreSQL, en tu máquina virtual con Debian 13 y tu cuenta común, con los paquetes `postgresql` y `python3`. El servidor vive en `trabajo/`, no abre puertos y no usa el que instala Debian. Deja entrar con cualquier rol sin contraseña: sirve para practicar, porque solo llega tu cuenta, y no para guardar algo real.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/16-repaso-integrador
bash preparar.sh
```

| Comando | Qué hace |
| --- | --- |
| `bash preparar.sh 2` | Arma otra base, con otras fallas. Sin número, la 1. El mismo número da siempre lo mismo |
| `python3 sombreros.py correr trabajo/sombrereria.db "SELECT * FROM fieltros"` | Corre una consulta, o un archivo `.sql`. Si algo falla, deshace la transacción |
| `python3 sombreros.py usar` | Prueba siete cosas de todos los días en una copia en memoria: la base no cambia |
| `bash servidor.sh iniciar` y `parar` | Prende y apaga el PostgreSQL de práctica, con la misma base. Los datos quedan |
| `. trabajo/entorno` | En cada terminal: hace que `psql` entre a ese servidor |
| `bash intentar.sh agente "SELECT * FROM fieltros"` | Prueba una instrucción con ese rol, muestra su código y la deshace |
| `python3 sombreros.py usar postgres` | Prueba dieciséis tareas, cada una con el rol que la necesita, y las deshace |
| `bash check.sh` | Revisa `trabajo/dictamen.txt`, la base de SQLite y las siete cosas de todos los días. En Windows sin Bash, `py sombreros.py revisar` |
| `bash check.sh postgres` | Revisa los datos, los permisos de cada rol y que `ensayo2` sea igual a `sombrereria` |

`check.sh` escribe un renglón por prueba, con **`bien`**, **`MAL`** o **`falta`**, y sale con 0 solo si está todo. No revisa la lista de OWASP, tus explicaciones ni el informe.

En `trabajo/` escribís vos en `reparar.sql`, `permisos.sql` y `dictamen.txt`. `original.db` es la base sin tocar: para empezar de nuevo, copiala sobre `sombrereria.db`. Para otra base, apagá el servidor, mové `trabajo/` a otro lugar y corré `preparar.sh` con otro número.

**No abras antes de resolver:** `sombreros.py`, `servidor.sh`, `trabajo/pg/` ni `mantenimiento/`. Ahí están las fallas o las soluciones.

## Sin la máquina virtual

`guardado/1/` y `guardado/2/` tienen las salidas de PostgreSQL de esas dos bases, con el comando arriba de cada una:

Se guardaron de una corrida de este laboratorio con PostgreSQL 16. En Debian 13, que trae el 17, el dueño tiene en `1-permisos.txt` una letra más, la `m`; lo demás es igual.

- `1-permisos.txt`: roles, dueños y permisos.
- `2-intentos.txt`: once intentos, antes de reparar.
- `3-copia.txt`: la restauración de la copia y su comparación.
- `4-despues.txt`: todo lo anterior después de reparar. Tiene la solución de los permisos: abrilo al final.

## Para quien mantiene la clase

`bash probar.sh` resuelve la práctica con ocho bases y prueba reparaciones que tienen que fallar. Necesita PostgreSQL y no usa `sudo`. También compara `guardado/` con lo que da la práctica: si cambia el programa, esas salidas se toman del registro del CI. El `Dockerfile` es para el CI.
