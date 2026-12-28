# Sesenta días, cuatro subas y un tope

La práctica suma 200 minutos en ocho partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la clase, el README del laboratorio y las páginas enlazadas. En la parte 8, **sin ayuda**: solo tus notas. Es gratis, y no hace falta una cuenta de nube. Internet se usa para descargar el laboratorio y para la parte 2.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Todo es ficticio:** la organización, los gastos, las regiones y los precios, que van en créditos. Ningún programa se conecta a una nube ni llama a un modelo.

**El caso.** La **Red de Bibliotecas Populares Calafate** tiene en la nube su catálogo, la inscripción a sus talleres, las copias de seguridad y un asistente que contesta consultas con un modelo de IA. Celia Brizuela coordina. Nahuel Ortiz se ocupa de los sistemas. Trabajan en una sola región, `sur-1`.

## 1. Mirar lo que hay (10 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/nube/labs/14-el-costo-como-senal/inicial` a un lugar tuyo y llamala `costo`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `costo`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es | Parte |
| --- | --- | --- |
| `gastos.csv` | Sesenta días de gastos, del 1 de marzo al 29 de abril de 2027 | 1 a 6 |
| `ver.py` | Muestra un servicio, día por día | 3 y 5 |
| `avisos.py` | El programa que avisa, a medio hacer. Lo completás vos | 4 |
| `registro.txt` | Un registro de cambios. **No lo abras hasta que la parte 5 lo pida** | 5 |
| `subas.json` | Para tus cuatro subas | 5 |
| `presupuesto.py` | Un presupuesto común, ya hecho | 6 |
| `agente.py` | Una versión de juguete del asistente. Le ponés el tope vos | 7 |
| `tareas.py` | Corre `agente.py` con un modelo de mentira | 7 |

`leer.py` lo usan los otros programas. `avisos.en.py`, `agente.en.py` y `registro.en.txt` son iguales, en inglés.

5. Abrí `gastos.csv` y anotá sus cinco columnas y los gastos del 1 de marzo. Cada renglón es lo que gastó un servicio, en una región y con una etiqueta, en un día.

**Para retomar:** la carpeta `costo` y tus notas.

## 2. Tres lecturas cortas (20 min)

Están en inglés. Si no leés inglés, podés usar un traductor.

