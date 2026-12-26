# El mismo número, otro contenido

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, la guía de OWASP y la documentación de pip. Sirven para buscar cómo se usa algo, no para que te den la decisión hecha. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 190 minutos en siete partes. El mejor lugar para cortar es al terminar la parte 3: hasta ahí es el contenido de los paquetes, y después vienen los avisos.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión para bajar los archivos y para las dos lecturas de la parte 1. Las instalaciones se hacen sin conexión.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial:

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/14-lo-que-instalas-tambien-es-tu-aplicacion/inicial taller14
cd taller14
```

`cp -R` copia una carpeta con todo lo que tiene adentro. Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano.

| Archivo | Qué es |
| --- | --- |
| `presupuesto.py` | La aplicación: escribe el presupuesto de una reparación. No se cambia |
| `requirements.txt` | Los paquetes y sus versiones, **sin hashes**: esa es la falla |
| `paquetes/` | Los wheels revisados. En el caso, alguien del taller los bajó de la página de cada proyecto y los comparó con los hashes que se publican ahí |
| `espejo/` | La copia que usan todos en el taller para instalar. Uno de sus archivos está cambiado: agrega un renglón al presupuesto y nada más |
| `datos/reparacion-6.json` | Una reparación de ejemplo |
| `pruebas/test_presupuesto.py` | Las pruebas de la aplicación. Vas a sumar una |

El caso, las personas y los paquetes son ficticios. Los cinco wheels se hicieron para esta clase. El 26 de diciembre de 2026, esos nombres no estaban en PyPI, el índice público. Alguien podría registrarlos después: por eso todos los comandos llevan `--no-index`, que le dice a pip que no busque en internet. **No los instales sin esa opción.**

El inventario ya está hecho:

| Paquete | Versión | Quién lo pide | Para qué |
| --- | --- | --- | --- |
| `taller-fechas` | 3.10.1 | `presupuesto.py` | Calcular el día de entrega |
| `taller-importes` | 1.4.0 | `presupuesto.py` | Mostrar los importes |
| `taller-plantillas` | 2.3.0 | `presupuesto.py` | Poner los datos en el texto |
| `taller-textos` | 1.0.3 | `taller-plantillas` | Ordenar los espacios y cerrar el texto |

**Vas a crear cuatro entornos virtuales**, uno por prueba. Un entorno es una carpeta con su propio Python y sus propios paquetes. En lugar de activarlos, vas a llamar al Python de cada uno por su ruta, así siempre se ve cuál usás. En Windows, creá los entornos con `py -m venv`, escribí `entorno-revisado\Scripts\python` donde dice `entorno-revisado/bin/python`, y poné los nombres de los wheels uno por uno donde hay un `*`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `Could not find a version`: pip no encontró el wheel. Mirá en qué carpeta estás y el nombre que va después de `--find-links`.
- `No module named 'taller_...'`: estás usando el Python de otro entorno, o la instalación no terminó.
- `Invalid requirement` o un error que nombra `requirements.txt`: mirá esa línea. Si partiste una en dos, la barra `\` tiene que ser lo último del renglón.

**Si no podés correr nada**, leé los archivos, escribí tus predicciones y compará con las salidas de la solución. En tu informe anotá «leído» en lugar de «ejecutado».

Si ya hiciste la clase 13 de Desarrollo de software y web, leé la parte 1, hacé solo su punto 3 y empezá por la parte 2.

## 1. Qué se instala (25 min)

1. Leé dos secciones cortas, en inglés:
   - «Hash-checking Mode», en la [documentación de pip](https://pip.pypa.io/en/stable/topics/secure-installs/#hash-checking-mode).
   - «Prioritizing which issues to handle first», en la [guía de dependencias vulnerables de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html).
2. Contestá con tus palabras:
   - ¿Por qué pip pide el hash de todos los paquetes en cuanto uno lo tiene?
   - PyPI también da un hash de cada archivo. ¿Por qué la documentación dice que ese no protege de un cambio hecho a propósito?
   - ¿Qué dice la gravedad (CVSS) de un aviso, y qué no dice?
3. Instalá desde la carpeta revisada y corré la aplicación:

   ```sh
   python3 -m venv entorno-revisado
   entorno-revisado/bin/python -m pip install --no-index --find-links paquetes -r requirements.txt
   entorno-revisado/bin/python presupuesto.py datos/reparacion-6.json
   ```

   `-m venv` crea el entorno. `--find-links` le dice a pip en qué carpeta buscar, y `-r` lee los nombres de un archivo.
4. ¿Qué paquete se instaló sin que `presupuesto.py` lo nombre? ¿Quién lo pidió?

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá la salida de la aplicación.

## 2. El paquete cambiado (20 min)

1. **Predicción.** Vas a instalar con el mismo `requirements.txt`, pero desde `espejo`. ¿Va a protestar pip? ¿Van a pasar las pruebas de la aplicación?
2. Hacelo en otro entorno:

   ```sh
   python3 -m venv entorno-espejo
   entorno-espejo/bin/python -m pip install --no-index --find-links espejo -r requirements.txt
   entorno-espejo/bin/python presupuesto.py datos/reparacion-6.json
   entorno-espejo/bin/python -m unittest discover -s pruebas
   ```

   `unittest discover -s pruebas` busca en esa carpeta los archivos que empiezan con `test` y corre sus pruebas.
3. Compará las dos salidas de la aplicación. ¿Qué cambió?
4. Buscá cuál es el paquete cambiado. `pip hash` calcula el hash de cada archivo:

   ```sh
   python3 -m pip hash paquetes/*.whl
   python3 -m pip hash espejo/*.whl
   ```

   Si tu Python no trae `pip`, usá `entorno-revisado/bin/python` en su lugar.
5. Cada wheel lleva adentro `RECORD`, la lista de hashes de su contenido. ¿Por qué pip no protestó?

**Para retomar:** guardá las dos salidas y el nombre del paquete.

## 3. Fijar el contenido (40 min)

1. En `requirements.txt`, agregá el hash a tres paquetes: `taller-fechas`, `taller-importes` y `taller-plantillas`. Dejá `taller-textos` sin hash. La forma es esta:

   ```text
   nombre==versión \
       --hash=sha256:...
   ```

   ¿De qué carpeta tomás los hashes, y por qué?
2. **Predicción.** ¿Qué va a hacer pip si instalás desde `espejo` con esas tres líneas? Probalo en un entorno nuevo:

   ```sh
   python3 -m venv entorno-hash
   entorno-hash/bin/python -m pip install --no-index --find-links espejo --require-hashes -r requirements.txt
   entorno-hash/bin/python -m pip list
   ```

   `pip list` muestra qué quedó instalado.
3. El mensaje ofrece una línea lista para copiar. Compará ese hash con los del paso 4 de la parte 2. ¿De qué archivo es? ¿Qué pasaría si la copiaras?
4. Agregá el hash que corresponde y repetí la instalación desde `espejo`. Guardá el mensaje: es la prueba de que el arreglo funciona. ¿Qué es `Expected` y qué es `Got`?
5. Instalá en `entorno-hash` desde `paquetes`, con `--require-hashes`, y corré la aplicación.
6. **Predicción.** Volvé a `entorno-espejo`, donde el paquete cambiado ya está instalado. ¿Qué va a pasar si instalás ahí desde `paquetes`, con tu archivo nuevo?

   ```sh
   entorno-espejo/bin/python -m pip install --no-index --find-links paquetes --require-hashes -r requirements.txt
   entorno-espejo/bin/python presupuesto.py datos/reparacion-6.json
   ```

   Explicá lo que ves. ¿Qué harías con un equipo del taller que instaló antes del arreglo?

**Si te trabás:** `pip hash` muestra la línea con `--hash=` ya escrita. Copiala entera.

**Para retomar:** guardá `requirements.txt` y los tres mensajes de pip.

## 4. Tres avisos (30 min)

Llegaron tres avisos el mismo día. Son ficticios.

> **Aviso A.** Paquete: `taller-plantillas`. Gravedad: media. Versiones afectadas: desde 2.0.0 hasta 2.3.0. Corregido en 2.3.1, que solo cambia eso.
> `completar` vuelve a leer los valores que ya puso. Si uno de esos valores contiene el nombre de otro campo entre llaves, puede aparecer el contenido de ese campo.

> **Aviso B.** Paquete: `taller-importes`. Gravedad: alta. Versiones afectadas: hasta 1.4.0. Todavía no hay versión corregida.
> `leer` descarta los signos que no conoce. `-500,00` se lee como `500,00`. Quien carga importes de un archivo ajeno puede registrar una devolución como si fuera un cobro.

> **Aviso C.** Paquete: `taller-fechas`. Gravedad: crítica. Versiones afectadas: desde 3.2.0 hasta 3.9.4. Corregido en 3.10.0.
> `sumar_habiles` acepta un texto como fecha y lo ejecuta como código. Quien elige la fecha puede correr lo que quiera en el servidor.

1. **Antes de mirar el código**, escribí por cuál empezarías.
2. Completá la tabla. Para saber qué está instalado, usá `entorno-hash/bin/python -m pip list`. Para saber quién llama a una función, buscala con el paréntesis en la aplicación y en los paquetes instalados:

   ```sh
   grep -n "leer(" presupuesto.py entorno-hash/lib/python3*/site-packages/taller_*.py
   ```

   `grep -n` muestra las líneas que contienen ese texto, con su número. En Windows, buscalo con tu editor en `entorno-hash\Lib\site-packages`.

   | Aviso | ¿Es mi versión? | ¿Llego a esa función? ¿Desde dónde? | ¿Quién escribe los datos? | Decisión | Qué me haría volver a mirarlo |
   | --- | --- | --- | --- | --- | --- |

3. Uno de los tres te afecta y llega con datos que escribe otra persona. Mostralo: copiá `datos/reparacion-6.json` como `datos/reparacion-7.json`, y cambiá un dato que en el caso escribe el cliente, para que aparezca en su presupuesto algo que no tendría que ver. Los nombres de los campos están en `presupuesto.py`. **Predicción** primero. Usá solo esta copia, en tu máquina.
4. ¿Por qué el orden que da la gravedad no sirve acá? ¿Cambió lo que habías escrito en el punto 1?

**Para retomar:** guardá la tabla y la salida del punto 3.

## 5. Actualizar y probar (35 min)

1. En `pruebas/test_presupuesto.py`, agregá una prueba para el aviso que vas a atender. Tiene que mirar **el texto del presupuesto**, no el número de versión. `{**REPARACION, "nota": "..."}` hace una copia de la reparación con otra nota.
2. Corré las pruebas con `entorno-hash`, que todavía tiene la versión vieja. La tuya tiene que fallar. Guardá la salida:

   ```sh
   entorno-hash/bin/python -m unittest discover -s pruebas 2> antes.txt
   ```

   `2>` manda al archivo la salida de errores, que es donde escribe `unittest`.
3. En `requirements.txt`, cambiá **solo el número** de versión de ese paquete y dejá el hash viejo. **Predicción:** ¿qué va a decir pip? Probalo en un entorno nuevo:

   ```sh
   python3 -m venv entorno-nuevo
   entorno-nuevo/bin/python -m pip install --no-index --find-links paquetes --require-hashes -r requirements.txt
   ```

   ¿Es el mismo mensaje de la parte 3? ¿Quiere decir lo mismo?
4. Cambiá también el hash. Instalá en `entorno-nuevo` y corré todas las pruebas. Guardá la salida en `despues.txt`.
5. Corré la aplicación con `datos/reparacion-7.json` y con `datos/reparacion-6.json`.
6. Corré el verificador desde `taller14`:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/14-lo-que-instalas-tambien-es-tu-aplicacion/check.sh .
   ```

   En Windows: `py ..\ciberseguridad\tramos\seguridad-web\labs\14-lo-que-instalas-tambien-es-tu-aplicacion\comprobar.py .`

