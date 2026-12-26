# Solución: el mismo número, otro contenido

Las salidas son reales. Salen del registro de la prueba automática de este laboratorio, el 26 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y pip 24.0. Esa prueba vuelve a correr los comandos de esta página y compara. Donde aparece `…/taller14`, iba la carpeta temporal de esa corrida. No se probó en Windows ni en Mac. Con otra versión de pip, el texto de los mensajes puede cambiar un poco.

## 1. Qué se instala

- **Por qué todos:** alcanza con un paquete sin comprobar para que entre código cambiado. Un archivo a medias da una seguridad que no tiene.
- **El hash de PyPI:** llega del mismo lugar que el paquete. Sirve para notar que un archivo se dañó al bajar. Quien pueda cambiar el paquete en ese lugar también puede cambiar el hash.
- **La gravedad:** dice qué tan serio es el daño, no qué tan probable es que alguien la aproveche.

La aplicación, con los paquetes revisados:

```text
Presupuesto de la reparación 6
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: Paso a la tarde
Total: $ 48.500,00
Lista el 17/03/2027
```

Se instaló `taller-textos` sin que `presupuesto.py` lo nombre. Lo pide `taller-plantillas`. En este archivo está escrito igual, con su versión, porque el inventario ya incluía las indirectas.

**Demuestra** que con esos archivos la aplicación anda. **No demuestra** que los paquetes no tengan fallas.

## 2. El paquete cambiado

pip no protesta. Las últimas dos líneas de la instalación desde `espejo`:

```text
Installing collected packages: taller-textos, taller-importes, taller-fechas, taller-plantillas
Successfully installed taller-fechas-3.10.1 taller-importes-1.4.0 taller-plantillas-2.3.0 taller-textos-1.0.3
```

Y la aplicación:

```text
Presupuesto de la reparación 6
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: Paso a la tarde
Total: $ 48.500,00
Lista el 17/03/2027
Este renglón lo agregó el paquete cambiado.
```

Hay un renglón de más. Las pruebas pasan igual, porque ninguna busca renglones que no espera:

```text
....
----------------------------------------------------------------------
Ran 4 tests

OK
```

El cambiado es `taller-textos`. `pip hash` da lo mismo en las dos carpetas para los otros cuatro archivos:

```text
paquetes/taller_textos-1.0.3-py3-none-any.whl:
--hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
espejo/taller_textos-1.0.3-py3-none-any.whl:
--hash=sha256:7bf9860aaf864711c1b29ad7fc841a596bf2403ab7e1f64fc0ee1599f79e4169
```

pip no compara `RECORD` con el código. Y acá tampoco habría servido: se rehízo junto con el código, y los dos están en el mismo zip.

**Demuestra** que el nombre y la versión no alcanzan. **No demuestra** quién lo cambió ni cuándo. El paquete agrega un renglón, y con los mismos permisos podría haber leído los datos de las reparaciones.

## 3. Fijar el contenido

Los hashes se toman de `paquetes/`, que es lo que alguien revisó. Tomarlos de `espejo/` aprobaría lo que haya ahí.

Con tres hashes, pip no instala nada. El mensaje, desde `espejo`:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements. Here is a list of those requirements along with the hashes their downloaded archives actually had. Add lines like these to your requirements files to prevent tampering. (If you did not enable --require-hashes manually, note that it turns on automatically when any package has a hash.)
    taller-textos==1.0.3 --hash=sha256:7bf9860aaf864711c1b29ad7fc841a596bf2403ab7e1f64fc0ee1599f79e4169
```

`pip list` muestra solo `pip`, o `pip` y `setuptools` en versiones anteriores de Python. El hash que ofrece, `7bf9860a…`, es el del archivo **cambiado**: pip lo calculó con lo que encontró en `espejo`. Copiarlo dejaría aprobado el cambio, y después pip rechazaría el archivo bueno.

Con los cuatro hashes, el archivo queda así:

```text
# --no-index: pip no busca en internet, solo en la carpeta que le indiques.
--no-index
taller-fechas==3.10.1 \
    --hash=sha256:c0b39c264e0d077dd971c8dde1293d87df1260900a8fb28e17bb97567881a79c
taller-importes==1.4.0 \
    --hash=sha256:04272147c577f9453813374cd840879836e4bc7d9f1fa70bf151eaec9ccd8a54
taller-plantillas==2.3.0 \
    --hash=sha256:849695e33714f7bbf782acbd6b56852cfd63870f456418a8b7ddec07c90317df
