# Defender La Percha Andariega

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la etapa, las guías enlazadas y la documentación de Python, SQLite y Git. Sirven para buscar cómo se usa algo, no para que te den la prueba o el arreglo hechos. En la parte 8, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada defensa con algo que tu prueba demuestra y algo que no.

La práctica suma 490 minutos en ocho partes y es la más larga del proyecto. Conviene hacer una sesión por defensa y otra para restaurar. Cada defensa termina en un commit: es el lugar para cortar.

El caso es ficticio. **La autorización de la ficha vale solo para tu copia, en tu computadora.** Las pruebas de esta etapa mandan pedidos a esa copia y a ninguna otra.

## 1. Leer y preparar (35 min)

**La guía del NIST para empresas chicas.** Está [en español](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.spa.pdf) y [en inglés](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf). Leé la página «Proteger».

1. Nombrá dos acciones de esa página que podés probar en tu copia, y una que no.
2. En «Preguntas que debe plantearse», la primera tiene dos partes. ¿Qué cuenta de La Percha hace pensar en la segunda?

**Si no abre**, seguí con lo demás y anotá qué quedó sin contestar.

**Tu plan.** En la etapa 2 se elige qué defender primero. Si ya tenés ese plan, sacá de ahí tus seis defensas. Si no, armá uno corto ahora, en `etapa-3/plan.md`: elegí seis de las fallas que lista el final de la solución de la etapa 1, de cuatro grupos o más, y escribí al lado de cada una a quién protege. Los grupos son:

| Grupo | Se prueba |
| --- | --- |
| Cuentas y permisos | En tu copia, con las cuentas de la aplicación. Las cuentas del sistema, en una máquina virtual |
| Aplicación web | En tu copia |
| Base y copias | En tu copia |
| Secretos y cifrado | En tu copia |
| Red | En una máquina virtual tuya |

Se puede cumplir sin máquina virtual: elegí las seis entre los cuatro primeros. **El secreto inventado del caso pide una decisión.** Cambiarlo cuenta como una de las seis. Si decidís dejarlo, tu plan dice quién lo acepta y hasta cuándo, y las seis salen de otras fallas.

**Los archivos.** Necesitás la carpeta `proyecto` de la etapa 1, con tu copia en `percha`. Desde `proyecto`:

```sh
cp -R ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/plantillas/es etapa-3
cp ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/caso.py etapa-3
cp ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/comparar.py etapa-3
git add .
git commit -m "Etapa 3: plantillas"
```

Si `ciberseguridad` no tiene esa carpeta, traé lo nuevo: `git -C ../ciberseguridad pull`. Si no tenés `percha`, armala con el comando de la parte 2 de la etapa 1.

| Archivo | Para qué |
| --- | --- |
| `pruebas.py` | Donde escribís tus pruebas |
| `caso.py` | El apoyo. No hace falta cambiarlo |
| `pruebas.csv` | La tabla: una fila por defensa |
| `decisiones/plantilla.md` | Las cuatro partes de una decisión |
| `comparar.py` | Compara dos bases, fila por fila |
| `sin-comprobar.csv` | Lo que escribiste y no pudiste probar |

`caso.py` hace el trabajo pesado: antes de **cada** prueba duplica tu copia en una carpeta temporal, abre ahí la web en un puerto libre de `127.0.0.1` y al terminar borra todo. Tu copia no cambia, y no hace falta tener la web abierta.

**Para retomar:** quedó el commit con las plantillas.

## 2. La primera defensa, con guía (60 min)

En la etapa 1 viste que una cuenta de grupo abre el préstamo de otro, con su contacto. Es la que resolvemos juntos. Si no está en tu plan, hacela igual, para aprender la secuencia, y contala como una más.

