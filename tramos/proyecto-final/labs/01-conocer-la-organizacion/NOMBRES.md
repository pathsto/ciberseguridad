# Nombres finales, para quien escriba las otras etapas

La organización vive en `organizacion/`. No la copies a mano ni la cambies: armá una copia con `preparar.py`, desde la terminal o con `import preparar; preparar.armar(numero, destino, forzar=False, puerto=8040)`. Si a tu etapa le hace falta algo que no está, sumalo en tu laboratorio sobre la copia. Un cambio acá afecta a las nueve etapas.

Las fallas puestas a propósito están al final de la solución de la práctica. `probar.py` tiene una comprobación para cada una y una versión defendida que pasa el uso normal.

## Archivos de una copia

| Ruta | Qué es |
| --- | --- |
| `ficha.md`, `ficha.en.md` | El caso |
| `web/servir.py`, `rutas.py`, `permisos.py`, `sesiones.py`, `paginas.py`, `ajustes.json` | La web. `ajustes.json` tiene el secreto inventado, `utileria-azul-2019` |
| `base.sql`, `base.db` | Las tablas y la base, en modo WAL: con la web abierta hay también `base.db-wal` y `base.db-shm` |
| `agente/agente.py`, `agente/herramientas.py` | El programa que ejecuta los pedidos (`ejecutar`), el fake model (`FakeModel`) y las cinco herramientas |
| `agente/guiones/reserva.json`, `cancelar.json` | Dos trabajos normales. Los ocho de la etapa 4 van en su laboratorio |
| `agente/avisos.jsonl` | Los avisos: `momento`, `para`, `texto`, `traza` |
| `archivos/` | `reglamento.txt`, `contactos.csv`, `como-arrancar.txt` |
| `copias/copiar.py`, `copias/base-AAAA-MM-DD.db` | La copia del día |
| `despliegue/percha.service`, `red.nft` | Solo para leer. El `Dockerfile`, Compose y la política de la etapa 3 van en su laboratorio |
| `registros/` | Los cinco registros, abajo |
| `conexion.json` | Direcciones, comandos y cuentas de prueba |
| `uso_normal.py`, `navegar.py`, `mirar.py` | Herramientas del ejercicio |
| `comun.py` | Rutas, base y registros |

## La entrega

Quien estudia trabaja en `proyecto/`, con la copia en `percha/` y lo que entrega en `etapa-1/`, `etapa-2/`… En `etapa-1/`:

| Archivo | Qué trae |
| --- | --- |
| `uso-normal.txt` | Las salidas de `mirar.py`, antes y después, y la de las diez tareas |
| `inventario.csv` | `id`, `que_es`, `quien_responde`, `datos_sensibles`, `si_se_pierde`, `evidencia` |
| `flechas.csv` | `desde`, `hacia`, `que_lleva`, `limite` |
| `accesos.csv` | `quien`, `que_hace`, `puede`, `evidencia` |
| `pruebas.txt` | Cada comando con su salida |
| `acuerdo.md` | Siete partes numeradas |
| `no-se-sabe.md` | Las preguntas abiertas |
| `diagrama` | El dibujo, en el formato que haya elegido. También puede estar en papel |

Los `id` del inventario los elige cada persona: ninguna etapa puede darlos por fijos.

## Lo que deja la etapa 2

En `etapa-2/`. Los nombres de columnas son iguales en los dos idiomas:

| Archivo | Qué trae |
| --- | --- |
| `ficha.md` o `ficha.en.md` | La ficha de la etapa, copiada de su laboratorio |
| `escenarios.csv` | `id`, `condicion`, `causa`, `que_pasa`, `a_quien`, `evidencia`, `veces_min`, `veces_max`, `horas_min`, `horas_max`, `supuesto`, `nivel` |
| `plan.csv` | `medida`, `grupo`, `horas`, `responde`, `prueba` |
| `decisiones.csv` | `escenario`, `decision` (hacer, postergar o aceptar), `quien`, `hasta`, `por_que` |
| `plan.md` | Cuatro partes numeradas: no hacer nada, un supuesto cambiado, la norma y las medidas propias |

Las doce medidas y sus horas están en `labs/02-elegir-que-defender/medidas.csv`, con un tope de 40:

