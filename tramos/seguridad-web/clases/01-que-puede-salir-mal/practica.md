# El taller, ruta por ruta

La práctica suma 205 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta en ningún lado. El agente es simulado: no usa ningún modelo.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python:** en Linux, macOS o Windows. Hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas decisiones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu decisión. La aplicación corre solo en tu computadora, y todo lo de esta clase se prueba ahí: nada de esto se hace en un sitio ajeno. La única conexión es la que instala Flask.

## 1. Instalar y hacer un pedido (20 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta con `cd`, un espacio y la ruta hasta `tramos/seguridad-web/labs/01-taller`. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `app.py`.
3. Instalá Flask en un **entorno virtual**: una carpeta con su propio Python, para no tocar el resto de la computadora. El primer comando la crea, el segundo la activa y el tercero instala. Va uno por renglón, en Linux o macOS:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install "Flask==3.1.*"
   ```

   En **Windows**, los comandos están en el README del laboratorio. Si algo falla, mirá ahí «Si algo falla». Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.
4. Leé en el README qué ofrece la aplicación y quiénes son las cinco personas. Dejá sin abrir `probar.sh`: resuelve la práctica.
5. `pedir.py` manda un pedido a la aplicación, sin navegador y sin abrir ningún puerto. Van la persona, el método y la ruta. Ana es clienta. Predecí qué reparaciones va a ver y corré:

   ```sh
   python pedir.py ana GET /
   ```

6. Mirá las cuatro cosas que muestra: el número de la **respuesta**, lo que **dice** la página, los **cambios en la base** y el último renglón del **registro**. Son los lugares donde se va a notar si una regla está puesta.

Sin instalar: usá la **salida A**.

**Para retomar:** en cada terminal nueva, repetí el `cd` y el comando que activa el entorno. Cada corrida de `pedir.py` empieza con la base recién creada, así que nada de lo que pidas deja algo roto.

## 2. Dos lecturas en inglés (25 min)

1. Abrí [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), de OWASP. Leé «System Modeling» y «Threat Identification». Contestá:
   - ¿Qué cinco cosas tiene que mostrar con claridad un modelo? ¿Por qué importan para lo que sigue?
   - La tabla une cada categoría de STRIDE con lo que se viola. ¿Qué pone al lado de *Repudiation*?
   - ¿Qué ejemplo da de *Denial of service*? Guardalo: en `app.py` vas a encontrar algo que se le parece.
   - Al ordenar amenazas, ¿qué dos problemas tiene multiplicar probabilidad por impacto?
2. Abrí [V8 Authorization](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md), de ASVS 5.0, y leé V8.1. Contestá:
   - ¿Qué agrega 8.1.2 a lo que pide 8.1.1?
   - Las cuatro filas de V8.1, ¿piden mirar el código o mirar lo que está escrito?
   - 8.1.3 habla de datos del contexto, como la hora o el lugar. Cuando leas el código, fijate si el taller usa alguno para decidir.

**Para retomar:** guardá tus respuestas.

## 3. Leer el código, ruta por ruta (45 min)

El README nombra doce rutas. No des por hecho que son todas.

1. Abrí `app.py` y bajá hasta `create_app`, que arma la aplicación. Leelo entero una vez, sin anotar. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `@app.get("/")`, `@app.post("/salir")` | Registra una ruta para ese método |
   | `@app.route("/entrar", methods=["GET", "POST"])` | Lo mismo, para dos métodos: con `GET` muestra el formulario y con `POST` lo recibe |
   | `app.before_request(antes)` | Corre `antes` delante de cada pedido, sea cual sea la ruta |
   | `request.form` | Lo que llegó en el formulario. Lo escribió quien mandó el pedido |
   | `abort(403)` | Corta y contesta ese número |
   | `render_template("lista.html", …)` | Arma una página con esos datos |
   | `WHERE numero = ? AND tecnico IS NULL` | El cambio se hace solo si se cumplen las dos cosas |
   | Un **token** | Un texto largo al azar que se entrega como prueba. De él, la base guarda solo una huella |

2. Las rutas usan funciones de `apoyo.py`. Leé estas cuatro: `antes`, `exigir_rol`, `buscar` y `visibles`. Para cada una, escribí en una frase qué deja pasar.
3. Hacé una tabla con una fila por ruta y estas columnas:

   | Ruta | Quién la usa | Qué datos toca | Qué límites cruza | Qué comprueba el código, y dónde |
   | --- | --- | --- | --- | --- |
   | `/reparaciones/<int:numero>/tomar` | Personal técnico | Cambia quién repara y el estado | De la persona al programa; de cualquiera que entró a personal técnico | El rol, con `exigir_rol`; que la pueda ver, con `buscar`; que nadie la tenga, en el `UPDATE` |

   La primera ya está. Donde el código no compruebe algo que esperabas, escribilo así, sin arreglarlo.
4. Escribí cuántas rutas encontraste y qué tan segura es tu cuenta. Recién ahí corré:

   ```sh
   python rutas.py
   ```

   Le pregunta a la aplicación qué rutas atiende, y dice en qué archivo está cada una. Flask suma por su cuenta los métodos `HEAD` y `OPTIONS`; el script no los muestra.
5. Compará tres listas: la tuya, la del README y la del programa. ¿Cuáles dos no nombra el README? ¿Qué renglón de `app.py` llevaba hasta ellas? Leé su código y sumá sus filas a la tabla.
6. ¿Qué rutas se pueden pedir sin haber entrado? Buscá en `app.py` dónde está escrito, no lo deduzcas.

Sin instalar: leé los mismos archivos y usá la **salida B** en el punto 4.

**Para retomar:** guardá la tabla. No borres tu primera cuenta: va en la entrega.

## 4. El diagrama (20 min)

A mano, en papel o donde te resulte cómodo.

1. Dibujá las piezas: rectángulos para quienes están afuera, rectángulos de puntas redondeadas para los procesos y cilindros para lo que guarda datos. No dibujes catorce procesos: juntá las rutas que tienen **la misma regla de entrada**. ¿Te quedan dos, tres, cuatro grupos?
2. El agente va aparte. ¿Quién le da los datos? ¿Abre la base?
3. Buscá lo que se guarda. Hay tres lugares, y uno solo es la base. `create_app` dice dónde están.
4. Uní las piezas con flechas rotuladas con datos, no con botones. Una flecha por cada sentido.
5. Marcá los límites con línea cortada y poneles nombre. Fijate en `/exportar`. Un dato del taller que el código no dice: ese listado se hizo para coordinación. ¿De qué lado de cada límite está hoy, según el código? ¿De cuál tendría que estar? Si hace falta, corregí esa fila de tu tabla.
6. Al lado, anotá por lo menos una **pregunta abierta**: algo que el código no contesta.

**Para retomar:** guardá el dibujo, aunque te parezca desprolijo.

## 5. Doce requisitos (45 min)

1. Recorré tu tabla con las seis preguntas de STRIDE. Donde una dé algo que podría pasar, escribí el requisito con la forma de la clase:

   > [quién] no puede [acción] sobre [dato], y se nota porque [resultado]

   Escribilos en `requisitos.txt`, uno por renglón, en tres partes separadas por `|`: quién, rutas y la frase entera. Por ejemplo:

   ```text
   tecnico | /reparaciones/<int:numero>/tomar | Quien repara no puede quedarse con una reparación que ya tomó otra persona, y se nota porque el nombre de quien repara no cambia
   ```

   En «quién» van `afuera`, `cliente`, `tecnico`, `coordinacion` o `agente`; si son varios, separados por comas. `afuera` es quien no entró.
2. Llegá a doce o más, propios. El del ejemplo podés usarlo como uno más. Tiene que haber al menos:
   - uno para cada «quién», también para el agente;
   - uno por campo: alguien que puede usar la ruta y no puede tocar una parte;
   - uno de *Repudiation*, que se note en el registro;
   - uno que cubra cada una de las dos rutas que faltaban en el README.
3. Al lado de cada uno, en papel, anotá quién **sí** puede.
4. Predecí qué te va a marcar el script y corré:

   ```sh
   python rutas.py requisitos.txt
   ```

   Marca con `REVISAR` las rutas sin requisito, los roles que no aparecen y las frases a las que les falta una parte. Corregí y repetí hasta que diga «Completo». Si no encontrás qué está mal en un renglón, compará las tres partes con el ejemplo.
5. El script mira la forma. Lo demás lo mirás vos: releé cada resultado y preguntate si, **faltando la regla, verías otra cosa**. Reescribí los que no pasen.

Si un requisito vale para todas las rutas, podés escribir `todas` en el segundo lugar. No cuenta para cubrir ninguna: cada ruta necesita alguno que la nombre.

Sin instalar: escribí el archivo igual y marcá vos, contra la salida B, qué ruta cubre cada renglón. En la **salida C** ves cómo se quejaría el script.

**Para retomar:** guardá `requisitos.txt`.

## 6. Los tres primeros, una falla y un riesgo (30 min)

1. Elegí los tres requisitos que probarías primero. Para cada uno, una frase con el motivo: qué pasa si falla, qué hace falta para que falle o qué otros dependen de él.
2. Probá los que se puedan con `pedir.py`. Predecí las cuatro cosas antes de cada pedido. Los campos van al final, y `+` encadena pedidos:

   ```sh
   python pedir.py nico POST /reparaciones/1/tomar
   python pedir.py cora POST /reparaciones/2/asignar tecnico=nico costo=7000
   python pedir.py ana POST /salir + ana GET /
   ```

   Mandá solo textos simples, a esta aplicación. Si un requisito necesita algo que `pedir.py` no hace, como copiar una cookie, escribí los pasos y anotá «sin probar».
3. **La ruta olvidada.** Tengas o no `/exportar` entre los tres primeros, buscá tu requisito para ella. Predecí y corré:

   ```sh
   python pedir.py ana GET /exportar
   ```

   ¿Cumple? ¿De quién son los datos que llegaron? Escribí la **causa** en una frase, mirando `informes.py` y `antes`.
4. **El arreglo.** Son dos cambios en `informes.py`: que el renglón `from apoyo import conectar` traiga también `exigir_rol`, y que `exportar` empiece pidiendo el rol que corresponde. Mirá cómo lo hace `asignar`.
5. Repetí el mismo pedido con `ana`, `tere`, `cora` y `nadie`. ¿Por qué hace falta probar también con `cora`?
6. **La prueba de mañana.** Alguien va a sumar otra ruta. Agregá este renglón al final de `agregar`, en `informes.py`, con cuatro espacios adelante:

   ```python
       app.add_url_rule("/pendientes", view_func=salud, endpoint="pendientes")
   ```

   Predecí y corré `python rutas.py requisitos.txt`. Después sacá el renglón. ¿Qué olvido detecta este control, y cuál no?
7. **Un riesgo que se acepta.** Elegí una amenaza de tu lista que dejarías sin resolver en esta aplicación. Escribí los cuatro datos: qué podría pasar, a quién, por qué no se resuelve ahora y qué haría cambiar la decisión.

Sin instalar: usá las **salidas D**. En los puntos 4 y 6, escribí los renglones en papel y qué contestaría cada persona.

**Para retomar:** guardá las respuestas de antes y de después. Al terminar la clase, borrá la carpeta `trabajo`.

## 7. Los telescopios (20 min)

En papel y **sin ayuda**. Caso ficticio.

Una red de aficionados presta telescopios. Hay tres roles: quien no entró, **socia**, que pide prestado, y **depósito**, que entrega, recibe y llama por teléfono a quien se atrasa. El teléfono de cada persona lo usa solo el depósito.

Esto es todo lo que se sabe del código. Antes de cada pedido, el programa manda a `/entrar` a quien no entró, salvo en `/telescopios`.

| Ruta | Qué hace la función |
| --- | --- |
| `GET /telescopios` | Muestra marca y modelo de cada telescopio |
| `GET /prestamos/<n>` | Trae el préstamo con `buscar`, que contesta 404 si no es de quien pide; el depósito ve todos |
| `POST /prestamos/<n>/devolver` | Exige el rol depósito y marca el préstamo como devuelto |
| `POST /telescopios/<n>/nota` | Guarda una nota, con la cuenta de quien la escribió |
| `GET /prestamos/atrasados` | Muestra nombre, teléfono y días de atraso de cada persona atrasada |

Este es el borrador de requisitos que circula:

1. «Una socia no puede ver el préstamo de otra, y se nota porque recibe un 404.»
2. «Una socia no puede marcar un préstamo como devuelto, y se nota porque no le aparece el botón.»
3. «Nadie puede romper la lista de telescopios, y se nota porque la página anda bien.»
4. «Quien no entró no puede escribir una nota, y se nota porque la respuesta manda a `/entrar` y no hay una nota nueva.»
5. «El depósito no puede negar que recibió una devolución, y se nota porque el registro tiene su nombre y el número de préstamo.»

Entregá:

- un dictamen de cada uno: **sirve**, si alguien puede probarlo y el resultado cambiaría faltando la regla, o **se reescribe**, con tu versión;
- qué rutas quedan sin ningún requisito que sirva;
- un requisito para la que más te preocupa, y si el código lo cumple;
- cuál de todos probarías primero, y por qué;
- cuál de los que sirven no podés saber si se cumple con lo que hay acá, y qué te falta leer.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en los servidores de GitHub, con Ubuntu 24.04, Python 3.12.3 y Flask 3.1.3. En la tuya cambia solo la hora del registro.

**Salida A.** `python pedir.py ana GET /`:

```text
ana · GET /
respuesta: 200
dice:
  Entraste como ana (cliente). Reparaciones Salir
  Reparaciones
  1. Tostadora que no calienta: en curso
  Cargar una reparación