1. **La prueba.** Abrí `etapa-3/pruebas.py` y agregá esto adentro de la clase `Pruebas`, con cuatro espacios adelante, como el texto entre comillas:

   ```python
       def test_prestamo_ajeno(self):
           """Un grupo no abre el préstamo de otro."""
           codigo, pagina = self.ver("hugo", "/prestamos/1")
           self.assertEqual(codigo, 403, "hugo abrió el préstamo 1, que es de Cuarta Butaca")
           self.assertFalse("vera@example.org" in pagina, "la respuesta trae el contacto de Vera")
           # Lo necesario: la dueña y el equipo lo siguen viendo.
           self.assertEqual(self.ver("vera", "/prestamos/1")[0], 200)
           self.assertEqual(self.ver("teo", "/prestamos/1")[0], 200)
   ```

   `self.ver(cuenta, dirección)` entra con esa cuenta y devuelve el código y la página. `assertEqual` compara, y el último texto es lo que vas a leer si falla. El préstamo 1 es de Cuarta Butaca si armaste la copia con el número 27; con otro número, buscá uno que no sea de Hugo.

2. **Predicción.** ¿En qué renglón va a fallar y con qué dos números?

3. **Verla fallar.** Desde `proyecto`:

   ```sh
   python3 etapa-3/pruebas.py Pruebas.test_prestamo_ajeno
   ```

   Buscá la línea que empieza con `AssertionError`. ¿Es el motivo que esperabas?

   | Si ves | Pasa esto |
   | --- | --- |
   | `No encuentro una copia del caso` | `percha` tiene que estar al lado de `etapa-3` |
   | `IndentationError` | Los renglones no tienen los mismos espacios adelante |
   | `La web de la copia no arrancó` | Hay un error en el código de `percha/web`. Corré `python3 web/servir.py` en `percha` para leerlo |
   | Pasa | Todavía no comprueba el problema. No sigas: revisá la cuenta y el número |

4. **Dónde nace.** Abrí `percha/web/rutas.py` y buscá `ver_prestamos` y `ver_prestamo`. La primera, la de la lista, filtra por grupo. La segunda, no. ¿Alcanzaba con sacar el enlace de la página?

5. **El cambio.** Reemplazá el cuerpo de `ver_prestamo` por:

   ```python
       fila = uno(base, DATOS + " WHERE prestamos.id = ?", numero)
       if persona["rol"] == "grupo" and fila["grupo_id"] != persona["grupo_id"]:
           raise Respuesta(403, "Ese préstamo no es de tu grupo")
       return "Préstamo", paginas.prestamo(fila)
   ```

   También vale contestar 404, «no existe»: no le confirma a nadie que ese préstamo está. Si lo preferís, la prueba espera 404. Es tu primera decisión para anotar.

6. **Verla pasar, y el uso normal completo.** `--levantar` abre la web y la cierra al final:

   ```sh
   python3 etapa-3/pruebas.py Pruebas.test_prestamo_ajeno
   python3 percha/uso_normal.py --levantar
   ```

   El uso normal suma datos a tu copia cada vez. No molesta: cada prueba arma lo que necesita. Si una tarea falla, volvé a leer tu cambio antes de seguir. `git diff` muestra qué tocaste, y `git checkout percha/web/rutas.py` vuelve ese archivo al último commit.

7. **La decisión.** Copiá la plantilla con un nombre propio, por ejemplo `cp etapa-3/decisiones/plantilla.md etapa-3/decisiones/permisos.md`, y completá las cuatro partes en media página. No cambies los números de los títulos.

8. **El commit.** Uno por defensa:

   ```sh
   git add .
   git commit -m "Un grupo ve solo sus préstamos"
   git log --oneline -1
   ```

   El último renglón empieza con el identificador corto del commit.

9. **La fila.** En `etapa-3/pruebas.csv`, un renglón por defensa. Si un texto lleva comas, va entre comillas dobles:

   ```text
   defensa,grupo,prueba,antes,despues,commit,decision
   Un grupo ve solo sus préstamos,cuentas y permisos,test_prestamo_ajeno,200 != 403,pasa,IDENTIFICADOR,decisiones/permisos.md
   ```

   `prueba` es el nombre de la función. `antes` es lo que decía la falla. Sin Git, en `commit` escribí `sin git` y guardá una copia de `percha` por defensa. La tabla entra en el commit siguiente.

**Para retomar:** la primera defensa está completa, con su commit.

