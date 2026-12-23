# Un programa que pasa su prueba y no protege

Caso ficticio. Un taller que funde campanas recibió un programa que guarda copias cifradas de su cuaderno. Trae una prueba, que pasa, y cinco fallas de uso. Acá escribís las pruebas que faltan y después lo corregís. Todo queda en tu computadora: ninguno de los programas abre conexiones.

**`entrega/copias.py` tiene fallas a propósito. No lo uses para proteger nada.**

Necesitás Python 3.9.2 o posterior y conexión para instalar una biblioteca. No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `entrega/copias.py` | El programa con fallas. Lo corregís en tu copia, `trabajo/copias.py`. |
| `entrega/pruebas.py` | La única prueba que trae. Las tuyas van en `trabajo/pruebas.py`. |
| `entrega/cuaderno.txt` | El cuaderno inventado. |
| `cambiar_byte.py` | Cambia un bit de una copia, sin usar la clave. |
| `crear_clave.py` | Crea `trabajo/clave.txt` con una clave nueva. No pisa una que ya exista. |
| `publicados.py` | Pasa por tu programa los 81 casos de Wycheproof. |
| `comprobar.py` | Prueba tus pruebas y tu programa. `check.sh` lo llama por vos. |
| `wycheproof/` | Los casos publicados, su licencia y de dónde salen. |

`probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Instalar

Se hace una sola vez, desde esta carpeta. En Linux o en una Mac:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv/bin/python -c "import cryptography; print(cryptography.__version__)"
cp -r entrega trabajo
```

En Windows, con PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv\Scripts\python -c "import cryptography; print(cryptography.__version__)"
cp -r entrega trabajo
```

El tercer comando muestra la versión: tiene que ser 48.0.1 o posterior.

## Usarlo

```sh
.venv/bin/python trabajo/pruebas.py
.venv/bin/python trabajo/copias.py guardar 2026-11-03
.venv/bin/python cambiar_byte.py trabajo/copia-2026-11-03.json
.venv/bin/python trabajo/copias.py restaurar 2026-11-03
.venv/bin/python publicados.py
.venv/bin/python comprobar.py pruebas
.venv/bin/python comprobar.py
```

En Windows escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`. Lo demás es igual. `bash check.sh` hace lo mismo que el último comando.

Con el programa sin corregir, `restaurar` deja vacío `trabajo/cuaderno.txt` si la copia fue alterada. Es parte de la demostración: se recupera con `cp entrega/cuaderno.txt trabajo/`.

## Qué mira el verificador

- **Tus pruebas:** tienen que pasar con un programa sin las cinco fallas, y alguna tiene que fallar con cada programa al que le dejó una sola. Los renglones de «dato» informan y no cuentan como error.
- **Tu programa:** usa las funciones por su nombre, así que no cambies cómo se llaman, qué reciben ni los campos `nonce`, `cifrado` y `salt` de la copia. `abrir` tiene que terminar en un error si algo no coincide, y `leer_clave` tiene que leer `clave.txt`, al lado del programa.

Trabaja sobre copias en una carpeta temporal: no toca tus archivos ni tu clave.

## Si algo falla

- **`ensurepip is not available`**: en Debian y Ubuntu falta un paquete. Instalalo con `sudo apt install python3-venv`, borrá la carpeta `.venv` y empezá de nuevo.
- **`No matching distribution found`**: no hay un instalador listo para tu Python o tu sistema. Mirá `python3 --version`: hace falta 3.9.2 o posterior. Si es ese o más nuevo, probá `.venv/bin/python -m pip install --upgrade pip` y repetí la instalación.
- **Un error de conexión**: `pip` descarga la biblioteca de internet. Probá con otra red.
- **`No module named 'cryptography'`**: corriste el programa con otro Python. Usá el de `.venv`.
- **`can't open file` o `No such file or directory`**: la terminal está en otra carpeta. Volvé a esta con `cd`.
- **`KeyError: 'salt'`**: esa copia con frase se hizo antes de corregir, o falta guardar el salt en la copia.
- **`InvalidTag` con una copia que nadie tocó**: se hizo con otra clave. Pasa con las copias viejas después de cambiarla.
- **Un error largo después de tocar un archivo**: leé la última línea, que dice qué pasó, y el número de línea que aparece justo antes. Si no lo encontrás, copiá de nuevo ese archivo desde `entrega/` y empezá otra vez.
- **No se pudo instalar**: hacé la práctica con las salidas guardadas, que están al final de la consigna.

## Borrar todo

Al terminar, borrá la carpeta `.venv`. La biblioteca estaba ahí adentro y no queda nada instalado en el sistema. `trabajo/` es tuya: guardala si querés conservar tu solución.

## Mantenimiento

`bash probar.sh` instala la biblioteca con el mismo comando en una carpeta temporal, hace la práctica de punta a punta y la repite con la 48.0.1, la versión más vieja que admite la clase. Prueba también programas y pruebas mal o distinto resueltos. Necesita red. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
