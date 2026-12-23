# Un cambio por vez, con Git · práctica local

Para la clase 3 de Desarrollo de software y web. Casos ficticios: las páginas de una cooperativa de vivienda, la cartelera de una ludoteca y los archivos de una huerta. Todo pasa en carpetas de tu computadora: no hay servidor, ni red, ni cuentas, ni `sudo`.

Necesitás Git 2.28 o más nuevo, Python 3.10 o más nuevo y Bash. Fijate con `git --version` y `python3 --version`.

## Qué hay

| Archivo | Qué hace |
| --- | --- |
| `preparar.sh` | Crea `trabajo/` con tres repositorios. No pisa una carpeta empezada. |
| `check.sh arreglos` | Dice qué falta en la historia de `trabajo/arreglos`, las partes 2 a 5. |
| `check.sh ludoteca` | Lo mismo con `trabajo/ludoteca`, la parte 6. |
| `cambios.py` | El programa que crea y revisa. Los otros dos lo llaman. |
| `paginas/` | De dónde salen los archivos de la cooperativa. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

| Repositorio de `trabajo/` | Para qué |
| --- | --- |
| `arreglos` | Las páginas de la cooperativa, con tres cambios mezclados sin guardar |
| `ludoteca` | La historia que guardó otra persona |
| `huerta` | El ejemplo de las lecturas, para probar las notas del error plantado sobre una copia |

`preparar.sh` no cambia la configuración de Git de tu usuario. En cada uno de los tres repositorios deja una identidad inventada, «Persona de práctica», para que el primer commit no se frene si nunca configuraste la tuya. También apaga ahí las firmas y los controles automáticos que pudieras tener. En tus propios proyectos vas a usar tu nombre: `git config --global user.name "…"` y `git config --global user.email "…"`.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
cd trabajo/arreglos
git rev-parse --show-toplevel
git status
```

La tercera orden tiene que terminar en `trabajo/arreglos`. Si termina en otra cosa, estás en otro repositorio. Para revisar, volvé a esta carpeta:

```sh
bash check.sh arreglos
```

## Si algo falla

- **No tengo Git.** En Debian y Ubuntu está en el paquete `git`. En macOS lo ofrece el sistema la primera vez que corrés `git`. Para Windows, el instalador de [git-scm.com](https://git-scm.com/downloads) trae también Git Bash, una terminal donde sirven todas las órdenes de la clase.
- **No tengo Bash.** Usá `python3 cambios.py preparar`, `python3 cambios.py revisar arreglos` y `python3 cambios.py revisar ludoteca`. En Windows, el comando puede llamarse `py`. En PowerShell, creá `.gitignore` con el editor y no con `echo`: algunas versiones lo escriben en un formato que Git no lee.
- **«Hace falta Git 2.28».** Es de 2020. Actualizalo con el mismo método con que lo instalaste.
- **`not a git repository`.** Estás en otra carpeta. Entrá a `trabajo/arreglos` o a `trabajo/ludoteca`.
- **«Estás en la rama …, y se revisa main».** Corré `git switch main` en ese repositorio.
- **Quiero empezar de nuevo.** Cambiale el nombre a `trabajo/` y prepará otra vez.

## Qué mira el verificador y qué no

Mira los commits de `main` uno por uno: qué motivo toca cada uno, si los contactos aparecen en alguna rama, si el color cambió y volvió entero, si Terraza llegó desde una rama y si algo cambió sin que nadie lo pidiera. Acepta otro orden, otros mensajes y otras formas de deshacer. No sabe si tus mensajes explican el motivo, ni si miraste `git diff --staged` antes de guardar.

## Mantenimiento

`bash probar.sh` trabaja en carpetas temporales. Corre los ejemplos de las lecturas, resuelve la práctica, prueba las nueve notas del error plantado y comprueba que `check.sh` acepte otras respuestas válidas y rechace las que no cumplen. Sus partes corren a la vez; `bash probar.sh lecturas` corre una sola, y también están `practica`, `validas` e `invalidas`. La cartelera resuelta está guardada como huella en `cambios.py`: alcanza para comparar y evita leer la respuesta sin querer.
