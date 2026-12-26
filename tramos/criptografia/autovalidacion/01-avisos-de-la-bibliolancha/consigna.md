# Desafío 1 · Elegir la herramienta y comprobar qué detecta en los avisos de una organización

Cubre las clases 1 a 4 y se resuelve con lo visto hasta la 4.

**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 1 usa las clases 1, 3 y 4, y la 4 usa la 2. Son para profundizar: podés saltearlas. Hacé la 2 y la 3: las reglas y el MAC están en el caso. Validá con «esencial».

Una biblioteca que viaja en lancha avisa por pantallas a qué hora pasa por cada muelle. Elegís una herramienta para cada pedido, descubrís qué avisos falsos deja pasar el programa, lo corregís y medís cuánto vale su clave. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la documentación de Python sobre [hmac](https://docs.python.org/es/3/library/hmac.html), [hashlib](https://docs.python.org/es/3/library/hashlib.html) y [secrets](https://docs.python.org/es/3/library/secrets.html). El asistente entra recién para validar.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior. No se instala nada más. Si no podés correrlo, seguí el programa en papel y anotá «leído» en lugar de «ejecutado».
- **Cuánto lleva.** Entre dos horas y dos horas y media. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 5 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Una biblioteca popular recorre los muelles de unas islas en una lancha. En cada muelle hay una pantalla. La oficina le manda avisos por radio: «Pasa a las 11», «Hoy no hay recorrido». Los avisos pasan por un repetidor ajeno, que puede copiarlos, cambiarlos, guardarlos y mandar otros.

Cada aviso es un texto JSON, en bytes, y lleva al lado una **marca**. La oficina y las pantallas tienen la misma clave.

## Los archivos

- [`muelle.py`](muelle.py): el programa de las pantallas. `marcar` calcula la marca y `decidir` contesta qué hacer con un aviso.
- [`casos.py`](casos.py): para probarlo. Trae un caso escrito.
- [`clave_vieja.py`](clave_vieja.py): cómo se hizo la clave, y un aviso que pasó por el repetidor.

Bajá los tres a una misma carpeta, abrí ahí la terminal y corré `python3 casos.py`. En Windows, `py casos.py`. Tiene que decir `coincide`.

## Qué hay que hacer

**1. Cinco pedidos.** Para cada uno escribí contra quién protege, quién tiene la clave (o dónde queda la referencia, si no hay clave), la herramienta y qué queda sin cubrir. La herramienta es una de estas: codificar, hash, MAC, cifrado autenticado, firma o ninguna de las cinco. Si alcanzan dos, va la que pide menos.

- **A. Los avisos.** «Que nadie los cambie ni invente otros en el camino.» Los lee todo el mundo. La oficina y las pantallas pueden tener la misma clave, y de esos equipos no se desconfía.
- **B. Los préstamos.** «Que nadie sepa quién leyó qué, y que se note si tocan la lista.» Se guarda en un disco alquilado. La escribe y la lee solo la oficina.
- **C. El mapa del río.** «Que se note si el archivo no es el que publicamos.» La tripulación lo baja antes de salir, de una carpeta donde escribe mucha gente. No es secreto. La oficina puede dictarle 64 letras y números por teléfono, a una persona que conoce.
- **D. Las constancias.** «Que cualquiera pueda comprobar que la constancia de una donación es nuestra, y que nadie más pueda hacer una.» Se muestran en escuelas, bancos y oficinas que no conocemos.
- **E. El nivel del río.** «Que el número que anota el capitán sea el verdadero.» Lo mira a ojo en una regla y lo escribe.

**2. Qué deja pasar.** Estas son las reglas de la pantalla. Si un aviso rompe más de una, se contesta la del número más bajo.

1. La marca es el HMAC-SHA-256, en hexadecimal, de **todos los bytes del aviso, tal como llegaron**. Si no coincide, `"marca"`.
2. Si el aviso es para otro muelle, `"muelle"`.
3. Vale hasta la hora de `hasta`, ese minuto incluido. Después, `"vencido"`. Las horas son números: `202705141030` es el 14 de mayo de 2027 a las 10:30.
4. El número tiene que ser **mayor** que el del último aviso que se mostró. Si es igual o menor, `"viejo"`.
5. Si pasa las cuatro, `"muestra"`, y su número queda anotado en `estado["ultimo"]`. **Un aviso rechazado no cambia esa anotación.**

`muelle.py` no las cumple todas: tiene más de una falla. Agregá en `casos.py` los casos que hagan falta. Escribí lo esperado con las reglas, antes de correr. La forma es esta:

```python
caso(nombre, cuerpo, marca, ultimo, ahora, esperado, ultimo_despues)
```

- `aviso(numero=42)` da los bytes de un aviso igual al bueno, con ese dato cambiado.
- `marcar(cuerpo, CLAVE)` da la marca que pondría la oficina. `OTRA` es la clave de alguien de afuera.
- Para un aviso cambiado en el camino, usá un cuerpo y la marca de otro.

Tus casos tienen que descubrir cada falla del programa aunque las otras ya estén corregidas. Y si un programa rompe cualquiera de las cinco reglas, alguno tiene que dar `NO COINCIDE`.

**3. El programa corregido.** Corregí `marcar` y `decidir`. Conservá sus nombres y lo que reciben. Usá las funciones de la biblioteca: no escribas una cuenta propia para la marca.

**4. Cuánto vale la clave.** La clave de verdad se hizo con `clave_de`, de `clave_vieja.py`, un minuto cualquiera de mayo de 2027. Quien maneja el repetidor lo sabe.

- ¿Cuántas claves distintas hay que probar, como máximo? Mostrá la cuenta. ¿Cambia algo que la clave tenga 256 bits?
- Encontrala, con el aviso y la marca que trae el archivo. Usá el `marcar` **que recibiste**, porque con ese se marcó. Anotá el minuto y los primeros 8 caracteres de la clave, con `clave.hex()[:8]`.
- Escribí la línea que hace bien una clave nueva. Si repetís la búsqueda con ella y no aparece, ¿qué muestra eso y qué no?
- Decí qué hay que hacer con la clave en uso, y si los avisos recibidos hasta hoy se pueden dar por buenos.

Es una clave inventada, de este desafío. La búsqueda se hace en tu máquina: no se prueba nada contra un sistema.

## Qué tenés que lograr

1. **Cada pedido tiene su herramienta,** y sabés qué deja sin cubrir (parte 1).
2. **Tus casos descubren las fallas.** Lo esperado sale de las reglas, y un programa que rompa una no pasa todos tus casos (parte 2).
3. **Tu programa cumple las cinco reglas** con cualquier aviso, no solo con los tuyos (parte 3).
4. **Sabés cuánto vale la clave** y qué hacer con ella (parte 4).

## Qué entregás

Un solo texto: la tabla de la parte 1, tus líneas `caso(…)`, las funciones `marcar` y `decidir` corregidas, y la parte 4 con el programa que usaste para buscar.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales ni claves verdaderas.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede decir que corrió algo que no corrió, o aprobar de más. No le creas sin mirar:

- **Si dice que tu programa falla,** pedile el aviso, la marca, el último número y la hora. Escribilo como un `caso` y correlo.
- **Si dice que se te escapa una falla,** hacé ese cambio en tu programa corregido y corré tus casos.
- **Si discute una herramienta,** pedile qué dato del pedido la descarta.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las respuestas, un programa que cumple y versiones falladas para probar tus casos. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un caso concreto de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **Dudás entre dos herramientas.** Preguntate quién tiene que poder comprobar y si esa persona podría fabricar una. Volvé a la [lectura 2 de la clase 1](../../clases/01-elegir-por-lo-que-hay-que-proteger/lectura-2.md).
- **Todos tus casos coinciden con el programa recibido.** Tomá las reglas de a una: ¿qué aviso mandaría alguien del repetidor para romper justo esa? Volvé a la [lectura 3 de la clase 4](../../clases/04-mac/lectura-3.md).
- **`NO COINCIDE` y el motivo es el que esperabas.** Mirá el número del final: es lo que quedó anotado.
- **Aparece `TypeError`.** El cuerpo va en bytes, y `aviso(…)` ya los da. A un texto escrito a mano le falta `.encode()`.
- **La búsqueda no encuentra la clave.** Mirá el formato del momento, con ceros: `"2027-05-03 09:15"`. Y que `marcar` sea el que recibiste. Volvé a la [lectura 1 de la clase 2](../../clases/02-aleatoriedad/lectura-1.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los programas y los avisos son propios. Que lo autenticado tiene que cubrir todo lo que se usa, adaptado de [Webhook Security](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