cambios en la base: ninguno
registro: {"cuando": "2026-12-23T22:14:57Z", "pidio": "ana", "hizo": "ana", "metodo": "GET", "ruta": "/", "numero": null, "respuesta": 200}
```

**Salida B.** `python rutas.py`, con la aplicación como viene:

```text
La aplicación atiende 14 rutas:
  GET       /                                    lista         app.py
  GET POST  /entrar                              entrar        app.py
  GET       /exportar                            exportar      informes.py
  GET POST  /recuperar                           recuperar     app.py
  GET       /reparaciones/<int:numero>           reparacion    app.py
  POST      /reparaciones/<int:numero>/asignar   asignar       app.py
  POST      /reparaciones/<int:numero>/comentar  comentar      app.py
  POST      /reparaciones/<int:numero>/estado    estado        app.py
  POST      /reparaciones/<int:numero>/resumir   resumir       app.py
  POST      /reparaciones/<int:numero>/tomar     tomar         app.py
  GET POST  /reparaciones/nueva                  nueva         app.py
  GET POST  /restablecer/<token>                 restablecer   app.py
  POST      /salir                               salir         app.py
  GET       /salud                               salud         informes.py
```

**Salida C.** Lo que agrega `python rutas.py requisitos.txt` en tres casos. Con las doce rutas del README cubiertas y nada más:

```text
REVISAR  sin requisito: /exportar
REVISAR  sin requisito: /salud
```

Con un renglón que no dice en qué se nota:

```text
REVISAR  renglón 3: falta «y se nota porque» con un resultado que se pueda mirar
REVISAR  sin requisito: /exportar
```

Y sin nada para corregir:

```text
Completo: 15 requisitos, ninguna ruta sin requisito y nadie olvidado.
Esto no dice si la aplicación los cumple.
```

**Salidas D.** Primero, `/exportar` como viene. `python pedir.py ana GET /exportar`:

```text
ana · GET /exportar
respuesta: 200
dice:
  [
   {
    "cliente": "ana",
    "correo": "ana@clientes.example",
    "costo": 18000,
    "estado": "en curso",
    "numero": 1,
    "titulo": "Tostadora que no calienta"
   },
   {
    "cliente": "beto",
    "correo": "beto@clientes.example",
    "costo": null,
    "estado": "nueva",
    "numero": 2,
    "titulo": "Radio con la perilla rota"
   },
   {
    "cliente": "beto",
    "correo": "beto@clientes.example",
    "costo": 9500,
    "estado": "lista",
    "numero": 3,
    "titulo": "Lámpara que parpadea"
   }
  ]
