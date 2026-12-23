# Copias que se restauran

Caso ficticio. Un orquideario anota sus plantas en una base de datos. Con este laboratorio copiás la base mientras un programa escribe en ella, restaurás la copia en otra base y buscás qué falta. Tiene dos partes que no dependen una de la otra. Los datos son inventados.

## Parte de SQLite

Necesitás Python 3.8 o posterior y Bash. La consola `sqlite3` (3.27 o posterior) es opcional. No usa la red ni permisos especiales.

```sh
cd tramos/datos/labs/14-copias-que-se-restauran
bash preparar.sh
python3 orquideas.py usar
```

`preparar.sh` crea `trabajo/`, con `orquideario.db` y las cuatro bases de `trabajo/sidreria/`. `usar` es el programa del orquideario: se detiene en tres momentos y espera Enter mientras vos copiás desde **otra** terminal.

Para correr SQL, con la consola o con Python:

```sh
sqlite3 -readonly -list trabajo/copia-1.db < mirar.sql
python3 orquideas.py correr trabajo/copia-1.db mirar.sql
```

`correr` acepta un archivo `.sql` o el texto de la instrucción entre comillas.

Para revisar tus copias:

```sh
bash check.sh
```

- **`bien`**: `copia-1.db` y `restaurada.db` tienen el contenido y las reglas del momento 1, y no las puede abrir nadie que no pueda abrir la original. `orquideario.db` está como la dejó el programa.
- **`MAL`**: dice qué encontró. Sale con 1.

No importa con qué orden hiciste cada copia. No revisa el caso de la sidrería ni sabe si entendiste qué se perdería.

Sin Bash, `python3 orquideas.py nueva` y `python3 orquideas.py revisar` hacen lo mismo que los dos scripts. En Windows el comando puede ser `py`, y ahí no se comparan los permisos de los archivos. En PowerShell no funciona `<`: usá `correr`.

## Parte de PostgreSQL

Va en una máquina virtual tuya con Debian, con el paquete `postgresql` y tu cuenta común.

```sh
bash postgres/servidor.sh iniciar
. trabajo/pg/entorno
```

`servidor.sh` arma dos servidores con tu cuenta, `origen` y `nuevo`, dentro de `trabajo/pg/`. **No abren puertos** y no tocan el servidor que instala Debian. Dejan entrar con cualquier rol sin contraseña, porque solo se llega a ellos por una carpeta de `/tmp` que abre tu cuenta: no copies esa configuración en un servidor real.

`entorno` vale para la terminal donde lo cargás. Define `$ORIGEN`, `$NUEVO` y el rol administrador, `postgres`.

```sh
bash check.sh postgres
bash postgres/servidor.sh parar
```

El primero compara la base `ensayo2` del servidor nuevo con lo que tenía `orquideario` al copiarla: filas, restricciones, dueños, permisos, roles y quién puede entrar. El segundo apaga los dos servidores y conserva los datos. Después de reiniciar la máquina, `iniciar` los vuelve a encender y hay que cargar `entorno` otra vez.

`postgres/salidas.txt` tiene las salidas de toda la parte, corridas con PostgreSQL 16, para quien no tenga la máquina virtual. Con PostgreSQL 17, el de Debian 13, la lista de permisos del dueño muestra una letra más, `m`.

## Empezar de nuevo

Apagá los servidores, si los usaste, mové `trabajo/` a otro lugar y corré `preparar.sh`.

## Mantenimiento

`bash probar.sh` resuelve las dos partes en una carpeta temporal, prueba copias que no tienen que pasar y compara la parte de PostgreSQL con `postgres/salidas.txt`. `postgres/resolver.sh` es esa resolución: no lo abras antes de terminar. Sin PostgreSQL, `probar.sh` avisa que esa parte no se probó; en el CI, falla.