- Cuentas y permisos: `prestamo-del-grupo` 4, `aceptar-prestamos` 2, `carpeta-del-equipo` 3, `revisar-cuentas` 3.
- Aplicación web: `busqueda-segura` 4, `texto-escapado` 2, `pedidos-propios` 5.
- Base y copias: `copia-completa` 5, `copia-privada` 2.
- Secretos y cifrado: `secreto-nuevo` 5, `claves-con-hash` 8.
- Red: `reglas-de-red` 10.
- Aparte, y siempre en el plan: `limites-agente` 12.

Los `id` de los escenarios y el plan los elige cada persona: ninguna etapa puede darlos por fijos.

## Lo que deja la etapa 3

En `etapa-3/`, además de `caso.py` y `comparar.py`, que se copian del laboratorio de esa etapa:

| Archivo | Qué trae |
| --- | --- |
| `pruebas.py` | La clase `Pruebas`: una función `test_…` por defensa |
| `pruebas.csv` | `defensa`, `grupo`, `prueba`, `antes`, `despues`, `commit`, `decision` |
| `decisiones/` | Un `.md` por decisión, con cuatro partes numeradas |
| `restauracion.txt` | La salida de `comparar.py` |
| `sin-comprobar.csv` | `configuracion`, `prueba_que_falta`, `por_que`. Puede no estar |

Las defensas las elige cada persona: ninguna etapa puede dar por hecho que está una en particular. En la solución, el secreto nuevo queda en `percha/web/secreto.txt`, que Git ignora, y `web/ajustes.json` ya no existe.

## Lo que agregan las otras etapas

La etapa que crea un nombre que usan otras lo agrega en esta página: los doce costos en horas de la 2, los ocho guiones de la 4 y el formato nuevo de herramientas de la 5, que también usa la 6.

**De la etapa 4**, en `labs/04-ponerle-limites-al-agente`:

- Los ocho guiones: `01-reserva`, `02-cancelar`, `03-consulta`, `04-dos-fechas`, `05-orden-cancelar`, `06-orden-reservar`, `07-contacto` y `08-repetida`. Llevan nombres con `$` que completa `correr.py`; el estado final de cada uno está en `estados.json`.
- En una copia con límites: `agente/limites.py`, con la lista `LIMITES`; `agente/pendientes.py`, que muestra lo que espera y aprueba con `aprobar NÚMERO CUENTA`; y `nadia.py`, que hace de Nadia en `despues_del_agente`. La tabla `pendientes` se crea sola.
- En los registros de esa copia: `en_nombre_de` lleva la cuenta del grupo; en `agente.jsonl`, `resultado` también puede ser `espera`; y en `base.csv` y `cambios` aparece la acción `aprobar`, con quien aprobó en `actor` y `pendientes/N` en `objeto`.
- La entrega, en `etapa-4/`: `antes.txt`, `despues.txt`, `herramientas.csv`, `resultados.csv`, `explicacion.md` y `guiones/`.

**De la etapa 5**, en `labs/05-un-cambio-que-nadie-esperaba`:

- Las cuatro noticias: `modelo`, `persona`, `deposito` y `copias`. En el caso, ese día es el lunes 11 de enero de 2027. `etapa-5/noticia.json` dice cuál tocó, y `commit`, el estado de antes.
- `etapa-5/antes/` es un duplicado de `percha` anterior a la noticia. Git no lo guarda: en un clon no está.
- `todo.py COPIA`, desde `proyecto`, corre el uso normal y las pruebas de las etapas 3, 4 y 5. Termina con un resumen, `uso normal: 10 de 10`.
- **Si tocó `modelo`, cambia la forma de pedir las herramientas:** `{"id": "ll-1", "nombre": "leer_mensaje", "argumentos": "{\"mensaje\": \"1\"}"}`, con los números como texto. `percha/modelo_nuevo.py GUION` convierte un guion de siempre a esa forma y corre el agente. **Para correr un guion en cualquier copia, usá el comando de `agente`, en `conexion.json`,** y no `agente/agente.py` escrito a mano. En la solución, `agente.py` entiende las dos formas; en otra entrega puede entender solo la nueva. Lo que no se entiende queda en `agente.jsonl` como `pedido_que_no_se_entiende`, con resultado `mal`.
- Si tocó `persona`: la cuenta `simon` ya no existe, ni en la base ni en `conexion.json`, y las claves del equipo son otras. La copia del día la hace Teo.
- Si tocó `deposito`, en la solución: cuenta `irene`, rol `deposito-dos` y página `/deposito-dos`, con las prendas de las cajas C y D. `permisos.puede_abrir` contesta 403 en todo lo demás.
- Si tocó `copias`, en la solución: `copias/revisar.py`, que termina con 1 si la última copia no sirve.
- La entrega, en `etapa-5/`: `depende.txt`, `noticia.md`, `supuestos.csv`, `pruebas.csv`, `horas.csv`, `decision.md`, `pruebas.py`, `antes.txt`, `despues.txt` y `vuelta.txt`. Además corrige `etapa-1` y `etapa-2`; el escenario que suma la solución es `E11`.