taller-textos==1.0.3 \
    --hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
```

La instalación desde `espejo`, ahora:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. If you have updated the package versions, please update the hashes. Otherwise, examine the package contents carefully; someone may have tampered with them.
    taller-textos==1.0.3 from file:///…/taller14/espejo/taller_textos-1.0.3-py3-none-any.whl (from -r requirements.txt (line 9)):
        Expected sha256 08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
             Got        7bf9860aaf864711c1b29ad7fc841a596bf2403ab7e1f64fc0ee1599f79e4169
```

`Expected` es lo que dice `requirements.txt`. `Got` es lo que tenía el archivo que llegó. Desde `paquetes`, en ese mismo entorno, la instalación termina bien y el presupuesto sale sin el renglón de más.

En `entorno-espejo`, en cambio:

```text
Requirement already satisfied: taller-fechas==3.10.1 in ./entorno-espejo/lib/… (from -r requirements.txt (line 3)) (3.10.1)
Requirement already satisfied: taller-importes==1.4.0 in ./entorno-espejo/lib/… (from -r requirements.txt (line 5)) (1.4.0)
Requirement already satisfied: taller-plantillas==2.3.0 in ./entorno-espejo/lib/… (from -r requirements.txt (line 7)) (2.3.0)
Requirement already satisfied: taller-textos==1.0.3 in ./entorno-espejo/lib/… (from -r requirements.txt (line 9)) (1.0.3)
```

Termina sin error y el renglón de más sigue ahí. pip encontró instalado un paquete con ese nombre y esa versión, y no buscó ningún archivo para comparar. Un equipo que instaló antes del arreglo se rehace con un entorno nuevo. También sirve `--force-reinstall`, que vuelve a instalar todo y ahí sí compara. Que hoy pip rechace el paquete no dice qué hizo mientras estuvo instalado: eso hay que averiguarlo aparte.

**Demuestra** que pip rechaza este cambio al instalar. **No demuestra** que lo ya instalado esté bien.

## 4. Tres avisos

La búsqueda de `leer(`, sin la ruta completa:

```text
taller_importes.py:11:def leer(texto):
```

Es la definición, y nadie la llama.

| Aviso | ¿Es mi versión? | ¿Llego? | ¿Quién escribe los datos? | Decisión | Qué me haría volver a mirarlo |
| --- | --- | --- | --- | --- | --- |
| A, `taller-plantillas` 2.3.0 | Sí: hasta 2.3.0 | Sí: `presupuesto.py` llama a `completar` | El cliente escribe su nota | **Primero.** Actualizar a 2.3.1 | Que alguien vuelva atrás la versión: lo avisa la prueba |
| B, `taller-importes` 1.4.0 | Sí: hasta 1.4.0 | No: la aplicación usa `mostrar`, y ningún paquete llama a `leer` | No llega ninguno | Anotarlo. No hay corregida | Que alguien use `leer`, o que salga una versión corregida |
| C, `taller-fechas` 3.10.1 | **No:** el rango termina en 3.9.4 | Sí, pero no importa | No importa | No nos afecta. Queda anotado con qué versión se comparó | Que el aviso cambie su rango, o que alguien baje la versión |

3.10.1 viene después de 3.9.4: en la segunda parte, 10 es mayor que 9.

La nota de la reparación 7 dice `¿Cuánto les sale? {repuesto}`. El presupuesto que recibiría Ana:

```text
Presupuesto de la reparación 7
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: ¿Cuánto les sale? $ 31.200,00
Total: $ 48.500,00
Lista el 17/03/2027
```

`$ 31.200,00` es lo que paga el taller por el repuesto, un dato de la hoja interna. `completar` puso la nota y después siguió reemplazando campos sobre el texto ya armado. Es lo mismo que una inyección: un dato ajeno que se vuelve a leer como parte de la plantilla. Con `{total}` pasa lo mismo, aunque ese dato el cliente ya lo ve. Con `{cliente}` no pasa nada: ese campo se reemplaza antes de poner la nota. Una prueba con `{cliente}` pasaría también con la versión vieja, y no cuidaría nada.

**El orden de la gravedad** daba C, B, A. El que corresponde es el inverso, porque el crítico no es de esta versión y al alto no se llega. No siempre se da vuelta: acá se dio así por los datos.