## 3. La segunda, con una parte para completar (55 min)

Según el reglamento, un pedido de la web lo acepta Préstamos. En la versión inicial lo acepta cualquiera que haya entrado.

1. Agregá esta prueba y completá los tres lugares con puntos:

   ```python
       def test_aceptar_solo_prestamos(self):
           """Un pedido lo acepta Préstamos y nadie más."""
           estado = "SELECT estado FROM pedidos WHERE id = ?"
           pedido = self.pedido_nuevo("lola")
           for usuario in ("hugo", "lola", ...):
               self.mandar(usuario, f"/pedidos/{pedido}/aceptar")
               self.assertEqual(self.dato(estado, pedido), ..., f"lo aceptó {usuario}")
           # Lo necesario:
           ...
   ```

   `self.pedido_nuevo(cuenta)` hace un pedido por la web y devuelve su número. `self.mandar(cuenta, dirección)` envía un pedido aunque la página no muestre el botón. `self.dato(consulta, valor)` trae un dato de la base.

2. ¿Por qué se crea un pedido nuevo, en lugar de usar el 9, que viene pendiente? Pensá qué le hiciste en la etapa 1.
3. Predecí y corré la prueba. Tiene que fallar porque **alguien lo aceptó**.
4. Abrí `percha/web/permisos.py`. Hay dos cambios posibles: agregar «aceptar» a `ROLES`, o cambiar `puede` para que lo que no figura se niegue. Hacé primero **solo el segundo** y corré el uso normal. Anotá qué tarea falla y por qué.
5. Completá el cambio hasta que pasen tu prueba y las diez tareas. Tu prueba mira «aceptar». Que se niegue lo que nadie anotó no lo mira ninguna: decilo en la decisión.
6. Decisión, commit y fila. Puede ir en el mismo archivo de decisión que la anterior si es la misma idea, o en otro.

**Para retomar:** dos defensas, dos commits. Es un buen lugar para cortar.

## 4. Las otras cuatro (220 min)

Unos 55 minutos por defensa, con la misma secuencia y sin guía: prueba, verla fallar, cambio, verla pasar, uso normal, decisión, commit y fila. **No escribas el cambio antes de ver fallar la prueba.**

Las dos primeras son del mismo grupo, así que estas cuatro tienen que sumar por lo menos otros tres. Preguntas para cada uno; no hace falta contestarlas todas:

| Grupo | Dónde mirar | Con qué se prueba |
| --- | --- | --- |
| Cuentas y permisos | ¿Hay una cuenta de alguien que no está en la ficha? ¿Qué lee un grupo en la carpeta compartida? | `self.entra(usuario, clave)` contesta si se puede entrar; `self.ver` |
| Aplicación web | ¿Qué hace la búsqueda con un apóstrofo? ¿Y la página de pedidos con una nota que trae `<b>`? Después de «Salir», ¿la sesión vieja sirve? | `self.ver`; `self.pedido_nuevo("lola", nota="…")`; `self.visita(cuenta)`, que guarda las cookies en `.cookies` |
| Base y copias | Con la web abierta, ¿la copia trae un pedido recién hecho? ¿Quién puede leer ese archivo? | `self.copiar()` corre la copia del día y devuelve el archivo; `self.en_la_copia(archivo, consulta)` la consulta; `oct(archivo.stat().st_mode & 0o777)` da sus permisos, por ejemplo `0o644` |
| Secretos y cifrado | ¿Abre una sesión el secreto que trae el caso? ¿Cómo están guardadas las claves de cada cuenta? | `cookie_vieja(usuario)` arma la cookie de la versión inicial; `self.dato` |

**Escribir la prueba.** En una dirección, el apóstrofo se escribe `%27` y el espacio `%20`: `/prendas?buscar=d%27Artagnan`. Para buscar un texto en una página, `self.assertTrue("texto" in pagina, "qué pasó")` da un mensaje más corto que `assertIn`.

**El secreto.** `Visita` ya está importada en `pruebas.py`. La cookie de sesión se llama `sesion`:

```python
    def test_secreto_viejo_no_sirve(self):
        visita = Visita(self.conexion)
        visita.cookies["sesion"] = cookie_vieja("olga")
        codigo, _ = visita.pedir("GET", "/informe")
        # Falta decir qué tiene que contestar, y que Olga siga entrando con su clave.
```

Reglas para el cambio:

- Reemplazá el valor inventado en todos los lugares donde aparece: `git grep -n utileria-azul-2019 -- percha` los muestra. En la etapa 1 viste uno que no es código.
- El nuevo se crea al azar, con el módulo `secrets` de Python, y **no se guarda en Git**. Si va en un archivo, que sea uno que Git nunca haya seguido, y anotalo en `.gitignore` **antes** de crearlo.
- Pensá qué les pasa a las sesiones abiertas y a la web que ya está corriendo.
- El secreto viejo va a seguir en el historial. No hace falta sacarlo: hace falta que no sirva.

**Si elegís las claves de las cuentas**, `hashlib.scrypt` viene con Python. La [guía de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), en inglés, da varias combinaciones; la de `n=2**14, r=8, p=5` funciona con el límite de memoria que trae Python. Hay que convertir las doce filas de `personas` y dejar `conexion.json` como está: es de las herramientas del ejercicio.

**Si das de baja una cuenta**, dejá también su clave en `conexion.json`, para que la prueba pueda intentar entrar.

**Lo que no se cambia.** El uso normal necesita las direcciones, las tablas, las columnas y las cinco herramientas del agente como están. Los límites del agente son la etapa 4: por ahora no toques `agente/`.

**Si te trabás más de media hora en una defensa**, dejala en su propia rama o volvé al último commit, anotá qué probaste y elegí otra. La tabla acepta cualquiera, mientras haya seis de cuatro grupos.

**Para retomar:** cada defensa cierra con su commit. No empieces otra con una a medias.

## 5. Restaurar una copia (40 min)

1. **Primero, que la comparación sepa decir que no.** Compará tu base con una copia vieja del caso. Desde `proyecto`:

   ```sh
   python3 etapa-3/comparar.py percha/base.db percha/copias/base-2026-10-31.db
   ```

   ¿Qué tablas esperás que cambien? `distinta` dice cuántas filas hay de un solo lado.

2. Abrí la web en otra terminal, desde `percha`, con `python3 web/servir.py`. Entrá en el navegador con la cuenta de `lola` y pedí una prenda, para que haya algo recién escrito. La clave está en `conexion.json`.

3. Hacé la copia del día **sin cerrar la web**, y restaurala en una carpeta vacía. Donde dice `AAAA-MM-DD` va la fecha que muestra el primer comando:

   ```sh
   python3 percha/copias/copiar.py
   mkdir restaurada
   cp percha/copias/base-AAAA-MM-DD.db restaurada/base.db
   python3 etapa-3/comparar.py percha/base.db restaurada/base.db
   ```

   Si la carpeta `restaurada` ya existe, usá otro nombre: tiene que empezar vacía.

4. **Predicción y lectura.** Si defendiste la copia, tienen que coincidir. Si no, es probable que falte lo último: cerrá la web con Ctrl y C, hacé la copia de nuevo y repetí. Anotá entre lo que queda sin resolver que, con la web abierta, se puede perder lo reciente.

5. Cuando coincida, guardá la salida y borrá la carpeta, que tiene datos de personas:

   ```sh
   python3 etapa-3/comparar.py percha/base.db restaurada/base.db > etapa-3/restauracion.txt
   rm -r restaurada
   ```

6. Contestá: ¿qué partes de La Percha **no** se recuperan con esta copia? Si mañana restaurás la del 31 de octubre, ¿se pierde alguna de tus defensas? ¿Por qué?

**Para retomar:** guardá `restauracion.txt` con un commit.

## 6. Lo que no pudiste comprobar (25 min)

`percha/despliegue` arranca la web con la cuenta `root` y no filtra la red. Son defensas de sistema, y en tu copia no se pueden probar.