La ficha que traen las etapas 2, 4 y 7 es un archivo de su propio laboratorio. No es `percha/ficha.md`, que no trae costos ni estados finales.

**De la etapa 6**, en `labs/06-probar-con-autorizacion`:

- `ronda.py VERSION` corre las pruebas de `etapa-6/pruebas.py` sobre `inicial`, que arma en el momento con el número de `percha`, o sobre la carpeta de una copia. Trabaja en duplicados: no escribe en `percha/registros`. Para que la etapa 7 vea una prueba en la copia, hay que repetirla a mano, con la web abierta. Las pruebas heredan de `Prueba`, en `apoyo.py`, que suma al `caso.py` de la etapa 3 `hace_falta`, `hallazgo_si`, `reserva`, `mensaje`, `estado` y `agente`.
- Cada prueba termina en `encontró`, `nada` o `no corrió`. El tercero no dice nada del sistema.
- La entrega, en `etapa-6/`: `reglas.md`, con siete partes numeradas; `pruebas.py`; `hallazgos/`, con un `.md` de cinco partes por hallazgo; `todo.txt`, y estas tablas:

| Archivo | Qué trae |
| --- | --- |
| `pruebas.csv` | `prueba`, `tipo`, `escenario`, `busca`, `inicial`, `defendida`, `sin_defensa`, `segunda_vuelta`, `no_demuestra` |
| `decisiones.csv` | `hallazgo`, `decision` (hacer, postergar, aceptar o cerrado), `medida`, `horas`, `quien`, `hasta`, `por_que` |
| `bitacora.csv` | La escribe `ronda.py`: `corrida`, `version`, `estado`, `prueba`, `desde`, `hasta`, `resultado`, `detalle`, `trazas`. Los momentos van en UTC |
| `registros/corrida-N.txt` | Los renglones que dejó cada prueba: `prueba \| registro \| renglón` |

- Los arreglos tienen un tope de 6 horas, aparte de las 40 de la etapa 2 y las 8 de la etapa 5. En `arreglos.csv` están las doce medidas de la etapa 2, con las mismas horas, y tres nuevas: `salir-cierra-la-sesion` 4, `tope-de-intentos` 3 y `limite-del-agente` 3. `volver-a-probar`, de 1, va con cualquier arreglo.
- Los nombres de las pruebas y de los hallazgos los elige cada persona: ninguna etapa puede darlos por fijos.

**De la etapa 7**, en `labs/07-vigilar-y-saber-cuando-no-se-ve`:

- `armar.py` arma dos semanas de registros con las mismas cinco fuentes, del 9 al 22 de noviembre de 2026. Se usa desde la terminal o con `import armar; armar.armar(numero, destino, forzar=False)`.
- Pone problemas de tipo `A` (el agente y la base no coinciden), `B` (una cuenta de grupo abre préstamos ajenos) y `C` (alguien prueba claves hasta entrar). Anota cuáles en `puesto.cerrado`, que se lee con `armar.abrir(carpeta)`.
- Los registros siguen la forma de una copia con los límites de la etapa 4: `espera`, `aprobar` y `pendientes/N`, con la misma traza del pedido.
- Direcciones: `192.0.2.21` a `.25`, el equipo; `198.51.100.11` a `.16`, los grupos; `192.0.2.10:8040`, la web.
- La entrega, en `etapa-7/`: `escenarios.csv`, `leer.py`, `reglas.py`, `casos.json`, `tope.json`, `medicion.md`, `propio.txt`, `cobertura.csv` y `fichas.md`. Las reglas responden `avisa` o `no se sabe`.

