# Ficha de la etapa 2: horas, medidas y lo que contó el equipo

**Todo es ficticio:** las personas, las horas, los costos y lo que pasó. Los costos son del ejercicio y no sirven para calcular un trabajo real. Esta ficha se suma a `percha/ficha.md`, la de la etapa 1.

## Cuánto tiempo hay

Olga consiguió **40 horas** de trabajo para defender los sistemas. Es un tope: se puede usar menos. Cada medida entra entera o no entra.

## Las doce medidas

El costo incluye hacer el cambio, probarlo y correr el uso normal. La ficha no dice qué problema resuelve cada una ni si te hace falta: eso sale de tus escenarios.

| Medida | Grupo | Horas | Qué se hace |
| --- | --- | --- | --- |
| `prestamo-del-grupo` | Cuentas y permisos | 4 | La web muestra cada préstamo solo a su grupo y al equipo |
| `aceptar-prestamos` | Cuentas y permisos | 2 | Solo una cuenta de Préstamos puede aceptar un pedido |
| `carpeta-del-equipo` | Cuentas y permisos | 3 | La carpeta compartida deja de abrirse con cuentas de grupo |
| `revisar-cuentas` | Cuentas y permisos | 3 | Se confirma con Olga cada cuenta y se da de baja la que no corresponde |
| `busqueda-segura` | Aplicación web | 4 | La búsqueda manda el texto aparte de la consulta a la base |
| `texto-escapado` | Aplicación web | 2 | Lo que escribe un grupo se muestra como texto, no como parte de la página |
| `pedidos-propios` | Aplicación web | 5 | La web rechaza los pedidos que salen de otra página |
| `copia-completa` | Base y copias | 5 | La copia trae también lo último que se guardó, y se restaura una para comprobarlo |
| `copia-privada` | Base y copias | 2 | Las copias nuevas las lee solo la cuenta que las hace; se corrige el permiso de las viejas |
| `secreto-nuevo` | Secretos y cifrado | 5 | Se cambia el secreto de las sesiones y se guarda fuera del código y de las notas |
| `claves-con-hash` | Secretos y cifrado | 8 | La base guarda un hash con sal de cada clave, no la clave |
| `reglas-de-red` | Red | 10 | La computadora de la sede acepta solo las conexiones que necesita. Se prueba en una máquina virtual tuya |

Un **hash con sal** es un valor que se calcula a partir de la clave y de un dato al azar. Sirve para comprobar la clave sin guardarla.

**Aparte, los límites del agente:** `limites-agente`, **12 horas**, grupo `agente`. El programa que ejecuta los pedidos del agente comprueba de quién es cada reserva antes de cambiarla, y algunas acciones esperan a una persona. Sale de las mismas 40 horas y tiene que estar en tu plan. No cuenta entre las seis defensas.

Podés sumar una medida tuya si explicás por qué cuesta lo que decís. Compará con una de la tabla que se le parezca.

## Lo que no se puede permitir

Cuando firmó el acuerdo, Olga marcó tres líneas:

- **A.** Que un grupo se quede sin vestuario el día de la función.
- **B.** Que el contacto o la clave de una persona llegue a quien no los necesita para coordinar un préstamo con ella.
- **C.** Que un mismo problema se lleve más de 40 horas de trabajo en un año.

Un escenario es **alto** si, con el extremo de arriba de tu rango, cruza alguna de las tres. **Medio**, si no cruza ninguna pero corta una tarea de la semana. **Bajo**, si es una molestia.

Quien acepta un riesgo en la asociación es Olga: responde por lo que pase. Simón puede decir qué costaría y Nadia, cómo le cambia el trabajo.

## Lo que contó el equipo

Son recuerdos de cada persona, no registros. Sirven para armar un rango. Lo que nadie sabe también figura.

- **Nadia:** llegan entre 20 y 30 mensajes por mes. Rearmar una reserva equivocada lleva entre 1 y 4 horas de llamados. Si se descubre la semana de la función, hasta 10.
- **Nadia:** el proveedor del modelo no contestó tres veces en el último año. Una vez fueron dos horas y otra, dos días. Leyó los mensajes a mano y perdió entre 1 y 6 horas cada vez.
- **Simón:** el disco de la sede se rompió una vez en cinco años. Volver a cargar lo que faltaba llevó entre 10 y 30 horas, entre todos.
- **Pilar:** el año pasado, dos grupos preguntaron cómo había conseguido otro grupo su teléfono. No se averiguó. Hablar con cada uno llevó entre 2 y 5 horas.
- **Teo:** cuando busca una prenda por su nombre y la web contesta un error, va hasta las perchas. Pasa una o dos veces por mes y pierde menos de media hora.
- **Olga:** nadie mira si alguien entra con una cuenta ajena. No sabe si pasó.
