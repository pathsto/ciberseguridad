# Dónde quedó la clave y quién pudo verla

## Una clave que habla por el taller

Caso ficticio, el mismo de toda la clase. Un taller repara teléfonos. Para avisar que un equipo está listo, le pide a un servicio de afuera que mande un mensaje. El servicio acepta el pedido solo si trae una **clave** (*API key*): un texto largo, hecho al azar.

La clave no es la contraseña de una persona. Identifica a un programa, y **quien la tenga puede pedir como si fuera el taller**. El servicio no ve quién la manda. Por eso es un **secreto**.

El taller tiene cuatro claves del mismo servicio, y las cuatro se escaparon por lugares distintos:

| Dónde quedó | Quién pudo verla |
| --- | --- |
| En el código | Quien pueda leer el repositorio, o tenga una copia |
| En un archivo borrado en un commit anterior | Los mismos: la versión vieja sigue guardada |
| En el JavaScript de la página | Quien pueda abrir ese archivo en el sitio, aunque nunca haya visto el repositorio |
| En el registro, el archivo donde el programa anota lo que hace | Quien pueda leer ese archivo, o los lugares adonde se copie |

**La pregunta es quién pudo verla, no quién la vio.** Casi nunca queda anotado quién leyó un archivo. Entonces se trabaja con lo posible.

La tercera fila es la que más se pasa por alto. El repositorio puede ser privado, y el JavaScript igual se manda al navegador de cada visitante. Achicar el archivo o cambiarles el nombre a las variables no la esconde: el navegador necesita la clave para usarla, y lo que el navegador tiene lo puede leer quien lo maneja.

## Tres búsquedas, porque Git guarda en tres lugares

**Git** guarda versiones de una carpeta. Cada versión guardada es un **commit**, y todos juntos son la **historia**. Borrar un archivo y hacer un commit crea una versión sin él. Las anteriores no cambian.

Para buscar hace falta un texto conocido. Las claves de este servicio empiezan todas con `tlr_`: ese es su **prefijo**.

**1. En los archivos de hoy.** `git grep` busca en los archivos que Git sigue. `-n` agrega el número de renglón.

```sh
git grep -n "tlr_"
```

**2. En la historia.** `git log` lista commits. Con `-S` y un texto, deja solo los que cambiaron **cuántas veces aparece** ese texto en un archivo. `--all` mira todas las ramas, `--oneline` usa un renglón por commit y `--name-status` dice qué archivo se agregó (`A`), cambió (`M`) o borró (`D`).

```sh
git log --all --oneline --name-status -S"tlr_"
```

Tiene un punto ciego: si un commit cambia una clave por otra, la cantidad queda igual y `-S"tlr_"` no lo muestra. Para eso está `-G`, que muestra los commits donde alguna línea agregada o quitada contiene el texto.

**3. En lo que Git no guarda.** El archivo `.gitignore` nombra lo que Git no tiene que seguir: registros, bases, configuración de cada máquina. Las dos búsquedas de arriba no lo miran. Esta sí:

```sh
git grep -n --untracked --no-exclude-standard "tlr_"
```

`--untracked` suma los archivos que Git no sigue, y `--no-exclude-standard`, también los que ignora.

## Un caso resuelto

Caso ficticio. Una ludoteca presta juegos de mesa. Su repositorio es privado y lo leen tres personas. Usa un servicio de mapas cuyas claves empiezan con `mpa_`. La primera búsqueda da un resultado:

```text
sitio/mapa.js:4:const CLAVE = "mpa_…";
```

La segunda da tres commits. Uno agregó `sitio/mapa.js`. Los otros dos cambiaron `prestamos.py`, donde hoy no hay ninguna clave. La tercera no agrega nada.

1. **¿Cuántas claves hay?** No se sabe todavía. Con `git show` y el número de los dos commits de `prestamos.py` se ve qué pasó: uno agregó otra clave, distinta, y el otro la sacó.
2. **¿Quién pudo ver la de `mapa.js`?** Cualquiera que haya abierto la página del mapa. Que el repositorio sea privado no la protege.
3. **¿Quién pudo ver la de `prestamos.py`?** Las tres personas, y quien haya podido leer alguna de sus copias.
4. **¿Y si la tercera búsqueda no da nada?** En esta máquina no hay más. El servidor donde corre el sitio tiene su propio registro, y ahí nadie buscó.

> **Fuente:** que los datos siguen en los clones y en las copias de un repositorio, adaptado de «Acerca de la exposición de datos confidenciales» en [Eliminación de datos confidenciales de un repositorio](https://docs.github.com/es/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), de GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen y ejemplos propios. Qué hace cada opción, de las páginas de [git log](https://git-scm.com/docs/git-log), [git grep](https://git-scm.com/docs/git-grep) y [gitignore](https://git-scm.com/docs/gitignore), del proyecto Git; solo se enlazan. Los casos son propios.
