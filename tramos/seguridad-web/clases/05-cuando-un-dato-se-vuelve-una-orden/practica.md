# Cinco datos que se vuelven orden

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, las guías de OWASP y la documentación de Python. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 185 minutos en seis partes. El mejor lugar para cortar es al terminar la parte 3: hasta ahí son las consultas, y después viene el programa de etiquetas.

**Los textos de prueba** de esta página son inofensivos: cambian cuántas filas vuelven o crean un archivo vacío en una carpeta temporal. Usalos solo en esta copia del taller, que corre en tu máquina. Probarlos en una aplicación ajena, sin autorización escrita, no es parte de esta práctica ni está bien.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/05-cuando-un-dato-se-vuelve-una-orden/inicial taller05
cd taller05
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`cp -R` copia una carpeta con todo lo que tiene adentro. `-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/consultas.py` | Las listas que ve un cliente. Cuatro de sus funciones tienen la falla |
| `taller/etiquetas.py` | Llama al programa de etiquetas. Es la quinta función con la falla |
| `taller/etiquetador.py` | El programa de etiquetas. No se toca |
| `explorar.py` | Muestra la orden que arma cada función y qué pasa. No necesita Flask |
| `apoyo.py` | Arma un taller de prueba con una base y una carpeta temporales |
| `pruebas/test_modelo.py` | Las pruebas de la búsqueda, para tomar de modelo, y los controles del uso común |
| `pruebas/test_inyeccion.py` | Acá van tus siete pruebas |
| `servir.py` | Optativo: abre el taller en el navegador |

Vas a cambiar `consultas.py`, `etiquetas.py`, las listas de `explorar.py` y `test_inyeccion.py`. El resto funciona y no hace falta leerlo. El caso, las cuentas y los datos son ficticios. Ana y Bruno son clientes; Tomás repara. Las reparaciones 1, 3 y 5 son de Ana, y la 2 y la 4, de Bruno. Cada cliente tiene que ver solo las suyas.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller05`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- Si una prueba dice `ERROR` y no `FAIL`, se cortó antes de comparar: leé el último renglón de ese bloque.

**Si no podés instalar Flask,** hacé con `explorar.py` todo lo que se pide, que anda sin él, y escribí igual las pruebas. Para lo que falta, compará con las salidas de la solución. En tu informe anotá «leído» en lo que no corriste.

**En Windows,** la parte 4 usa un shell que tu sistema no trae. Leé el código, hacé las predicciones y compará con las salidas de la solución. El arreglo se escribe igual.

## 1. Dónde se junta cada dato (25 min)

Leé tres secciones cortas:

- «Injection Prevention Rules», en la [guía de prevención de inyección de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html), en inglés.
- «Argument Injection», en la [guía de comandos del sistema de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html), en inglés.
- «Consideraciones sobre seguridad», en la documentación de [subprocess](https://docs.python.org/es/3/library/subprocess.html#security-considerations). El título está en español y el texto, en inglés.

Contestá con tus palabras:

1. De las tres reglas de la primera guía, ¿cuál es la preferida y cuándo queda escapar? ¿Por qué validar no alcanza sola?
2. En el ejemplo de `curl`, ¿se ejecutó otro programa? ¿Qué cambió?
3. Con `shell=True`, ¿quién tiene que ocuparse de los signos especiales?

Ahora leé `taller/consultas.py` y `taller/etiquetas.py`, y completá un renglón por cada una de las cinco funciones con la falla:

| Función | El dato y quién lo escribió | Quién lee la orden | Dónde se junta |
| --- | --- | --- | --- |

¿Qué función de `consultas.py` queda fuera de la tabla, y por qué?

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá la tabla.

## 2. Ver la orden que se arma (25 min)

1. Corré `python3 explorar.py`. Por cada dato muestra la orden, los valores que viajan aparte y las filas que vuelven. Siempre pide la cuenta de Ana.
2. Vas a sumar cuatro datos. En `BUSQUEDAS`: `D'Ávila` y `x' OR '1'='1`. En `ORDENES`: `id LIMIT 1`. En `FILTROS`: `x' OR titulo LIKE '`. Llevan apóstrofos, así que en Python van entre comillas dobles.
3. **Predicción.** Escribí en papel cómo queda la orden con cada uno, y qué filas van a volver.
4. Agregalos y corrélo. Compará.
5. La consulta de la búsqueda ya tenía un `?`. ¿Por qué no alcanzó? Pista: mirá qué se resuelve primero, `AND` u `OR`.
6. El filtro se guardó con un `INSERT` bien hecho. ¿En qué momento se volvió una orden?

