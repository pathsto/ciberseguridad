# Dos sesiones a la vez

Una base de PostgreSQL propia, con dos consolas para usar en paralelo. Los datos son de un grupo ficticio de espeleología. La base se crea con tu usuario dentro de `trabajo/`, no usa `sudo` y no abre puertos de red: las consolas se conectan por un archivo especial en `/tmp` al que solo llega tu usuario.

Hace falta Linux con PostgreSQL, Bash y Python 3. En Debian: `sudo apt install postgresql python3`. Usalo en tu máquina virtual. Si no la tenés, leé las transcripciones de `guardado/`.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/10-dos-sesiones
bash preparar.sh
bash base.sh arrancar
```

- `bash preparar.sh` crea los dos archivos para tus correcciones: `trabajo/1-condicion.sql` y `trabajo/2-bloqueo.sql`.
- `bash base.sh arrancar` crea la base la primera vez y la enciende.
- `bash base.sh consola A`, y `consola B` en otra ventana, abre una sesión. Se sale con `\q`.
- `bash base.sh de-nuevo` vuelve las tablas al principio. No puede hacerlo si quedó una transacción abierta: cerrala con `ROLLBACK;`.
- `bash base.sh apagar` la apaga y cierra las consolas. Los datos quedan. Hacelo antes de apagar la máquina.

El prompt dice en qué estado está la ventana: `A>` espera una orden, `A*>` tiene una transacción abierta, `A!>` tuvo un error dentro de la transacción y solo acepta `ROLLBACK;`. Si termina en `..>`, falta el punto y coma.

Para comprobar tus correcciones:

```sh
bash check.sh
```

Crea una base aparte, abre dos sesiones, hace de programa del mostrador y borra todo al terminar. No toca la tuya.

- **`bien`**: con uno, tres y ningún taladro, y con la primera sesión cancelando, se prestó lo que había. Tu instrucción puede ser distinta de la de la solución.
- **`MAL`**: dice en qué caso y qué pasó. Sale con 1.
- **Otro mensaje**: no pudo probar, porque falta PostgreSQL o un archivo. Sale con 2.

`check.sh` no revisa el cupo de la parte 6 ni sabe si entendiste por qué una sesión espera.

Para borrar todo, apagá la base y borrá la carpeta `trabajo/`. Antes, guardá en otro lugar los archivos que quieras conservar.

## Las transcripciones

Cada archivo de `guardado/` es una corrida de verdad. `sesiones.py` escribe cada orden en una de dos consolas, en el orden del guion, y copia lo que muestran. Las líneas que empiezan con `---` y «(no responde: queda esperando)» las agrega el programa: esto último, cuando PostgreSQL informa que esa sesión espera a otra.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal, prueba correcciones que valen y errores comunes, comprueba lo que afirma la clase y vuelve a correr los guiones: tienen que dar lo mismo que `guardado/`. Con el `Dockerfile`, el CI repite todo con el PostgreSQL de Debian 13. Quien estudia no necesita Docker.