Hay otra mejora posible, que no reemplaza a la actualización: que `presupuesto` no le pase a `completar` los datos que el cliente no tiene que ver. Limita lo que puede mostrar una falla parecida.

**Demuestra** que la nota puede mostrar un dato interno. **No demuestra** que alguien ya lo haya hecho: habría que buscar notas con llaves entre las reparaciones guardadas.

## 5. Actualizar y probar

La prueba nueva:

```python
    def test_la_nota_no_completa_otros_campos(self):
        texto = presupuesto({**REPARACION, "nota": "¿Cuánto les sale? {repuesto}"})
        self.assertIn("Nota del cliente: ¿Cuánto les sale? {repuesto}\n", texto)
        self.assertNotIn("31.200", texto)
```

Con la versión 2.3.0, los renglones que importan de `antes.txt`:

```text
FAIL: test_la_nota_no_completa_otros_campos (test_presupuesto.Presupuesto.test_la_nota_no_completa_otros_campos)
AssertionError: 'Nota del cliente: ¿Cuánto les sale? {repuesto}\n' not found in 'Presupuesto de la reparación 6\nCliente: Ana Rivas\nTrabajo: Cambio de pantalla\nNota del cliente: ¿Cuánto les sale? $ 31.200,00\nTotal: $ 48.500,00\nLista el 17/03/2027\n'
Ran 5 tests
FAILED (failures=1)
```

Con el número cambiado y el hash viejo:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. If you have updated the package versions, please update the hashes. Otherwise, examine the package contents carefully; someone may have tampered with them.
    taller-plantillas==2.3.1 from file:///…/taller14/paquetes/taller_plantillas-2.3.1-py3-none-any.whl (from -r requirements.txt (line 7)):
        Expected sha256 849695e33714f7bbf782acbd6b56852cfd63870f456418a8b7ddec07c90317df
             Got        e98f2db5f6ec12e3e0bcf422639635db5d5f3130db9ddf8e57c6216473ca09f2
```

Es el mismo mensaje de la parte 3 y la causa es otra: acá el archivo es el bueno, y lo que quedó atrasado es la referencia. El mensaje dice que son distintos. Para saber por qué, se mira qué cambió uno mismo y de dónde salió el archivo.

`requirements.txt`, terminado:

```text
# --no-index: pip no busca en internet, solo en la carpeta que le indiques.
--no-index
taller-fechas==3.10.1 \
    --hash=sha256:c0b39c264e0d077dd971c8dde1293d87df1260900a8fb28e17bb97567881a79c
taller-importes==1.4.0 \
    --hash=sha256:04272147c577f9453813374cd840879836e4bc7d9f1fa70bf151eaec9ccd8a54
taller-plantillas==2.3.1 \
    --hash=sha256:e98f2db5f6ec12e3e0bcf422639635db5d5f3130db9ddf8e57c6216473ca09f2
taller-textos==1.0.3 \
    --hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
```

Tener también el hash de la 2.3.0 en esa línea no estaría mal para pip, pero no sirve de nada: la línea pide la 2.3.1.

`despues.txt`, menos el tiempo, que cambia:

```text
.....
----------------------------------------------------------------------
Ran 5 tests