**[Anomaly Management](https://www.finops.org/framework/capabilities/anomaly-management/)**, de la FinOps Foundation. Leé «Definition».

1. ¿Con qué se compara un gasto para decir que es anómalo? ¿Qué pide mirar además del total?
2. ¿Una suba que se esperaba puede hacer sonar el aviso? ¿Qué recomienda hacer con ella?

**[Create, edit, or delete budgets and budget alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets)**, de Google. Leé el aviso del comienzo, que dice «Caution», y «Alert threshold rules», hasta los porcentajes que vienen puestos.

3. ¿Qué pasa con los servicios cuando el gasto supera un presupuesto de solo avisos?
4. ¿Por qué el presupuesto de agosto sigue sumando gastos hasta el 2 de septiembre?

**[Resource Hijacking, T1496](https://attack.mitre.org/techniques/T1496/)**, de ATT&CK. Leé la descripción.

5. Elegí dos de las formas que nombra. ¿En qué servicio de `gastos.csv` se vería cada una, o tendría que aparecer uno nuevo?

**Si una no abre**, seguí con las lecturas de la clase, que explican lo mismo, y anotá cuál faltó.

**Para retomar:** tus cinco respuestas.

## 3. Una semana, a mano (20 min)

En papel, sin programar.

1. Mostrá las máquinas en dos semanas:

   ```sh
   python3 ver.py maquinas 2027-03-08 2027-03-21
   ```

2. Tomá la columna `suma` de los primeros siete días, del 8 al 14. Ordená los siete números y marcá el cuarto. Es la mediana.
3. Sumale el margen, 6. Escribí el número que un día tiene que **pasar** para avisar.
4. Compará con ese número cada día del 15 al 21. ¿Cuáles se salen?
5. Mirá las otras columnas: ¿qué etiqueta subió? ¿Cuánto?
6. Vos comparaste siempre con la misma semana. El programa va a comparar cada día con los siete **anteriores a ese día**. Antes de seguir, anotá si esperás que marque los mismos días.

**Para retomar:** la mediana, los días y tu predicción.

## 4. El programa que avisa (35 min)

`avisos.py` ya abre los gastos, los suma por día y recorre las fechas. Le faltan tres lugares.

1. **COMPLETAR 1**, en `grupo`. Recibe una fila y una lista de columnas, por ejemplo `["servicio", "region"]`. Tiene que devolver `"maquinas / sur-1"`. Dos ayudas: el valor de una columna es `fila["servicio"]`, y para juntar textos se usa `join`:

   ```python
   " - ".join(["ana", "luis"])    # da "ana - luis"
   [fila[columna] for columna in columnas]    # la lista de valores
   ```

2. **COMPLETAR 2**, en `se_sale`. Tiene que dar `True` si `hoy` pasa a la mediana de la semana **por más de** `MARGEN`. Si la pasa justo por 6, no avisa. `median(semana)` da la mediana.
3. Predecí qué subas va a ver cada uno, y corré:

   ```sh
   python3 avisos.py total
   python3 avisos.py servicio
   ```

   ¿Qué fechas aparecen en el segundo y no en el primero? Con `ver.py`, buscá qué otro gasto cambió ese mismo día.
4. ¿Coincide con tus días de la parte 3? Si hay una diferencia, explicala con la lectura 1.
5. Ahora por lugar:

   ```sh
   python3 avisos.py servicio region
   ```

   Compará con la salida anterior. **Falta una suba, y el programa no dio ningún error.** ¿Cuál, y por qué? Después hacé **COMPLETAR 3**, en `gastos_de`. `sumas.get(clave, 0)` da el valor de esa clave, o 0 si no está. Acá la clave es `(nombre, fecha)`. Volvé a correrlo.
6. **El verificador.** Desde tu carpeta `costo`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/nube/labs/14-el-costo-como-senal/check.sh . avisos
   ```

   El punto es la carpeta donde estás. Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\nube\labs\14-el-costo-como-senal\comprobar.py . avisos`. El renglón que falla muestra el caso.

   Si no te sale, el README del laboratorio tiene «Si algo falla». Si seguís sin poder, abrí la solución de esta parte, copiá el programa y explicá con tus palabras cada línea.

**Para retomar:** `avisos.py` y las tres salidas. **Es el mejor lugar para cortar.**

## 5. Cuatro subas (45 min)

Tu programa marca cuatro subas. Una suba empieza el día de su primer aviso, y los avisos seguidos del mismo gasto son la misma suba.

1. Para cada una, usá `ver.py` y anotá: desde qué día, servicio, región, etiqueta, cuánto subió y si al 29 de abril seguía.
2. **Todavía sin abrir `registro.txt`**, escribí para cada suba **dos explicaciones o más**, y **qué dato las separa**. Al menos una de las explicaciones tiene que ser que nadie de la Red lo pidió. No hace falta adivinar: hace falta que el dato salga distinto según cuál sea cierta.
3. Recién ahora abrí `registro.txt`. Leé también sus dos primeras líneas: dicen quién lo escribe y qué no garantiza.
4. Buscá tus datos y pasale a cada suba las tres condiciones de la lectura 3: un renglón que diga qué se hizo, el mismo lugar y fecha, y la cuenta. Estos son los precios:

   | Qué | Cuánto cuesta |
   | --- | --- |
   | Máquina chica, mediana o grande | 5, 10 o 20 créditos por día |
   | Guardar archivos | 1 crédito por día cada 100 GB |
   | El modelo del asistente | 1 crédito cada 100 llamadas |
   | Bajar archivos | 0,1 crédito por GB |

   Todos los gastos se mueven dos o tres créditos por día aunque nadie cambie nada. La cuenta da si la diferencia es de ese tamaño.
5. Completá `subas.json`:
   - `desde`: la fecha del primer aviso, así: `"2027-03-01"`;
   - `servicio`, `region` y `etiqueta`: como los muestra `ver.py`;
   - `estado`: `"cerrada"` si se cumplen las tres condiciones, `"abierta"` si falta alguna;
   - `renglones`: los que explican **esa suba**, por ejemplo `["R2", "R5"]`. Si no hay ninguno, `[]`.
6. Pasá el verificador con `subas` en lugar de `avisos`.
7. **Una no se puede cerrar.** Escribí qué se sabe, qué dos explicaciones siguen en pie, qué dato falta, dónde se busca y qué harías hoy mismo. No escribas quién fue: no se sabe.
8. De las tres que cerraste, ¿en alguna queda algo por hacer?

**Para retomar:** la tabla con las explicaciones, `subas.json` y tus respuestas.

## 6. Lo que la señal no ve (25 min)

En papel, con las salidas a mano.

1. **Una suba legítima.** La del 15 de marzo estaba anunciada, y el aviso sonó igual. ¿Falló la regla?
2. **Callar un aviso.** Imaginá que del 19 al 23 de abril hubiera otra inscripción, con las mismas máquinas. Alguien propone apagar esos días todos los avisos de `maquinas`. ¿Qué se habrían perdido? Escribí una anotación mejor: servicio, región, etiqueta, fechas y monto esperado.
3. **El silencio.** ¿Qué día suena el último aviso de `almacenamiento`? ¿Cuánto gasta el 29 de abril? Escribí en un renglón qué quiere decir ese silencio.
4. **El presupuesto.** La Red tiene uno de 3.000 créditos por mes, de solo avisos. Predecí cuántos avisos da en los dos meses y corré:

   ```sh
   python3 presupuesto.py 3000
   ```

   ¿Señaló alguna de las cuatro subas? ¿Y qué habría pasado con las máquinas al llegar al 100 %?
5. **La demora.** El gasto de cada día llega al día siguiente a las 14:00. Para la suba del 30 de marzo, usá la hora de comienzo y el ritmo que da el registro. ¿Cuándo pudo sonar el primer aviso, como muy temprano? ¿Cuántas llamadas y cuántos créditos iban, contando solo esa tarea?
6. **Lo que cuesta casi nada.** La planilla de préstamos pesa 0,2 GB. ¿Cuánto cuesta bajarla una vez? ¿Cuántas veces habría que bajarla en un día para que suene el aviso, si el resto gasta lo de siempre? ¿Dónde buscarías esa lectura?

**Para retomar:** tus seis respuestas.

## 7. Un tope que corta (25 min)

`agente.py` tiene la función `atender`. Le pregunta al modelo una y otra vez hasta que el modelo dice «listo».

1. Corré las cuatro tareas como vienen, y mirá la última:

   ```sh
   python3 tareas.py
   ```

2. Elegí `TOPE`, cuántas llamadas puede hacer una tarea. Dos datos: en marzo, las tareas normales usaron entre 2 y 14 llamadas. Y Celia pide que ninguna tarea cueste más de 1 crédito. Escribí tu número y por qué ese.
3. Agregá el control en `atender`. Con `TOPE` llamadas hechas, devuelve `"cortada"` y la cantidad, y **no hace ninguna más**. Una tarea que termina justo en la última permitida vale como lista. Usá el nombre `TOPE` y no el número.
4. Predecí las cuatro líneas y corré `tareas.py` de nuevo. Pasá el verificador con `agente`.
5. Contestá en papel:
   - Para cortar a `t-118`, ¿tu tope necesita que llegue el aviso del 31 de marzo? ¿En cuántos minutos corta, a 240 llamadas por hora?
   - Una tarea buena necesita más llamadas que tu tope. ¿Qué pasa, y cómo se entera alguien?
   - Llegan 500 consultas distintas en un día, y ninguna pasa el tope. ¿Qué límite falta?
   - Otra persona copió la clave del modelo y la usa desde su programa. ¿Tu tope la frena?
6. Corré el verificador sin segunda palabra. Tiene que terminar en «Todo bien.».

**Para retomar:** `agente.py`, tu motivo y las respuestas.

## 8. La ludoteca (20 min)

En papel y **sin ayuda**. Caso ficticio.

Una ludoteca, un lugar que presta juegos, mira estos diez días de gastos. Todo está en una sola región, y no usa etiquetas. Cada día cuenta lo que se usó ese día:

| Día | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `maquinas` | 10 | 11 | 10 | 10 | 9 | 10 | 10 | 10 | 10 | 10 |
| `correo` | 4 | 5 | 4 | 4 | 3 | 4 | 4 | 4 | 13 | 14 |
| `base-datos` | 20 | 20 | 21 | 20 | 20 | 20 | 19 | 20 | 11 | 10 |
| **Total** | 34 | 36 | 35 | 34 | 32 | 34 | 33 | 34 | 34 | 34 |

Mandar 100 mensajes cuesta 1 crédito. El registro de cambios lo escribe a mano Irupé, que coordina. Tiene dos renglones:

> - **Día 8.** Mañana paso la base de datos a un tamaño que cuesta la mitad.
> - **Día 9.** Mandé el boletín de invierno a las 900 familias. Sale una sola vez.

Alguien escribe: «El total no se movió, y lo del correo es el boletín. No hay nada que mirar».

Con la regla de la clase, la mediana de los siete días anteriores y un margen de 6, entregá en menos de una página:

- qué días avisa por total y qué días por servicio, con la cuenta;
- para el día 9 y para el día 10, por separado: cerrado o abierto, con las tres condiciones;
- para lo que quede abierto, dos explicaciones y el dato que las separa;
- qué parte de la frase se sostiene y cuál no;
- qué no se puede saber con estos datos.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 2 son de la [FinOps Foundation](https://www.finops.org/framework/capabilities/anomaly-management/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); de [Google Cloud](https://docs.cloud.google.com/billing/docs/how-to/budgets), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y de [MITRE ATT&CK](https://attack.mitre.org/techniques/T1496/), solo enlazada. El laboratorio y los casos son propios e inventados.
