# Encontrar qué se movió (250 min)

La práctica suma 250 minutos en siete partes. Las seis primeras son un caso completo. **Después de la 6 se puede cortar**, y la 7 conviene hacerla otro día: es un caso nuevo, sin pistas. Las primeras 200 también se pueden repartir en dos o tres veces. Todo queda en `trabajo/`.

**Ayuda permitida: documentación** en las partes 1, 3, 4 y 5: las lecturas, el README del laboratorio, tus clases anteriores y la documentación de Python. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 2, 6 y 7, **sin ayuda**: tus notas, esta consigna y los archivos del caso. Todo es gratis y sin cuenta. Solo la parte 1 y la descarga usan internet.

Necesitás Python 3.9 o posterior. **Si un paso falla, no sigas con el siguiente:** anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos son ficticios.** Las nubes son archivos en tu computadora: nada se conecta a un proveedor.

## 1. La guía de OWASP (15 min)

Está en inglés. En [Infrastructure as Code Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html), leé «Deploy» y «Runtime». Son puntos cortos.

1. ¿Qué es un *ghost resource*, según «Tagging»? ¿Qué tres problemas trae, además del desvío?
2. En «Immutability of infrastructure», ¿qué se hace cuando hay que cambiar algo?
3. En «Logging», ¿en qué momento hay que encender los registros, y para qué sirven después?
4. La guía recomienda vigilar todo el tiempo. ¿Qué necesita tener escrito quien vigila para saber que algo está mal?

Copiá la frase corta en la que te apoyás. La cuarta no la contesta la guía: contestala vos. Si la página no abre, seguí con las lecturas y anotalo.

**Para retomar:** guardá las respuestas.

## 2. La nube como te llega (45 min)