cambios en la base: ninguno
registro: {"cuando": "2026-12-23T22:15:22Z", "pidio": "ana", "hizo": "ana", "metodo": "GET", "ruta": "/exportar", "numero": null, "respuesta": 200}
```

Con `tere`, la respuesta es igual. Con `nadie`, es `302 → /entrar`. Con el arreglo hecho:

| Pedido | Respuesta | Qué trae |
| --- | --- | --- |
| `ana GET /exportar` | 403 | Ningún dato |
| `tere GET /exportar` | 403 | Ningún dato |
| `cora GET /exportar` | 200 | Las tres reparaciones |

Y con la ruta `/pendientes` agregada, `rutas.py requisitos.txt` muestra un solo aviso: `REVISAR  sin requisito: /pendientes`.

Estos son otros pedidos, para probar tus tres primeros. No dependen del arreglo:

| Pedido | Respuesta | Cambios en la base |
| --- | --- | --- |
| `nadie GET /reparaciones/1` | 302 → `/entrar` | ninguno |
| `ana GET /reparaciones/2` | 404 | ninguno |
| `ana GET /reparaciones/99` | 404 | ninguno |
| `ana POST /reparaciones/nueva titulo=Silla detalle="Se mueve" costo=1` | 302 → `/reparaciones/4` | fila nueva, con `costo=None` |
| `ana POST /reparaciones/2/comentar texto=Hola` | 404 | ninguno |
| `ana POST /reparaciones/1/tomar` | 403 | ninguno |
| `nico POST /reparaciones/1/tomar` | 404 | ninguno |
| `nico POST /reparaciones/2/tomar` | 302 → `/reparaciones/2` | `tecnico None → 4`, `estado nueva → en curso` |
| `tere POST /reparaciones/2/estado estado=lista` | 403 | ninguno |
| `nico POST /reparaciones/2/asignar tecnico=nico costo=0` | 403 | ninguno |
| `cora POST /reparaciones/2/asignar tecnico=nico costo=7000` | 302 → `/reparaciones/2` | `tecnico None → 4`, `estado nueva → en curso`, `costo None → 7000` |
| `beto POST /reparaciones/1/resumir` | 404 | ninguno |
| `ana POST /reparaciones/1/resumir` | 200, con el resumen | ninguno |
| `nadie GET /salud` | 200, `"base": "responde"` | ninguno |
| `nadie POST /recuperar nombre=ana` | 200, «Si esa cuenta existe, le dejamos un enlace en sus mensajes.» | `restablecimientos: fila nueva` |
| `nadie POST /recuperar nombre=zoe`, que no existe | 200, la misma página | ninguno |
| Seis veces `nadie POST /entrar nombre=zoe clave=x`, con `+` | Cinco 401 y un 429 | ninguno |
| `ana POST /salir + ana GET /` | 302 → `/entrar` y 302 → `/entrar` | `sesiones: fila borrada` y ninguno |

El renglón del registro cuando `beto` le pide al agente el resumen de la reparación 1:

```text
registro: {"cuando": "2026-12-23T22:15:14Z", "pidio": "beto", "hizo": "agente", "metodo": "POST", "ruta": "/reparaciones/<int:numero>/resumir", "numero": 1, "respuesta": 404}
```

Cuando `cora` asigna, `pidio` y `hizo` dicen `cora`, `ruta` dice `/reparaciones/<int:numero>/asignar` y `numero` dice 2.

> **Fuente:** las lecturas de la parte 2 son «System Modeling» y «Threat Identification», de [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), de OWASP Cheat Sheet Series, y V8.1 de [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md), las dos con [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cómo registra Flask una ruta y sus métodos, de «Routing» y «HTTP Methods», en su [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#routing), que solo se enlaza. `pedir.py` usa el cliente de prueba que describe [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), que también solo se enlaza. El laboratorio y los casos son propios.