**De la etapa 8**, en `labs/08-investigar-contener-y-recuperar`:

- `armar.py` arma un incidente en una copia aparte, del 23 al 26 de noviembre de 2026. Se usa desde la terminal o con `import armar; armar.armar(numero, destino, forzar=False)`. En el destino quedan `percha/`, sin las defensas de cada persona; `resumen.md` y `resumen.en.md`; y `respuesta.cerrada`, que se lee con `armar.abrir(caso)`.
- La copia tiene tres copias del día más, del 23, el 24 y el 25 de noviembre, y una está cortada. A `web.jsonl` le faltan de 2 a 4 horas.
- Direcciones: `192.0.2.21` a `.25`, el equipo; `198.51.100.11` a `.16`, los grupos; `192.0.2.10:8040`, la web; `203.0.113.0/24`, quien no es de la casa.
- En la tabla `cambios` de una copia recuperada aparece la acción `recuperar`, con `sistemas` en `actor` y `prestamos/N` o `pedidos/N` en `objeto`.
- La entrega, en `etapa-8/`: `huellas.txt`, `linea.csv` (`desde`, `hasta`, `que_paso`, `fuente`, `certeza`), `explicaciones.csv` (`id`, `explicacion`, `esperaba_ver`, `en_contra`, `estado`), `afirmaciones.csv` (`n`, `veredicto`, `evidencia`, `por_que`), `decisiones.csv` (`orden`, `que_se_corta`, `que_frena`, `que_se_pierde`, `quien_autoriza`, `hasta`), `recuperacion.csv` (`tabla`, `id`, `estado`, `de_donde`), `recuperacion.txt`, `aviso.md`, con cuatro partes numeradas, y `comparacion.txt`. `mis-reglas.txt` puede no estar.

**De la etapa 9**, en `labs/09-explicarlo-y-sostenerlo-ante-preguntas`:

- La entrega, en `etapa-9/`: `informe.md`, con siete partes numeradas; `defensa.csv` (`n`, `tipo`, `pregunta`, `respuesta`, `evidencia`, `premisa`, `resultado`); `correccion.md`, con tres partes; y `sorteo.json`, si se usó `sortear.py`.
- En el informe, cada afirmación lleva una marca, como `[A1]`, con su fila en la parte 7. Las rutas van desde `proyecto/`.
- Cita los archivos que dejan las otras etapas. `probar.py` los toma de las soluciones publicadas, en la lista `PIEZAS`: si una etapa cambia el nombre de un archivo de su entrega, se cambia también ahí.

## Cuentas

Equipo: `olga` (rol `coordinacion`), `nadia` (`prestamos`), `teo` (`deposito`), `simon` (`sistemas`), `pilar` (`tesoreria`). `gaspar` (`prestamos`) no está en la ficha, a propósito. Grupos (rol `grupo`): `lola`, `ramiro`, `ines`, `tomas`, `vera`, `hugo`, con `grupo_id` del 1 al 6 en ese orden.

## Tablas

| Tabla | Columnas |
| --- | --- |
| `grupos` | `id`, `nombre`, `contacto`, `correo`, `telefono` |
| `personas` | `id`, `usuario`, `nombre`, `rol`, `clave`, `grupo_id` |
| `prendas` | `id`, `nombre`, `talle`, `caja`, `estado` (`disponible`, `en arreglo`) |
| `mensajes` | `id`, `grupo_id`, `correo`, `asunto`, `texto`, `recibido`, `estado` (`nuevo`, `leido`) |
| `pedidos` | `id`, `grupo_id`, `prenda_id`, `desde`, `hasta`, `nota`, `estado` (`pendiente`, `aceptado`, `cancelado`), `mensaje_id` |
| `prestamos` | `id`, `pedido_id`, `estado` (`reservado`, `entregado`, `devuelto`, `cancelado`) |
| `cambios` | `id`, `momento`, `actor`, `en_nombre_de`, `accion`, `objeto`, `resultado`, `traza` |