**Si no tenés una máquina virtual**, elegí una de las dos y escribí la configuración que pondrías, en `etapa-3`. Después completá `sin-comprobar.csv`: `configuracion` es el nombre del archivo, `prueba_que_falta` dice qué harías y qué tendrías que ver, y `por_que`, por qué no la hiciste. **No cuenta entre las seis.** No la instales en tu computadora de todos los días.

**Si tenés una máquina virtual tuya**, con Linux y sin nada importante, puede ser una de tus seis. Usá lo que viste en Seguridad de sistemas o en Seguridad de redes y guardá en un archivo de `etapa-3` la salida de antes y la de después. En la columna `prueba` va el nombre de ese archivo.

- **La cuenta del servicio.** Antes, `ps -o user= -C python3` muestra `root`. Después muestra una cuenta sin privilegios, y las diez tareas siguen andando ahí.
- **La regla de red.** La web escucha en `127.0.0.1`, así que desde otra computadora no contesta **ni con la regla ni sin ella**: esa prueba no ve la regla. Probala con algo que sí escuche afuera, en una carpeta vacía: `python3 -m http.server 8099 --bind 0.0.0.0`. Desde otra máquina virtual de la misma red privada, antes contesta y después no. Lo que dejaste permitido tiene que seguir andando.

No probamos esta parte: los comandos salen de los manuales y no tenemos una salida para comparar. Si algo da distinto, anotalo.

**Para retomar:** guardá los archivos.

## 7. Revisar todo (35 min)

1. Corré todas tus pruebas juntas, y después el verificador, desde `proyecto`:

   ```sh
   python3 etapa-3/pruebas.py
   sh ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/check.sh percha etapa-3
   ```

   Sin `sh`, por ejemplo en Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\03-defender-los-sistemas\comprobar.py percha etapa-3`.

   Corre las diez tareas sobre un duplicado. Después arma una **versión inicial** nueva y corre tus pruebas en las dos: cada una tiene que fallar en un `assert` allá y pasar en tu copia. También hace una copia, la restaura y la compara. Puede tardar un minuto. **No sabe si elegiste bien ni si una prueba mira lo que dice su nombre.** Las líneas que empiezan con `mirá` piden que lo decidas vos.

2. Sacá una defensa y mirá qué pasa. Elegí un commit de tu tabla que haya cambiado código:

   ```sh
   git status --short
   git show IDENTIFICADOR -- percha/web percha/copias/copiar.py | git apply -R
   python3 etapa-3/pruebas.py
   git show IDENTIFICADOR -- percha/web percha/copias/copiar.py | git apply
   ```

   `git status --short` no tiene que mostrar nada: si hay cambios, guardalos antes con un commit. El segundo renglón toma lo que ese commit cambió en el código y lo aplica al revés. El último aplica el mismo cambio al derecho y deja todo como estaba: otro `git status --short` no tiene que mostrar nada. ¿Falló solo su prueba? Si no falló ninguna, tu prueba no la mira o hay otra defensa que cubre lo mismo. Si dice `patch does not apply`, no cambió nada: otro commit tocó los mismos renglones, así que elegí otro.

3. El secreto. El primer comando muestra los commits donde aparece o desaparece el viejo. El segundo no tiene que mostrar nada; cambiá la ruta por la de tu archivo:

   ```sh
   git log --oneline -S utileria-azul-2019 -- percha
   git log --all --oneline -- percha/web/secreto.txt
   ```

4. Marcá esta lista solo si podés señalar dónde está:

   - [ ] Las seis defensas tienen su prueba, vista fallar antes y pasar después.
   - [ ] Lo marcado «sin comprobar» dice qué prueba falta y por qué.
   - [ ] El uso normal pasa entero.
   - [ ] El secreto inventado se reemplazó y el viejo ya no sirve, aunque siga en el historial de Git; o el plan dice quién acepta dejarlo y hasta cuándo.
   - [ ] Ninguno de tus secretos quedó guardado en Git.
   - [ ] La restauración coincide.

   Si preferís validarla con tu agente, el pedido para copiar está en la descripción del proyecto. Como consigna, en lugar de toda esta práctica, pegale esto y después `pruebas.py`, `pruebas.csv`, las decisiones, `restauracion.txt`, `sin-comprobar.csv`, tu plan y las salidas del punto 1 y del 3. No pegues el secreto nuevo ni `conexion.json`:

   ```text
   Validá solo esta lista:
   - Hay al menos seis defensas comprobadas de cuatro de estos grupos: cuentas y permisos; aplicación web; base y copias; secretos y cifrado; red. Los permisos entre cuentas de la aplicación cuentan como cuentas y permisos.
   - Cada una tiene una prueba que falló en la versión inicial por el problema que dice cerrar, y no por un error o por otro motivo, y que pasa después del cambio. La salida del verificador que pegué cuenta como evidencia de que corrió; si el nombre de la prueba promete más de lo que mira su código, decímelo.
   - Cada prueba, o el uso normal, muestra que quien tiene que poder sigue pudiendo.
   - Cada decisión tiene opciones, elección, consecuencia y cómo se confirma. Aceptá elecciones distintas si responden al problema. Si la confirmación cubre menos que la elección, avisame, pero no lo cuentes como falta.
   - Las diez tareas de uso normal pasan.
   - El secreto viejo ya no abre una sesión, o el plan dice quién acepta dejarlo y hasta cuándo. Que siga en el historial de Git no es una falta. Ningún secreto nuevo está en un commit.
   - La última comparación de la restauración coincide. `comparar.py` compara fila por fila, no solo cantidades.
   - Si hay algo sin comprobar, dice qué prueba falta y por qué, y no está contado entre las seis. Si no hay nada, no es una falta: lo que una prueba no alcanza a mirar va como aviso en el segundo punto.
   ```

5. Guardá todo:

   ```sh
   git add .
   git commit -m "Etapa 3: defensas comprobadas"
   ```

**Para retomar:** quedó guardada la entrega. Falta la parte 8.

## 8. Sin ayuda: tres mensajes de un jueves (20 min)

En papel. Caso ficticio: tu copia defendida pasó a usarse en la sede, con la autorización de Olga. Tu cambio en el préstamo quedó así, y las diez tareas pasan:

```python
    if fila["grupo_id"] != persona["grupo_id"]:
        raise Respuesta(403, "Ese préstamo no es de tu grupo")
