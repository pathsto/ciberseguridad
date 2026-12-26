# De una línea a siete paquetes

La práctica suma 200 minutos en seis partes. Al terminar la 4 hay un buen corte: la lista queda fijada y la instalación, repetida. La nota «Para retomar» dice qué guardar en cada una.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda tiene una aplicación chica en Flask con los **arreglos** que hay que hacer, es decir, las reparaciones. Ya anda y trae sus pruebas. No vas a levantar ningún servidor: un programa le hace los pedidos directamente.

Hacen falta Python 3.10 o posterior, Git 2.28 o posterior e Internet para bajar los paquetes. Los comandos dicen `python3` hasta que actives un entorno; en Windows, escribí `py`. Si no podés bajarlos, usá las **salidas guardadas** del final: escribí igual tus listas y tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Los entornos y las carpetas de paquetes se pueden borrar y volver a crear; tus archivos están en Git desde el primer commit.

La práctica **empieza con versiones anteriores a propósito**, para poder actualizarlas. No las uses de modelo para otra cosa.

## 1. Leer y preparar (30 min)

1. Leé [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/), de la documentación de pip, en inglés: no hay edición en español. Anotá en qué confía pip cuando las versiones están fijadas y no hay hashes.
2. Leé «Hash-checking Mode» y «Additional restrictions» en [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/). Copiá la frase que dice qué pasa si un solo paquete lleva hash.
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio. Entrá en `tramos/desarrollo-web/labs/13-dependencias`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   **Desde acá, todo se corre en `trabajo`**, que es su propio repositorio de Git, con un commit hecho y una identidad inventada.
4. Mirá dos archivos. `requirements.txt` es la lista que la cooperativa usa para instalar: tiene una sola línea. `en-uso.txt` es lo que hay instalado de verdad en su computadora, según `pip freeze`, que escribe cada paquete con su versión.
5. **Predecí:** si instalás hoy con `requirements.txt`, ¿cuántos paquetes van a aparecer, sin contar pip? ¿Van a tener las versiones de `en-uso.txt`?

**Para retomar:** guardá tus notas.

## 2. Contar y preguntar por qué (30 min)

1. Creá el primer entorno y activalo. En Linux y macOS:

   ```sh
   python3 -m venv venv-1
   source venv-1/bin/activate
   ```

   En Windows:

   ```sh
   py -m venv venv-1
   venv-1\Scripts\activate
   ```

   En esa terminal, `python` pasa a ser el del entorno. Para salir se escribe `deactivate`.
2. Instalá con la lista de una línea y mirá qué quedó:

   ```sh
   python -m pip install -r requirements.txt
   python -m pip list
   ```