**Para retomar:** guardá la salida.

## 3. Separar las consultas (50 min)

**Todavía no toques `consultas.py`.**

1. Leé `pruebas/test_modelo.py`. Las tres pruebas de `Buscar` ya están escritas: un apellido común, uno con apóstrofo y el texto que cambia la consulta. `query_string` son los datos que van en la dirección, después del `?`. `numeros` da los números de las reparaciones que muestra la página.
2. En `pruebas/test_inyeccion.py` escribí cinco:
   - que la lista **se ordene** por `costo`: el orden esperado es 5, 3, 1;
   - que un orden que no está en el menú se rechace, o salga en el orden fijo que elijas (mirá la regla en el punto 4);
   - que un filtro guardado con el texto de la parte 2 no traiga nada. Se guarda con `self.ana.post("/filtros", data={"texto": ...}, follow_redirects=True)`, que sigue hasta la página de resultados;
   - que un **valor** raro del agente no cambie la consulta;
   - que un **campo** que no está en la lista se rechace: `0 OR costo`.

   Con el agente se usa `self.taller.agente_propone(campo, operador, valor)` y después `self.ana.get("/agente", query_string={"pedido": "las baratas"})`. El agente es simulado: son respuestas fijas, y esa función las cambia.
3. **Predicción.** ¿Cuáles van a pasar antes del arreglo? Corré las pruebas y guardá la salida:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-consultas.txt
   ```

   `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas. `2>` manda al archivo la salida de errores, que es donde escribe `unittest`.
4. Arreglá las cuatro funciones de `consultas.py`, cada una según su causa. Estas son las reglas:

   | Función | Regla |
   | --- | --- |
   | `buscar` | `D'Ávila` se encuentra tal como está escrito |
   | `ordenar` | Solo `fecha`, `titulo` y `costo`. Cualquier otra cosa se rechaza, o usa siempre el mismo orden que elijas |
   | `aplicar_filtro` | Tiene que andar con los filtros que ya estaban guardados antes del arreglo, sin cambiarlos |
   | `filtrar_con_agente` | Campos: `costo`, `fecha`, `apellido`. Operadores: `<`, `>`, `=`. Con `costo`, el valor es un número entero. Lo demás se rechaza |

   Para rechazar, lanzá `ValueError`: la página contesta 400. No borres ni cambies signos en los datos.
5. Corré las pruebas de nuevo, y también `explorar.py` con dos propuestas más: `{"campo": "costo", "operador": "<", "valor": "0' OR '1'='1"}` y `{"campo": "0 OR costo", "operador": ">", "valor": "0"}`.
6. ¿Quedó algún `+` o alguna `f"..."` en tus consultas? Para cada uno, decí de dónde sale lo que se pega.

**Si te trabás:** `ORDER BY ?` no da error y tampoco ordena. `LIKE '%?%'` da un error, porque entre comillas el `?` no es un marcador: los `%` van en el valor.

**Para retomar:** guardá `consultas.py`, tus pruebas y las dos salidas.

## 4. El programa de etiquetas (40 min)

Cuando Tomás imprime la etiqueta de una reparación, el taller llama a otro programa con el número y el título.

