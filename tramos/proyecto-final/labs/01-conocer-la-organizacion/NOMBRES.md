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

- Los momentos van en UTC, `AAAA-MM-DDTHH:MM:SSZ`. Un `-` quiere decir que esa fuente no lo sabe.
- `traza` es el «id del pedido» del plan, con otro nombre para no confundirlo con la tabla `pedidos`: ocho cifras hexadecimales, iguales en todas las fuentes de un mismo pedido a la web o de una misma corrida del agente.
- La señal por hora es un renglón con acción `senal` (en la web, `metodo` `SENAL`). La web la escribe al arrancar y cada hora para ingresos, web, base y red. El agente la escribe cuando corre, porque acá no queda encendido. En los registros armados de las etapas 7 y 8, cada fuente manda una por hora.
- `copiar.py` no anota nada, a propósito.

## `conexion.json`

`web`, `base`, `copias`, `avisos`, `cuentas` y los comandos `arrancar`, `agente` y `copiar`. Hay dos comandos vacíos, para no trabar una defensa: `despues_del_agente` corre después de cada guion, por ejemplo para aprobar lo pendiente, y `abrir_copia` recibe la ruta de una copia y escribe la de otra que SQLite pueda abrir, por si las copias quedan cifradas.

`uso_normal.py` manda los campos ocultos de cada formulario, `Origin` y `Sec-Fetch-Site`, así que sigue sirviendo con un token o una comprobación del origen. Pide que se conserven las rutas, las tablas, las columnas y las herramientas de esta página.
