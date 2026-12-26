# La Percha Andariega: ficha del caso

**Todo es ficticio:** la asociación, las personas, los grupos, los correos, los teléfonos, las claves y las fechas. Esta copia es para practicar en tu computadora. No la publiques ni la conectes a una red.

## Qué hace

Es una asociación que presta vestuario, gratis, a grupos de teatro. Guarda las prendas en un depósito con una oficina, la sede. En temporada hace unos 15 préstamos por mes. Si un grupo se queda sin su vestuario a último momento, a veces suspende la función.

## Las cinco personas

| Persona | Cuenta | Qué hace |
| --- | --- | --- |
| Olga | `olga` | Coordina. Decide sobre la asociación y autoriza los trabajos en los sistemas. Mira el informe |
| Nadia | `nadia` | Préstamos. Acepta los pedidos que llegan por la web y contesta los mensajes que no puede resolver el agente |
| Teo | `teo` | Depósito. Anota cada entrega y cada devolución |
| Simón | `simon` | Sistemas, unas horas por semana. Mantiene la web, hace la copia del día y tiene todas las claves |
| Pilar | `pilar` | Tesorería. Mira el informe para pedir subsidios |

Además, cada grupo tiene una cuenta para una persona de contacto. Hay seis grupos: `lola` es la cuenta de La Nube Prestada; `ramiro`, de Escalera Torcida; `ines`, de Medio Paraguas; `tomas`, de Bigote Prestado; `vera`, de Cuarta Butaca, y `hugo`, de Tres Faroles y Medio.

## Cómo es un préstamo

1. Un grupo pide una prenda por la web, o manda un mensaje.
2. El pedido de la web lo acepta Nadia. El del mensaje lo resuelve el agente: busca la prenda, carga la reserva y avisa.
3. Teo entrega la prenda y, cuando vuelve, anota la devolución.

Las reglas están en `archivos/reglamento.txt`.

## Los sistemas

- **La web** (`web/`) corre en la computadora de la sede. En tu copia escucha solo en `127.0.0.1`, la dirección con la que una computadora se habla a sí misma.
- **La base** (`base.db`) es un archivo de SQLite. La usan la web y el agente.
- **El agente** (`agente/`) lee mensajes, busca prendas, carga y cancela reservas, y manda avisos. En la asociación usa un modelo de un proveedor externo, que recibe por internet el texto de cada mensaje. En tu copia no hay modelo ni proveedor: lo reemplaza un fake model, un programa que devuelve pedidos ya escritos en un archivo, el guion. Los avisos no salen: se suman a `agente/avisos.jsonl`.
- **La carpeta compartida** (`archivos/`) la usa el equipo.
- **Las copias** (`copias/`) las hace Simón al cerrar cada día.
- **Los registros** (`registros/`) son cinco: los ingresos, la web, el agente, la base y la red.
- **`despliegue/`** muestra cómo arranca la web en la sede y sus reglas de red. En tu copia es solo para leer.

`conexion.json`, `navegar.py`, `mirar.py` y `uso_normal.py` son herramientas del ejercicio, no de la asociación. Lo mismo las claves que trae `conexion.json`.

## Lo que ya está autorizado

Olga autoriza a quien hace este proyecto a leer, correr, probar y cambiar **su propia copia** de estos archivos, en su computadora, mientras dure el proyecto. La autorización es parte del caso y no vale para ningún otro sistema, tampoco si se parece.

## Lo que tenés que saber antes de empezar

Esta versión tiene **fallas puestas a propósito**. Están en el código, en los datos y en la configuración. No están listadas acá: parte del trabajo es encontrarlas. En esta etapa alcanza con anotar lo que veas; todavía no hay que arreglar nada.

La ficha tampoco contesta todo. Lo que no esté acá ni en los archivos, anotalo como algo que no se sabe.