La **Red de Bibliotecas Populares Calafate**, inventada, comprobó su nube entera el 1 de marzo de 2027. Hoy es 6 de abril de 2027. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. Desde marzo hubo **entre cinco y siete cambios**, y nadie llevó la cuenta. Hay de los que rompen una decisión, de los que alguien pidió y están bien, y uno que junta dos piezas.

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/08-repaso-integrador
   python3 nube.py armar
   ```

   En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí. `armar` elige los cambios al azar y te dice el número de tu caso: **anotalo**. Con el mismo número sale el mismo caso; con otro, otro. El 8 no lo uses: es el de la solución.
2. Mirá qué hay en `trabajo/practica/`:

   | Archivo | Qué es |
   | --- | --- |
   | `decisiones.md` | Lo que se decidió, de D1 a D14 |
   | `decidido.json` | Las mismas decisiones, en filas para el programa. Las pasó una persona, y **no prometemos que estén todas** |
   | `pedidos-de-cambio.md` | Los pedidos que llegaron desde febrero, con su estado |
   | `nube/` | La configuración de hoy: `politicas/`, `depositos/`, `credenciales.json`, `contenedor.json`, `cuenta.json` y `registro.json` |
   | `nube/eventos.json` | Lo que anotó el registro el 5 de abril. Es para la parte 6 |
   | `pedidos.csv` | Diez pedidos de acceso, para contestar |
   | `respuesta.sellada` | La lista de cambios. **No la abras todavía** |

   Es un caso para este repaso, y cambia dos cosas de las clases anteriores: hay una sola cuenta, y «copias» corre en un contenedor con su rol, sin una clave guardada.
3. Leé `decisiones.md` entero, con lápiz. **No corrijas nada.**
4. **Contestá los diez pedidos en papel.** Leé las políticas a mano: `politicas/adjuntas.json` dice qué política tiene cada identidad, y puede tener más de una. Para cada pedido mirá:
   - las políticas de quien pide, y la política del depósito;
   - la etiqueta del archivo, si una condición la nombra;
   - la lista de acceso del archivo. `AllUsers` es cualquiera, con cuenta o sin ella;
   - el bloqueo general, en `cuenta.json`. Prendido, tapa lo que se le abre a la gente de afuera.

   Los resultados son los cuatro de la clase 2:

   | Resultado | Cuándo |
   | --- | --- |
   | `permitido` | Algo lo permite y nada lo prohíbe |
   | `está prohibido` | Una línea con `Deny` coincide |
   | `no hay permiso` | Ninguna línea coincide |
   | `no lo puedo evaluar` | Una política que interviene usa algo fuera de D8 |

5. Pasalos a `pedidos.csv`: en `previsto`, el resultado; en `linea`, el `Sid` de la línea que decide. Si decide la lista de acceso, `lista`. Si no decide ninguna, vacío. Si hay más de una, alcanza con nombrar una. Dejá `explicacion` vacía y **marcá los dos en los que tenés menos seguridad**.
6. Recién con los diez contestados, comparalos con el evaluador:

   ```sh
   python3 nube.py pedidos practica
   ```

   Donde difiera, **no cambies `previsto`**: escribí en `explicacion` qué no miraste.
7. ¿Alguno de los diez da algo distinto de lo que dice `decisiones.md`? Anotá cuál. Es tu primera pista, y todavía no se toca.

**Para retomar:** guardá `trabajo/`.

## 3. El comando que compara (50 min)

Abrí `trabajo/comprobar.py`. Cada función mira un área y devuelve una lista de filas: qué se miró, lo esperado y lo observado. El almacenamiento, los tokens de GitHub y el informe ya vienen hechos. Hay cinco huecos: cada uno dice `raise NotImplementedError`, y ese renglón se reemplaza por tu código.

| Hueco | Función | Qué hace |
| --- | --- | --- |
| 5 | `estado` | Devuelve `"igual"`, `"distinto"` o `"no pude"`. Empezá por este |
| 1 | `accesos` | Pasa los cuatro resultados del evaluador a tres: `"permitido"`, `"rechazado"` o `NoPude(linea)` |
| 3 | `contenedor` | Una fila por cada opción que nombre `decidido.json` |
| 4 | `registro` | Una fila por cada campo que nombre `decidido.json`. El campo `lecturas` se arma con una función ya hecha |
| 2 | `credenciales` | Una fila por cada campo de cada credencial decidida, y una más por cada credencial que existe y nadie decidió |

`NoPude` es la tercera salida, y ya viene hecha. Se guarda con su motivo, como lo observado de una fila: `NoPude("falta tal archivo")`. Si un archivo falta, `caso.leer` lanza un `NoPude`, y el programa lo muestra sin que hagas nada.

Dos cosas que ahorran tiempo:

- `for campo, esperado in campos.items():` recorre un diccionario y te da cada nombre con su valor.
- Recorré lo que haya en `decidido.json`. Si escribís los nombres a mano, la fila que sumes después no se va a mirar.

1. **Antes de programar**, contestá: si el evaluador dice «no lo puedo evaluar», ¿qué pasa si lo ponés como «rechazado» y la fila esperaba «rechazado»?
2. Completá un hueco y probá. Repetí con el siguiente:

   ```sh
   python3 revisar.py programa
   ```

   Prueba lo que ya completaste con ochenta nubes chicas, y te dice qué hueco falta. Si uno te frena más de 15 minutos, escribí en castellano qué tiene cada fila y volvé al código.
3. **Probá la tercera salida.** Mové `registro.json` de `trabajo/practica/nube/` a `trabajo/`. **Predecí** qué va a decir el comando y si va a terminar bien. Corré:

   ```sh
   python3 trabajo/comprobar.py practica
   ```

   Volvé a poner el archivo en su lugar.

**Para retomar:** guardá `trabajo/`.

## 4. Lo que encontró (30 min)

1. Corré el comando con todos los archivos en su lugar y guardá lo que muestra. Es tu **informe de antes**:

   ```sh
   python3 trabajo/comprobar.py practica > trabajo/antes.txt
   ```

2. Abrí `trabajo/antes.txt`. Una fila no es un cambio: el mismo cambio puede mover varias. Armá una tabla en papel, con **un renglón por cambio**:

   | Columna | Qué va |
   | --- | --- |
   | Qué cambió | El archivo y el valor. Hay que abrirlo: el comando dice qué da distinto, no por qué |
   | Decisión | De D1 a D13 |
   | Pedido | Su número, y las cuatro preguntas de la lectura 2. Si no hay, «ninguno» |
   | Se queda o vuelve | Lo que decidiste |
   | Al alcance | Quién llega a qué, hoy |

3. Buscá las dos piezas que se juntan. ¿Qué pieza tiene un pedido aprobado? ¿Cuál no? ¿Qué decía el pedido que tranquilizaba, y por qué no alcanzaba?
4. **Numerá los que vuelven, por orden de arreglo**, con el motivo de cada lugar.

**Para retomar:** guardá la tabla.

## 5. Corregir, y recién después mirar la respuesta (40 min)

1. Copiá la carpeta `trabajo/practica/` y llamá `practica-antes` a la copia. Es la nube como te llegó.
2. **Corregí** los archivos de `trabajo/practica/nube/`, en tu orden. Lo inseguro se arregla en su archivo.
3. Lo que se queda se actualiza en `decidido.json`: **solo** las filas que cambia un pedido que pasó las cuatro preguntas. En el cambio que junta dos piezas, cerrá la que nadie pidió. La que tiene pedido puede quedar, con su fila cambiada si tiene una, o volver atrás: escribí qué elegiste.
4. **Predecí** cuántas distintas van a quedar. Corré todo de nuevo, y repetí hasta que diga cero distintas y cero sin comprobar:

   ```sh
   python3 trabajo/comprobar.py practica > trabajo/despues.txt
   ```

   Ese es tu **informe de después**.
5. Escribí en una oración qué podés afirmar con ese cero. Ahora sí, abrí la respuesta:

   ```sh
   python3 nube.py respuesta practica
   ```

6. Compará cambio por cambio. Para cada uno que **se te escapó**, o que decidiste distinto, anotá por qué:
   - ¿no había ninguna fila que lo mirara?
   - ¿la fila avisó, y diste por bueno un pedido que no alcanzaba?
   - ¿lo juntaste con otro cambio?
7. Por lo menos uno no tiene fila: lo dice la respuesta. **Primero sumá la fila** en `decidido.json`, con lo que dice la decisión, y corré el comando: tiene que avisar. Si ya corregiste ese cambio porque lo viste leyendo, sumá la misma fila en `trabajo/practica-antes/decidido.json` y corré `python3 trabajo/comprobar.py practica-antes`. Los campos se llaman como en los archivos de `nube/`. Una fila de `accesos` es así:

   ```json
   {
     "quien": "role/copias",
     "accion": "s3:DeleteObject",
     "recurso": "red-calafate-copias/2027-04-04.db",
     "espero": "rechazado"
   }
   ```

8. Corregí lo que faltaba y comprobá todo:

   ```sh
   python3 trabajo/comprobar.py practica
   python3 revisar.py nube practica
   ```

   El segundo mira más que el tuyo: prueba tu nube también con el bloqueo general apagado y con otras etiquetas. Si dice que falta cerrar una regla, el bloqueo la está tapando.

**Para retomar:** guardá `trabajo/`.

## 6. Lo que pasó, y lo que no podés mirar (20 min)

**Sin ayuda.**

1. Abrí `trabajo/practica/nube/eventos.json`. Tiene lo que el registro anotó el 5 de abril: los pedidos de configuración de los depósitos, de la cuenta y del registro, y lo que se hizo con los archivos de los depósitos elegidos en ese momento. Los cambios en identidades, credenciales y contenedor **no están**. `role/mantenimiento` también cambia el registro; su archivo de políticas trae solo los permisos de S3. Tampoco lo que pasó otro día. En papel:
   - Para cada cambio que corregiste, ¿hay un evento que lo muestre? Anotá la hora y la sesión: el final del `arn`. Si no hay, escribí por qué puede faltar.
   - A las 11:26:31, el agente pidió cambiar la política de las planillas. ¿La cambió? ¿Qué campo lo dice? ¿Vale la pena contárselo a Celia?
   - ¿Se puede decir que nadie leyó los datos que quedaron al alcance? Fijate qué lecturas se anotaban y desde cuándo mira este archivo.
2. Escribí **una página** para Celia: qué queda en manos del proveedor. Por lo menos cinco renglones. En cada uno, qué hace el proveedor, qué podrías mirar vos, si algo, y qué le pedirías. Uno tiene que ser algo que **parece** comprobado por el comando y no lo está.

**Para retomar:** guardá todo. **Podés cortar acá.** La parte 7 sale mejor otro día.

## 7. Otra organización (50 min)

**Sin ayuda, y sin pistas.** Es un ensayo de la evaluación del tramo: tus notas, tu comando y los archivos. Si pasaron muchos días, volvé a leer solo «Para llevarte».

Una orquesta juvenil, inventada, te pasa su nube. Se comprobó entera el 1 de marzo de 2027 y hoy es 6 de abril.

```sh
python3 nube.py armar ensayo
```

Anotá la hora y entregate esto:

1. las decisiones que no tienen fila en `decidido.json`, y las filas que sumaste **antes** de correr nada;
2. los diez pedidos, contestados antes de comparar;
3. el informe de antes y la tabla de cambios, en orden;
4. la nube corregida y el informe de después;
5. los cambios que se te escaparon, con el porqué.

No te decimos qué comando va en cada paso. Cuando creas que terminaste:

```sh
python3 nube.py respuesta ensayo
python3 revisar.py nube ensayo
```

Si a los 50 minutos no llegaste, parás, anotás hasta dónde y seguís después: ese dato te sirve para la evaluación. Para practicar de nuevo, cambiale el nombre a `trabajo/ensayo/` y armá otro.

**Para retomar:** guardá todo antes de abrir la solución.