El verificador trabaja en una carpeta temporal y sin conexión. Instala con tu archivo, cambia cada paquete sin cambiarle la versión para ver si pip lo rechaza, y corre tus pruebas con la falla del aviso A puesta de nuevo. Un «Todo bien» no dice que tus decisiones estén bien justificadas.

**Optativo, con conexión.** `pip-audit` busca avisos conocidos para una lista de versiones. Estos paquetes son inventados, así que acá no sirve. Si querés probarlo en un proyecto tuyo, su [README](https://github.com/pypa/pip-audit) dice cómo se instala. Consulta un servicio por internet, y no te protege de un paquete malicioso: eso también lo dice ahí.

**Para retomar:** guardá `requirements.txt`, tus pruebas, `antes.txt`, `despues.txt` y la salida del verificador.

## 6. Lo que sugirió el asistente (15 min)

El proveedor de repuestos manda su lista de precios en un archivo **CSV**: un texto con un renglón por repuesto y una coma entre el código y el precio. El taller quiere leerla. Un asistente sugirió tres paquetes. Esto es lo que se ve al buscarlos en el índice, sin instalar nada. Todo es ficticio.

| Paquete | Qué se ve |
| --- | --- |
| `precios-csv-facil` | No hay ningún paquete con ese nombre |
| `taller-importe` | «Lee importes de archivos CSV.» Publicado hace seis días por una cuenta sin otros paquetes. Sin enlace a un repositorio. La descripción es igual a la de `taller-importes`, con esa frase agregada |
| `lectura-planillas` | Lee `.xlsx`, `.ods` y `.csv`. Cuatro años de versiones, la última hace dos meses. Tres personas lo mantienen, en un repositorio público que contesta los avisos. Trae otros nueve paquetes |

1. Para cada uno, contestá las cuatro preguntas: si existe, si es el que se buscaba, quién lo mantiene y si hace falta. Donde no se pueda saber, escribilo.
2. Decidí qué hace el taller. Python trae un módulo que se llama `csv`: tenelo en cuenta.
3. Escribí, en no más de seis renglones, la lista que usarías la próxima vez **antes** de aceptar un paquete que sugirió un asistente. Al lado de cada punto, poné dónde lo mirarías.
4. ¿Por qué no conviene instalarlo primero y mirarlo después?

**Para retomar:** guardá tu lista.

## 7. Sin ayuda: el vivero (25 min)

En papel. Caso ficticio. Un vivero tiene una aplicación propia. Cualquier cliente puede subir el plano de su jardín y verlo dibujado. El personal imprime etiquetas con el nombre de cada planta. Su `requirements.txt` tiene estas tres líneas, cada una con su hash:

```text
vivero-etiquetas==2.10.0
vivero-planos==1.4.2
vivero-textos==0.9.5
```

La aplicación llama a `imprimir`, de `vivero-etiquetas`, y a `dibujar`, de `vivero-planos`. `imprimir` llama a `recortar`, de `vivero-textos`. Llegan tres avisos:

- **P.** `vivero-textos`, gravedad media, hasta 0.9.5. Corregido en 0.9.6. `recortar` puede tardar minutos con ciertos textos largos.
- **Q.** `vivero-planos`, gravedad alta, desde 1.0.0 hasta 1.4.2. Sin versión corregida. Con un plano preparado, `dibujar` puede mostrar otros archivos del servidor.
- **R.** `vivero-etiquetas`, gravedad crítica, desde 2.2.0 hasta 2.9.3. Corregido en 2.10.0. `imprimir` puede ejecutar parte del nombre como código.

Quien mantiene la aplicación anotó:

> 1. Empiezo por R, que es el único crítico.
> 2. P no nos toca: nuestro código no llama a `recortar`.
> 3. De Q no hay versión corregida, así que no se puede hacer nada hasta que salga.
> 4. Igual estamos tranquilos: los tres hashes coinciden, así que ninguno de los tres paquetes tiene una falla.
> 5. Agregamos los hashes ayer. Repetí la instalación en el servidor, contestó `Requirement already satisfied` para los tres y terminó sin error. Eso no prueba que lo instalado sea lo que dicen los hashes.

Entregá:

- una decisión por aviso, en el orden en que los atenderías, con el motivo;
- un dictamen de cada nota: si se sostiene o no, y con qué dato del caso;
- qué harías hoy con Q;
- qué cambiarías en `requirements.txt` por P, y qué prueba escribirías;
- cómo comprobarías lo que quedó abierto en la nota 5;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