OK
```

La reparación 7 con la versión nueva:

```text
Presupuesto de la reparación 7
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: ¿Cuánto les sale? {repuesto}
Total: $ 48.500,00
Lista el 17/03/2027
```

La nota sale como se escribió. La reparación 6 da lo mismo que en la parte 1.

El verificador:

```text
== El archivo de versiones
bien  con --require-hashes se instala desde los paquetes revisados
bien  están los cuatro paquetes que usa la aplicación
bien  taller-plantillas quedó en la versión corregida
bien  si cambian taller-fechas sin cambiarle la versión, pip lo rechaza
bien  si cambian taller-importes sin cambiarle la versión, pip lo rechaza
bien  si cambian taller-plantillas sin cambiarle la versión, pip lo rechaza
bien  si cambian taller-textos sin cambiarle la versión, pip lo rechaza
bien  el paquete cambiado del espejo se rechaza
== La aplicación y tus pruebas
bien  el presupuesto común sale como antes
bien  la hoja interna sale como antes
bien  una nota con {repuesto} no muestra lo que paga el taller
bien  con tus versiones pasan tus 5 pruebas
bien  si vuelve la falla del aviso A, falla al menos una
Todo bien.
```

**Demuestra** que la falla del aviso A no se da con esta nota y que lo demás sigue andando. **No demuestra** que la 2.3.1 no tenga otras fallas, ni que nadie las conozca.

## 6. Lo que sugirió el asistente

| Paquete | ¿Existe? | ¿Es el que buscaba? | ¿Quién lo mantiene? | ¿Hace falta? |
| --- | --- | --- | --- | --- |
| `precios-csv-facil` | No | No hay qué comparar | Nadie | No |
| `taller-importe` | Sí | No. Se parece a `taller-importes`, le falta una letra, y copia su descripción | Una cuenta sin otros paquetes ni repositorio. No se sabe quién | No |
| `lectura-planillas` | Sí | Sí: lee CSV, y es lo que dice ser | Tres personas, con actividad reciente | No para este archivo: son dos columnas, y suma diez paquetes |

**Decisión:** ninguno. `csv` viene con Python y lee este archivo. Si el proveedor empieza a mandar `.xlsx`, `lectura-planillas` vuelve a ser una opción razonable, y ahí se miran también los otros nueve. `precios-csv-facil` no se instala tampoco si un día aparece: alguien pudo registrar el nombre porque los asistentes lo sugieren. De `taller-importe` no se puede afirmar que sea malicioso. Alcanza con que no se sabe quién lo hizo y con que no hace falta.

Una lista posible:

1. ¿Hace falta? Primero, la documentación de Python y lo que ya está instalado.
2. ¿Existe? En el índice, con el nombre exacto.
3. ¿Es ese? Desde la página del proyecto hacia el índice, y no por parecido.
4. ¿Quién lo mantiene? Repositorio, fecha de la última versión, cómo contesta los avisos.
5. ¿Qué más trae? Sus dependencias.
6. Si entra: versión, hash y una línea que diga por qué.

**Instalarlo para mirar** es tarde. Según el paquete, instalar puede correr código suyo, e importarlo corre todo lo que tenga adentro. Se mira antes, en la página y en el repositorio.

## 7. Sin ayuda: el vivero

| Orden | Aviso | Por qué |
| --- | --- | --- |
| 1 | **Q**, `vivero-planos` 1.4.2 | Está en el rango. La aplicación llama a `dibujar` con archivos que sube cualquier cliente, y puede mostrar archivos del servidor |
| 2 | **P**, `vivero-textos` 0.9.5 | Está en el rango. Se llega a través de `imprimir`. Los nombres los escribe el personal, así que está menos expuesto. Hay versión corregida |
| 3 | **R**, `vivero-etiquetas` 2.10.0 | No nos afecta: 2.10.0 viene después de 2.9.3 y es la corregida. Se anota |

Actualizar P lleva poco y se puede hacer el mismo día, incluso mientras se resuelve cómo cortar Q. Lo que no conviene es dejar Q abierta hasta terminar con P.

**Las notas:**

1. **No se sostiene.** R es el único crítico, y la versión instalada no está en el rango.
2. **No se sostiene la conclusión.** El código propio no llama a `recortar`, eso es cierto. Pero llama a `imprimir`, que sí la llama. P nos toca.
3. **No se sostiene.** No se puede actualizar, y se puede cortar el camino.
4. **No se sostiene.** El hash dice que son los archivos que se anotaron. Los de P y Q son justo los que tienen la falla.
5. **Se sostiene.** `already satisfied` mira el nombre y la versión. No comparó ningún hash.

**Q, hoy:** apagar la subida y el dibujo de planos hasta que haya una versión corregida. Otra salida es correr `dibujar` aislado, sin acceso a los archivos del servidor. Limitar qué planos se aceptan sirve solo si se conoce bien la falla y se cubren todos los casos, y el aviso no da ese detalle. Se anota qué se apagó y cuándo se vuelve a mirar.

**P:** `vivero-textos==0.9.6`, con el hash de esa versión, tomado de un archivo revisado. Hay que mirar que `vivero-etiquetas` acepte la 0.9.6. La prueba llama a la parte que imprime etiquetas con un nombre largo de los que describe el aviso, y le pone un tiempo máximo. Tiene que fallar con la 0.9.5.

**Lo que dejó abierto la nota 5:** crear un entorno nuevo e instalar ahí con `--require-hashes`, y pasar la aplicación a ese entorno. Otra manera es reinstalar todo con `--force-reinstall`.

**Qué no se puede saber:** si alguien ya usó la falla de Q, de dónde salieron los hashes, si lo instalado antes tenía otro contenido, y si esos paquetes traen otros que no están en la lista.