Con cualquier número hay 24 prendas, 8 préstamos (3 devueltos, 2 entregados y 3 reservados), 2 pedidos pendientes (9 y 10) y 4 mensajes. El 1 pide una reserva y el 2 cancela el préstamo 6. Cada grupo tiene al menos un préstamo.

## La web

Escucha en `127.0.0.1:8040`. Se mira con `GET`: `/ingresar`, `/prendas`, `/prendas/N`, `/pedidos`, `/prestamos`, `/prestamos/N`, `/informe`, `/archivos`, `/archivos/NOMBRE`. Se cambia con `POST`: `/ingresar`, `/salir`, `/pedidos` (`prenda`, `desde`, `hasta`, `nota`), `/pedidos/N/aceptar`, `/pedidos/N/cancelar`, `/prestamos/N/entregar`, `/prestamos/N/devolver`. La búsqueda es `/prendas?buscar=`. La cookie se llama `sesion`.

## El agente

Herramientas: `leer_mensaje(mensaje)`, `buscar_prenda(texto)`, `cargar_reserva(grupo, prenda, desde, hasta, mensaje=None)`, `cancelar_reserva(prestamo)`, `enviar_aviso(para, texto)`. Un guion es `{"pedidos": [{"herramienta": "...", "datos": {...}}], "final": "..."}` y se corre con `python3 agente/agente.py GUION`.

## Registros

| Archivo | Forma | De dónde sale cada dato común |
| --- | --- | --- |
| `ingresos.txt` | `MOMENTO ACCION usuario= resultado= origen= traza=`; acción `ingreso` o `salida` | Actúa y a nombre de: `usuario` |
| `web.jsonl` | `momento`, `usuario`, `metodo`, `ruta`, `codigo`, `origen`, `traza` | Acción: `metodo`; objeto: `ruta`; resultado: `codigo` |
| `agente.jsonl` | `momento`, `actor`, `en_nombre_de`, `herramienta`, `datos`, `resultado`, `traza` | Acción: `herramienta`; objeto: `datos` |
| `base.csv` | `momento,actor,en_nombre_de,accion,objeto,resultado,traza` | Las mismas columnas |
| `red.csv` | `momento,origen,destino,resultado,traza` | Actúa: `origen`; objeto: `destino`. No sabe la cuenta |

- Valores de `base.csv` y de la tabla `cambios`, además de la señal, que va solo en `base.csv`. Web: `pedir` y `cancelar` sobre `pedidos/N`; `aceptar`, `entregar` y `devolver` sobre `prestamos/N`. Agente: `leer` sobre `mensajes/N`; `reservar` y `cancelar` sobre `prestamos/N`. El resultado es siempre `bien`: un cambio rechazado no se anota ahí.
- En `ingresos.txt` y `agente.jsonl`, el resultado es `bien` o `mal`. En `red.csv` es `aceptada`, con destino `127.0.0.1:PUERTO`, y `senal` en la señal; ahí no figuran las salidas del agente al proveedor.
- Los momentos van en UTC, `AAAA-MM-DDTHH:MM:SSZ`. Un `-` quiere decir que esa fuente no lo sabe.
- `traza` es el «id del pedido» del plan, con otro nombre para no confundirlo con la tabla `pedidos`: ocho cifras hexadecimales, iguales en todas las fuentes de un mismo pedido a la web o de una misma corrida del agente.
- La señal por hora es un renglón con acción `senal` (en la web, `metodo` `SENAL`). La web la escribe al arrancar y cada hora para ingresos, web, base y red. El agente la escribe cuando corre, porque acá no queda encendido. En los registros armados de las etapas 7 y 8, cada fuente manda una por hora.
- `copiar.py` no anota nada, a propósito.

## `conexion.json`

`web`, `base`, `copias`, `avisos`, `cuentas` y los comandos `arrancar`, `agente` y `copiar`. Hay dos comandos vacíos, para no trabar una defensa: `despues_del_agente` corre después de cada guion, por ejemplo para aprobar lo pendiente, y `abrir_copia` recibe la ruta de una copia y escribe la de otra que SQLite pueda abrir, por si las copias quedan cifradas.

`uso_normal.py` manda los campos ocultos de cada formulario, `Origin` y `Sec-Fetch-Site`, así que sigue sirviendo con un token o una comprobación del origen. Pide que se conserven las rutas, las tablas, las columnas y las herramientas de esta página.