1. En `TITULOS`, dentro de `explorar.py`, agregá estos cuatro: `Pantalla de 6" partida`, `$(touch marca.txt)`, `--copias=99` y `-urgente`. `touch` crea un archivo vacío. El primero lleva comillas dobles: escribilo entre comillas simples.
2. **Predicción.** Para cada uno: ¿cuántas etiquetas salen, con qué texto y qué archivos quedan en la carpeta? Corrélo.
3. En `test_inyeccion.py` escribí dos pruebas más: una para `$(touch marca.txt)` y otra para `--copias=99`. En las dos, el título tiene que salir **tal cual** y una sola vez. `self.taller.agregar(titulo)` carga una reparación y devuelve su número; `self.tomas.post(f"/reparaciones/{numero}/etiqueta")` la imprime. `self.taller.etiquetas()` da los renglones impresos y `self.taller.archivos()`, los archivos de la carpeta. Cada renglón es `número | título`. Corré las pruebas y guardá la salida en `antes-programa.txt`.
4. Arreglá `imprimir` en dos pasos. Primero, sacá el shell: una lista de argumentos y ningún `shell=True`. En la lista va `PROGRAMA`, que tiene la ruta completa, y no `"etiquetador.py"`. Dejá las demás opciones de `subprocess.run` como están. **Predicción:** ¿cuál de las dos pruebas pasa ahora, y cuál no? Corrélas.
5. Agregá lo que falta para la otra. No cambies el título ni el programa de etiquetas.
6. Corré todas las pruebas, guardá la salida en `despues.txt` y corré `explorar.py` otra vez.

**Para retomar:** guardá `etiquetas.py` y las salidas.

## 5. La tabla y el verificador (20 min)

1. Completá la tabla, con un renglón por dato. El programa lleva dos, y el agente, otros dos:

   | Dato | Orden que se formaba | Arreglo | Prueba |
   | --- | --- | --- | --- |

2. **Rompelo a propósito.** Elegí un renglón, deshacé ese arreglo y corré las pruebas. ¿Falla la que anotaste? Volvé a ponerlo.
3. Corré el verificador desde `taller05`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/05-cuando-un-dato-se-vuelve-una-orden/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\05-cuando-un-dato-se-vuelve-una-orden\comprobar.py .`

El verificador trabaja sobre una copia. Le manda a tu aplicación datos comunes y datos raros, y después le hace nueve cambios, de a uno: cada cambio tiene que hacer fallar alguna de tus pruebas. Un «Todo bien» no dice que tu tabla y tus explicaciones estén bien.

**Para retomar:** guardá la tabla y la salida del verificador.

## 6. Sin ayuda: la radio (25 min)

En papel. Caso ficticio. Una radio guarda los audios de sus programas. Quien trabaja en un programa busca por título, elige el orden y cuántos ver. También puede recortar un audio para usarlo de adelanto:

```python
import subprocess
import sys

ORDENES = {"titulo": "titulo", "duracion": "duracion DESC"}


def buscar(con, programa, texto, orden, cuantos):
    filas = con.execute(
        "SELECT titulo FROM audios WHERE programa = ? AND titulo LIKE ?"
        " ORDER BY " + ORDENES.get(orden, "titulo") + " LIMIT " + cuantos,
        (programa, "%" + texto + "%"))
    return [fila[0] for fila in filas]


def recortar(titulo):
    subprocess.run([sys.executable, "recortar.py", titulo], check=True)
```

`LIMIT` dice cuántas filas devolver como máximo. `recortar.py` se usa así: `recortar.py [--segundos N] [titulo]`. Sin la opción, recorta 30 segundos. Sin título, usa el último audio subido.

El programa 7 tiene tres audios: `Lluvia en el puerto`, de 120 segundos; `Tormenta`, de 300, y `Viento`, de 60. El programa 8 tiene uno, `Ensayo`. Alguien del programa 7 manda esto:

| | `texto` | `orden` | `cuantos` |
| --- | --- | --- | --- |
| A | (vacío) | `titulo` | `2` |
| B | `x' OR '1'='1` | `titulo` | `2` |
| C | (vacío) | `duracion LIMIT 1` | `2` |
| D | (vacío) | `titulo` | `1 + 1` |
| E | (vacío) | `titulo` | `-1` |

Y pide recortar dos títulos: F, `lluvia; touch marca.txt`, y G, `--segundos=5`.

Quien lo escribió anotó: «No hay shell y el texto va con `?`, así que ningún dato se puede leer como una orden. Lo único que queda pegado es el orden, y es lo que hay que arreglar. Además hay una prueba: busca `x' OR '1'='1`, mira que no vuelva nada y pasa».

Entregá:

- qué pasa con cada uno, de A a G;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- qué arreglarías, con qué, y qué dejarías como está;
- cuál de los datos necesita una regla además de un parámetro, y por qué;
- qué dice de verdad esa prueba, y qué otras dos harían falta;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