3. Compará con `en-uso.txt`, versión por versión. Anotá las que no coinciden y **quién eligió** la tuya. Las dos instalaciones pidieron `Flask==3.1.2`.
4. Completá `paquetes.txt`, con un renglón por paquete y sin contar pip:
   - **lo pide**: sale de `Required-by`. Si son varios, van todos. Al que pediste vos ponele «yo».
   - **para qué**: con tus palabras. Leé «Dependencies» en [Installation](https://flask.palletsprojects.com/en/stable/installation/), de Flask, en inglés.

   ```sh
   python -m pip show MarkupSafe
   python -m pip show Flask
   ```

5. Un paquete tiene más de un nombre en `Required-by`. Si Flask dejara de pedirlo, ¿seguiría apareciendo?

**Para retomar:** guardá `paquetes.txt`. Salí del entorno con `deactivate`.

## 3. Fijar, guardar y repetir (40 min)

La cooperativa quiere poder repetir **lo que ya usa**, no lo que haya hoy.

1. Reemplazá el contenido de `requirements.txt` por las siete líneas de `en-uso.txt`. Con el entorno `venv-1` activado, bajá esos paquetes a una carpeta, sin instalarlos:

   ```sh
   python -m pip download --only-binary :all: -r requirements.txt -d paquetes
   ```

   `-d` es la carpeta. `--only-binary :all:` pide solo *wheels*, paquetes ya armados que se instalan copiando archivos. Sin esa opción, si falta uno, pip puede bajar el código fuente y correr programas del paquete para armarlo.
2. Mirá los nombres de los archivos. ¿Cuál dice para qué sistema y qué versión de Python es?
3. Pedile a pip el hash de **uno**. En tu carpeta el nombre es ese mismo:

   ```sh
   python -m pip hash paquetes/click-8.5.1-py3-none-any.whl
   ```

   Abrí `https://pypi.org/pypi/click/8.5.1/json` en el navegador y buscá los primeros caracteres de ese hash. ¿Está? ¿Qué te dice eso, y qué no?
4. Los otros seis se hacen igual. `huellas.py` lo automatiza: calcula el hash de cada archivo de la carpeta y lo escribe en `requirements.txt`. Leelo antes de usarlo; el encabezado dice qué no sabe.

   ```sh
   python huellas.py paquetes
   ```

5. Mirá qué va a entrar en el commit y guardalo. `git diff --staged` muestra lo preparado:

   ```sh
   git add requirements.txt paquetes.txt
   git diff --staged
   git commit -m "Fijar las siete versiones con sus hashes"
   ```

   Los entornos y `paquetes` no aparecen: están en `.gitignore`. ¿Por qué no conviene guardarlos en Git?
6. Salí del entorno, creá y activá otro, **vacío**, `venv-2`, igual que en la parte 2. Desconectá la red, si podés. **Predecí** qué va a pasar e instalá solo desde la carpeta:

   ```sh
   python -m pip install --no-index --find-links paquetes -r requirements.txt
   python -m pip freeze
   ```

   `--no-index` le prohíbe a pip consultar el índice; `--find-links`, dónde buscar.
7. Compará `pip freeze` con `en-uso.txt`. Después corré las pruebas y `mirar.py`, que hace siete pedidos y muestra el código de cada respuesta. Guardá esa salida: es el **antes**. 413 quiere decir que el envío es demasiado grande; 422, que la aplicación lo leyó y no cumple una regla.

   ```sh
   python -m unittest
   python mirar.py
   ```

**Para retomar:** guardá las salidas de `pip freeze` y de `mirar.py`.

## 4. Un hash menos (20 min)

1. Copiá `requirements.txt` con el nombre `sin-uno.txt`. En la copia, sacale el hash a **MarkupSafe** y nada más: el renglón queda `MarkupSafe==3.0.4`, sin la barra `\`.
2. **Predecí:** ¿pip baja los siete, baja seis y avisa, o no baja ninguno? Comprobalo:

   ```sh
   python -m pip download --no-index --find-links paquetes -d aparte -r sin-uno.txt
   ```

   Buscá la línea que empieza con `ERROR` y mirá si quedó algo en `aparte`.
3. El mensaje ofrece un hash para agregar. ¿De qué archivo es? Si alguien hubiera cambiado ese archivo, ¿qué hash ofrecería?
4. **Predecí** otra vez: ¿y si *instalás* con `sin-uno.txt` en este entorno, `venv-2`, que ya tiene los siete? Comprobalo y explicá la diferencia:

   ```sh
   python -m pip install --no-index --find-links paquetes -r sin-uno.txt
   ```

5. Escribí dos frases: qué asegura el hash y qué no.

**Para retomar:** este es el corte. Guardá tus frases. La próxima vez, entrá en `trabajo` y activá `venv-2`.

## 5. Actualizar con un motivo (55 min)

La cooperativa va a pasar Flask de 3.1.2 a **3.1.3** y Werkzeug de 3.1.8 a **3.1.9**. Los otros cinco no se tocan.

1. Leé «Version 3.1.3» en las [notas de Flask](https://flask.palletsprojects.com/en/stable/changes/) y «Version 3.1.9» en las [de Werkzeug](https://werkzeug.palletsprojects.com/en/stable/changes/), en inglés. Con `app.py` abierto, decidí si cada una de estas líneas **alcanza a esta aplicación**: sí, no, o solo en cierto caso. Anotá la línea de código o el pedido que lo muestra.

   | | De qué habla |
   | --- | --- |
   | a | Flask: cuándo se marca la sesión (`session`) como usada |
   | b | Werkzeug: `safe_join` en Windows |
   | c | Werkzeug: `ProfilerMiddleware` |
   | d | Werkzeug: el conversor `int` de las direcciones |
   | e | Werkzeug: `Authorization` con *basic auth* |
   | f | Werkzeug: el límite de los formularios `application/x-www-form-urlencoded` |

   Para la b: la aplicación tiene una hoja de estilos en `static/`, y Flask la entrega con una función que usa `safe_join`. Para la f: es el formato en que un `<form>` manda sus datos si no se le pide otro. `max_form_memory_size` vale 500 000 bytes en Flask, y `max_content_length` no tiene valor si nadie se lo da.
2. **Predecí** qué pedidos de `mirar.py` van a cambiar y qué prueba de `test_arreglos.py` va a fallar, si alguna falla.
3. Creá la rama:

   ```sh
   git switch -c actualizar-flask
   ```

4. Copiá `en-uso.txt` con el nombre `nuevas.txt` y cambiá ahí las dos versiones. Bajá los paquetes a **otra** carpeta:

   ```sh
   python -m pip download --only-binary :all: -r nuevas.txt -d paquetes-nuevos
   ```

5. Reemplazá el contenido de `requirements.txt` por el de `nuevas.txt` y sumale los hashes:

   ```sh
   python huellas.py paquetes-nuevos
   git diff
   ```

   Tienen que cambiar dos paquetes, con su versión y su hash. Si cambió otro, buscá por qué antes de seguir.
6. Salí del entorno, creá y activá `venv-3`, e instalá desde la carpeta nueva:

   ```sh
   python -m pip install --no-index --find-links paquetes-nuevos -r requirements.txt
   ```

7. **Sin tocar `app.py`**, corré las pruebas y `mirar.py`. Compará con el antes y con tu predicción.

   ```sh
   python -m unittest
   python mirar.py
   ```

8. Una prueba falla. La cooperativa promete rechazar con 413 un formulario de más de 500 kB **sin leerlo**. ¿Quién cumplía esa promesa hasta ahora? Decidí qué hacer y escribí por qué. Buscá `MAX_CONTENT_LENGTH` en la [configuración de Flask](https://flask.palletsprojects.com/en/stable/config/). La promesa no cambió: la prueba queda como está.
9. Volvé a correr las dos cosas. Un pedido de `mirar.py` sigue dando 500 antes y después. ¿Es de Werkzeug o de la aplicación? Si querés arreglarlo, hacelo después del punto 10, en otro commit.
10. Guardá la actualización en **un solo commit**: `requirements.txt` y lo que ella obligó a cambiar en `app.py`. El primer `-m` es el título. El segundo es el motivo: escribilo vos, con lo que mejora, lo que quitaba y cómo lo resolviste.

    ```sh
    git add requirements.txt app.py
    git diff --staged
    git commit -m "Pasar Flask a 3.1.3 y Werkzeug a 3.1.9" -m "…"
    git switch main
    git merge actualizar-flask
    ```

11. **Antes de revisar**, anotá qué parte te da más dudas. Con `venv-3` activado:

    ```sh
    python ../laboratorio.py revisar
    ```

    Lee tus commits, le pregunta a pip si acepta tus dos listas y corre las pruebas con el código del commit. No cambia nada.

**Para retomar:** guardá las dos salidas de `mirar.py`.

## 6. Los guiones del grupo de teatro (25 min)

En papel, sin ayuda. El caso es ficticio; las líneas de las notas son reales.

Un grupo de teatro guarda sus guiones en una aplicación en Flask. La página tiene un `<form>` común, con un campo de texto donde se pega el guion entero. El más largo que tienen ocupa 800 kB al enviarlo. La aplicación no configura ningún límite y no usa `OrderedMultiDict`. En la computadora hay Linux y Python 3.12.

Ramiro quiere pasar de Flask 3.0.3 y Werkzeug 3.0.6 a **Flask 3.1.0 y Werkzeug 3.1.0**. Copió cuatro líneas de las notas, traducidas:

- **A.** «Se deja de admitir Python 3.8.»
- **B.** «`Request.max_form_memory_size` pasa a valer 500 kB en lugar de no tener límite. Los campos de formulario que no son archivos y superan ese tamaño causan un error `RequestEntityTooLarge`.»
- **C.** «`OrderedMultiDict` queda obsoleto.»
- **D.** De Flask: «Se agregan las opciones `MAX_FORM_MEMORY_SIZE` y `MAX_FORM_PARTS`.»

La lista nueva tiene los siete paquetes con `==` y un hash cada uno, calculado en esa computadora. Ramiro escribió:

1. «Corrí `pip install -r requirements.txt` en el entorno de siempre, que ya tenía esas siete versiones. No protestó: quedó comprobado que lo instalado coincide con los hashes.»
2. «En la notebook con Windows, con la misma versión de Python, esta lista va a frenar en MarkupSafe.»
3. «Los hashes coinciden con los de PyPI, así que estas versiones no tienen fallas.»
4. «En otra computadora con el mismo sistema y el mismo Python, en un entorno vacío, esta lista instala estas siete versiones o termina con un error.»
5. «La línea B es una mejora de seguridad: nos protege y no nos obliga a tocar nada.»

Entregá:

- cada frase, cierta o falsa, con la razón; si es falsa, qué mirarías para mostrarlo;
- cuáles de las líneas A a D alcanzan a la aplicación, y el pedido que lo muestra;
- la prueba que escribirías **antes** de actualizar y qué daría con cada versión;
- el cambio que harías, y qué entra en el commit.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` en el CI el 26 de diciembre de 2026: Ubuntu 24.04, Python 3.12.3 y pip 24.0. `[…]` marca lo recortado. En tu sistema, el archivo de MarkupSafe tiene otro nombre y otro hash. Miralas recién después de predecir.

**A. La lista de una línea**, `pip list` en `venv-1`. Si sale una versión nueva después de esa fecha, la tuya va a ser otra:

```text
Package      Version
------------ -------
blinker      1.9.0
click        8.5.1
Flask        3.1.2
itsdangerous 2.2.0
Jinja2       3.1.6
MarkupSafe   3.0.4
pip          24.0
Werkzeug     3.1.9
```

**B. Quién pide a quién**, con `pip show`:

```text
Name: MarkupSafe
Version: 3.0.4
[…]
Requires:
Required-by: Flask, Jinja2, Werkzeug
```

```text
Name: Flask
Version: 3.1.2
[…]
Requires: blinker, click, itsdangerous, jinja2, markupsafe, werkzeug
Required-by:
```

**C. La carpeta `paquetes`:**

```text
blinker-1.9.0-py3-none-any.whl
click-8.5.1-py3-none-any.whl
flask-3.1.2-py3-none-any.whl
itsdangerous-2.2.0-py3-none-any.whl
jinja2-3.1.6-py3-none-any.whl
markupsafe-3.0.4-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl
werkzeug-3.1.8-py3-none-any.whl
```

**D. Un hash**, y `requirements.txt` después de `huellas.py`:

```text
paquetes/click-8.5.1-py3-none-any.whl:
--hash=sha256:8bb5376d2006950386f8c6427613334a2acadc5f559cb80e638d00b4df957e37
```

```text
blinker==1.9.0 \
    --hash=sha256:ba0efaa9080b619ff2f3459d1d500c57bddea4a6b424b60a91141db6fd2f08bc
click==8.5.1 \
    --hash=sha256:8bb5376d2006950386f8c6427613334a2acadc5f559cb80e638d00b4df957e37
Flask==3.1.2 \
    --hash=sha256:ca1d8112ec8a6158cc29ea4858963350011b5c846a414cdb7a954aa9e967d03c
itsdangerous==2.2.0 \
    --hash=sha256:c6242fc49e35958c8b15141343aa660db5fc54d4f13a1db01a3f5891b98700ef
Jinja2==3.1.6 \
    --hash=sha256:85ece4451f492d0c13c5dd7c13a64681a86afae63a5f347908daf103ce6d2f67
MarkupSafe==3.0.4 \
    --hash=sha256:8e124f974786f831d6043728e38296969d3579db8896fe004682f5758e613581
Werkzeug==3.1.8 \
    --hash=sha256:63a77fb8892bf28ebc3178683445222aa500e48ebad5ec77b0ad80f8726b1f50
```

**E. La instalación sin índice en `venv-2`**. Después, `pip freeze` mostró las siete líneas de `en-uso.txt`:

```text
Looking in links: paquetes
Processing ./paquetes/blinker-1.9.0-py3-none-any.whl (from -r requirements.txt (line 1))
[…]
Successfully installed Flask-3.1.2 Jinja2-3.1.6 MarkupSafe-3.0.4 Werkzeug-3.1.8 blinker-1.9.0 click-8.5.1 itsdangerous-2.2.0
```

**F. `mirar.py`, antes.** Las seis pruebas pasaron:

```text
Flask 3.1.2, Werkzeug 3.1.8
1  POST /arreglos                               303
2  GET  /arreglos                               200
3  GET  /arreglos/1                             200
4  GET  /arreglos/99                            404
5  GET  /arreglos/999…  (30 cifras / digits)    500
6  GET  /arreglos/999…  (5000 cifras / digits)  500
7  POST /arreglos  (600 kB)                     413
```

**G. Un hash menos**, con `pip download`. La carpeta `aparte` quedó vacía:

```text
Looking in links: paquetes
Processing ./paquetes/blinker-1.9.0-py3-none-any.whl (from -r sin-uno.txt (line 1))
[…]
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements. Here is a list of those requirements along with the hashes their downloaded archives actually had. […]
    MarkupSafe==3.0.4 --hash=sha256:8e124f974786f831d6043728e38296969d3579db8896fe004682f5758e613581
```

Y con `pip install` en `venv-2`, que ya tenía los siete. Terminó sin error:

```text
Looking in links: paquetes
Requirement already satisfied: blinker==1.9.0 in […]
[…]
Requirement already satisfied: MarkupSafe==3.0.4 in […]
Requirement already satisfied: Werkzeug==3.1.8 in […]
```

**H. Las pruebas en `venv-3`, sin tocar `app.py`:**

```text
FAIL: test_formulario_enorme (test_arreglos.PruebasDeArreglos.test_formulario_enorme)
[…]
AssertionError: 422 != 413
[…]
FAILED (failures=1)
```

**I. `mirar.py` en `venv-3`, sin tocar `app.py`:**

```text
Flask 3.1.3, Werkzeug 3.1.9
1  POST /arreglos                               303
2  GET  /arreglos                               200
3  GET  /arreglos/1                             200
4  GET  /arreglos/99                            404
5  GET  /arreglos/999…  (30 cifras / digits)    500
6  GET  /arreglos/999…  (5000 cifras / digits)  404
7  POST /arreglos  (600 kB)                     422
```

> **Fuente:** [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/) y [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), de Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt), se leen en la parte 1. Las líneas de las partes 5 y 6 son de las notas de cambios de [Flask](https://flask.palletsprojects.com/en/stable/changes/) y [Werkzeug](https://werkzeug.palletsprojects.com/en/stable/changes/), de Pallets, BSD-3-Clause; cambios: traducción y resumen. El laboratorio y los casos son propios.
