# Cuatro servicios, doce situaciones

La práctica suma 110 minutos en cinco partes. Podés cortar al terminar cualquiera. El mejor lugar es después de la 3.

**Ayuda permitida: documentación** en las partes 1 y 2: las dos páginas enlazadas, las lecturas y un diccionario. En las partes 3 a 5, **sin ayuda**: solo tus notas, tu tabla y esta consigna. Alcanza con papel o una planilla. Es gratis y no hace falta ninguna cuenta de nube. Solo la parte 1 usa internet.

**Todos los casos son ficticios.** No agregues datos reales. Esto es una guía para repartir tareas, no asesoramiento legal.

## 1. Leer las dos fuentes (20 min)

**La página de Microsoft.** Abrí [Responsabilidad compartida en la nube](https://learn.microsoft.com/es-es/azure/security/fundamentals/shared-responsibility) y leé la introducción, «División de responsabilidad», con su tabla, y «Responsabilidades que siempre conserva».

1. ¿Qué cuatro responsabilidades conservás siempre?
2. ¿Qué filas de la tabla dicen «Cliente» en las cuatro columnas? «Cliente» es quien contrata.
3. ¿Qué dice la nota del comienzo sobre los contratos?

**La definición del NIST.** Abrí la [SP 800-145](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf), en inglés, y leé «Service Models» en el §2, páginas 2 y 3 según el número impreso.

4. ¿En cuál de los tres tipos quien contrata controla el sistema operativo? Copiá la frase corta que lo dice.
5. ¿En qué tipo pone cada fuente el almacenamiento que se contrata? Microsoft da dos ejemplos, en dos tipos distintos.

**Si una no abre**, seguí con la otra y con las lecturas. Anotá cuál faltó.

**Para retomar:** guardá las cinco respuestas.

## 2. La tabla (15 min)

La **Red de Bibliotecas Populares Calafate**, «la Red» de acá en adelante, reúne seis bibliotecas. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. Le contrataron cuatro servicios al mismo proveedor:

| Servicio | Para qué lo usan |
| --- | --- |
| **Máquina virtual** | Con Debian, un sistema operativo Linux. Corren ahí «catalogo-web», el programa del catálogo, y «asistente-consultas», un agente: un programa que usa un modelo de IA para contestar consultas |
| **Base administrada** | Guarda socios y préstamos |
| **Almacenamiento de archivos** | El programa «copias» deja ahí cada noche una copia de la base. También hay fotos y planillas |
| **Correo listo para usar** | 14 cuentas |

Hacé una tabla con los cuatro servicios en las columnas. Arriba de cada uno poné su tipo: IaaS, PaaS o SaaS. El almacenamiento de archivos va como PaaS, igual que en la página de Microsoft. En las filas:

- quién actualiza el sistema operativo;
- quién configura el acceso;
- quién cuida los datos;
- quién responde por el edificio.

En cada casilla escribí **proveedor** o **nosotros**. «Nosotros» es la Red. Al lado de cada fila anotá qué fila de la página de Microsoft la sostiene.

**Antes de seguir**, escribí cuántas filas cambian de un servicio a otro, y cuáles.

**Para retomar:** guardá la tabla.

## 3. Las seis primeras (30 min)

Nahuel encontró este resumen de lo contratado:

> - **C1.** Máquina virtual: sin administración. El proveedor no entra en ella ni instala nada.
> - **C2.** Base administrada: el proveedor actualiza el sistema operativo y el programa de la base. La Red define quién se conecta y desde dónde.
> - **C3.** Almacenamiento de archivos: el proveedor mantiene el sistema y los equipos. La Red define qué archivos son públicos.
> - **C4.** Correo: la Red crea y cierra las cuentas.
> - **C5.** Esto es un resumen. El contrato completo tiene más, y en la Red todavía nadie lo leyó.

Primero fijate si alguna línea contradice tu tabla. Si es así, vale el contrato.

Es 10 de diciembre. Para cada situación, completá un renglón con estas columnas:

| Columna | Qué va |
| --- | --- |
| Tarea | Qué hay que hacer, con un verbo |
| ¿De quién? | **Proveedor**, **nosotros** o **los dos**. Con «los dos», qué hace cada uno |
| Fila | La fila de tu tabla y el servicio que lo justifican |
| Comprobamos | Lo que la Red puede mirar o probar por su cuenta, o «nada» |
| Pedimos | Lo que hay que pedirle al proveedor, o «nada» |

**En dos de las doce falta saber qué dice el contrato.** En esas no elijas: escribí la pregunta que le harías al contrato o al proveedor.

| N.º | Servicio | Qué pasa | Qué hay que lograr |
| --- | --- | --- | --- |
| 1 | Almacenamiento | La copia de la base del lunes se abre desde cualquier navegador, sin cuenta | Que la abra solo quien corresponde |
| 2 | Almacenamiento | El proveedor avisa que se rompió un disco del centro de datos. Los archivos se siguen abriendo | Que el disco roto se reemplace |
| 3 | Correo | Valentina dejó la Red el viernes. Su cuenta sigue abierta | Que nadie pueda entrar más con esa cuenta |
| 4 | Máquina virtual | Debian publica una corrección de seguridad para el sistema operativo | Que esa máquina la tenga |
| 5 | Base administrada | Sale una corrección de seguridad para el sistema operativo donde corre la base | Que ese sistema la tenga |
| 6 | Almacenamiento | En octubre alguien borró por error la carpeta de fotos de la inauguración. No hay otra copia, y el panel ya no la muestra | Saber si el proveedor todavía la puede devolver |

**Para retomar:** guardá los seis renglones. **Podés cortar acá.**

## 4. Las otras seis (25 min)

Igual que antes, con las mismas columnas.

| N.º | Servicio | Qué pasa | Qué hay que lograr |
| --- | --- | --- | --- |
| 7 | Máquina virtual | Se quemó el equipo físico donde corría, y se perdió lo que tenía adentro. El proveedor ofrece una máquina virtual nueva, vacía | Que haya un equipo físico sano, y que el catálogo vuelva a funcionar |
| 8 | Todos | El proveedor avisa que una puerta de servicio del centro de datos quedó sin traba una noche | Que la puerta cierre, y que se revise quién pasó |
| 9 | Base administrada | «asistente-consultas» puede leer los préstamos. Su tarea es contestar con lo que está publicado en el catálogo | Que no los pueda leer |
| 10 | Base administrada | Un aviso dice dos cosas: al sistema operativo de la base le falta una corrección, y la base acepta conexiones desde cualquier dirección de internet | Que el sistema tenga la corrección, y que la base acepte solo las conexiones que hacen falta |
| 11 | Almacenamiento | Hay una planilla de 2019 con los documentos de los socios. Solo la pueden abrir Celia y Nahuel. Nadie sabe para qué se guarda | Decidir si se sigue guardando |
| 12 | Correo | Celia necesita saber desde dónde se entró a una cuenta en septiembre. El panel muestra solo los últimos 30 días | Saber si el proveedor todavía tiene esos ingresos de septiembre y los entrega |

Cuando termines, contá cuántas pusiste en cada grupo. **Anotá en cuál tenés menos seguridad** y qué dato te la daría.

**Para retomar:** guardá los doce renglones y las dos preguntas.

## 5. La cooperativa de remises (20 min)

Caso ficticio, nuevo y sin preguntas que te guíen paso a paso.

Una cooperativa de remises alquila una máquina virtual con Debian. Es 15 de abril de 2027. Esto es todo lo que el contrato dice sobre el mantenimiento:

> Administración incluida. El primer martes de cada mes, el proveedor instala todas las correcciones del sistema operativo publicadas hasta ese día.

El programa de viajes lo escribió un socio, y corre en esa máquina. Hoy se sabe esto:

- **a.** Al sistema operativo le faltan correcciones publicadas el 10 de febrero.
- **b.** El programa de viajes le muestra a cada pasajero los viajes de todos los demás.
- **c.** Ramón dejó la cooperativa en enero, y todavía puede entrar en la máquina con su cuenta.
- **d.** El proveedor escribió: «Con la administración incluida, de la seguridad de su máquina nos ocupamos nosotros».

Escribí, en no más de una página:

- a quién le toca arreglar **a**, **b** y **c**, y qué lo sostiene;
- qué puede comprobar la cooperativa por su cuenta en cada una, y qué tiene que pedir;
- qué parte de **d** está respaldada por el contrato y cuál no;
- el mensaje que le mandarías hoy al proveedor.

**Para retomar:** guardá todo antes de abrir la solución. Después compará renglón por renglón. Donde difieras, no copies: anotá qué dato de la ficha te haría cambiar, o por qué tu respuesta también se sostiene.