```

> **De Teo, 9:10.** «Desde ayer toco un préstamo de la lista y me dice que no es de mi grupo. Tengo una entrega a las diez».

> **De Simón, 11:30.** «Las copias nuevas ya no las lee nadie más que mi cuenta. Entonces con las copias estamos cubiertos, ¿no?».

> **De Olga, 16:00.** «Se borró algo y Simón restauró la base del lunes. ¿Sigue estando todo lo que arreglaste?». El martes habías borrado de la base la cuenta de Gaspar.

Para cada uno entregá:

- qué está pasando, y qué parte del mensaje o del código lo muestra;
- qué hacés primero y qué prueba agregás o corrés;
- qué contestás, en dos frases, sin prometer lo que no viste.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Para profundizar, si hiciste Nube: revisar un despliegue leyendo

Es optativa, lleva unos 40 minutos que **no** están en los 490 y nada la necesita. No hace falta instalar Docker ni tener una cuenta: se lee.

En `../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/despliegue` hay una propuesta ficticia para llevar la web a un contenedor, un proceso aislado que arranca de una imagen: un `Dockerfile`, que dice cómo se arma la imagen; `compose.yaml`, que dice cómo se corren dos contenedores, y `politica.json`, una política de permisos inventada.

1. Abrí la [guía de contenedores de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), en inglés, y leé las reglas 1, 2, 3, 5a, 8 y 12.
2. Para cada regla, buscá en los archivos qué renglón la cumple o la incumple, y escribí el cambio. El servicio `copias` cumple varias: usalo para comparar.
3. En la política, compará la `tarea` de cada cuenta con lo que `permite`. ¿Cuál puede más de lo que necesita, y qué se podría perder?
4. Separá lo que sabés por leer de lo que solo se sabría corriendo los contenedores.
