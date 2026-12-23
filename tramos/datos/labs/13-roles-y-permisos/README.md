# Roles y permisos en PostgreSQL

Una base chica de PostgreSQL con cuatro roles, para dar permisos y probar cada uno entrando con ese rol. Los casos son ficticios.

Hace falta una máquina virtual Linux propia, con permiso para usar `sudo`. Está probado con Debian 13 y PostgreSQL 17. Todo queda adentro de esa máquina: PostgreSQL atiende solo conexiones locales. No lo corras en un servidor que use otra persona ni en uno que tenga datos que te importen: crea roles y una base.

**Sin máquina virtual**, los archivos de `salidas/` alcanzan para la vía que da la práctica. Son lo que muestran estos mismos programas.

## Preparar

Desde la raíz de tu copia del camino:

```sh
sudo apt install postgresql
cd tramos/datos/labs/13-roles-y-permisos
bash preparar.sh
```

`preparar.sh` no toca PostgreSQL. Crea `trabajo/`, que no se sube al repositorio:

- `roles.sql`: los cuatro roles, cada uno con una contraseña al azar, y la base `mapoteca`;
- `claves`: esas contraseñas, en el formato que `psql` sabe leer. Solo lo lee tu cuenta;
- `entorno.sh`: a dónde conectarse y dónde están las contraseñas;
- `permisos.sql`: el archivo que completás vos.

Después, una vez:

```sh
sudo -u postgres psql -X -v ON_ERROR_STOP=1 < trabajo/roles.sql
source trabajo/entorno.sh
psql -X -v ON_ERROR_STOP=1 -U propietario -f tablas.sql
```

Si abrís otra terminal, repetí `source trabajo/entorno.sh`.

## Usar

```sh
psql -X -U agente
bash intentar.sh agente "SELECT * FROM pedidos"
psql -X -v ON_ERROR_STOP=1 -1 -U propietario -f trabajo/permisos.sql
bash check.sh
```

- **`psql -X -U agente`** entra a mano con ese rol. `\q` sale. `-X` deja de lado tu configuración personal.
- **`intentar.sh`** entra con un rol, prueba una instrucción, muestra el código de la respuesta y deshace lo que haya cambiado.
- **La tercera línea** aplica tus permisos. La podés repetir.
- **`check.sh`** entra con los cuatro roles y prueba todas las celdas de la tabla, las que tienen que andar y las que tienen que fallar. Dice `bien` por cada celda, o `MAL` con el intento que no dio lo que pide la regla, y sale con 1. Si no puede entrar con un rol, lo dice y sale con 2: eso no habla de los permisos.

`check.sh` tiene adentro la tabla resuelta: escribí la tuya antes de leerlo. No revisa la parte 5.

## Para empezar de nuevo

`limpiar.sql` borra la base `mapoteca` y los roles `propietario`, `aplicacion`, `lectura` y `agente`. Leelo antes: si usás esos nombres para otra cosa en el mismo PostgreSQL, no lo corras. PostgreSQL no borra un rol que sea dueño de algo en otra base.

```sh
sudo -u postgres psql -X < limpiar.sql
```

Después mové `trabajo/` a otro lugar y volvé a «Preparar». Si solo querés las tablas como al principio, corré `tablas.sql` otra vez: también borra la vista y los permisos, así que después aplicá `permisos.sql`.

## Mantenimiento

`bash probar.sh` arma un PostgreSQL temporal con un usuario común, hace la práctica, prueba lo que afirma la clase y le da al verificador respuestas buenas y malas. Compara las salidas con las de `salidas/` y con las de las páginas. Escucha solo en `localhost`, en un puerto al azar, y al final borra todo. Necesita el servidor de PostgreSQL instalado.

El `Dockerfile` es para el CI: hace lo mismo en Debian 13, y además recorre la práctica sobre la instalación que deja `apt`, con `sudo` y sin cambiarle la configuración. Para estudiar no hace falta.
