# La academia que no sabía de qué dependía

La práctica suma 170 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es después de la parte 3.

**Ayuda permitida: documentación** en la parte 1: los textos enlazados, las lecturas y un diccionario. En las partes 2 a 7, **sin ayuda**: solo tus notas, las lecturas y lo que muestra la consigna. Alcanza con papel; una planilla es más cómoda para la parte 4. Todo es gratis y sin cuenta.

Los casos son ficticios. No agregues nombres ni datos de personas u organizaciones reales. Nada de esto es asesoramiento legal.

## 1. Leer las dos fuentes (20 min)

**La guía para pequeñas empresas.** Abrí el [PDF en español](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.spa.pdf) y leé la página «Identificar», que es la cuarta del archivo.

1. ¿Qué seis datos pide la tabla de muestra para cada activo?
2. ¿Cuál de esas columnas se parece a «responsable», y cuál a «qué pasa si falta»?
3. En «Preguntas que debe plantearse», ¿cuál ayuda a encontrar una herramienta que nadie anotó?

**El marco completo.** Abrí el [PDF en español](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf) y buscá «Gestión de activos (ID.AM)» en el apéndice A, páginas 19 y 20 según el número impreso (25 y 26 del archivo).

4. ¿Qué resultado pide un inventario de lo que prestan los proveedores? ¿Y cuál, uno de datos?

La guía pregunta si cada activo exige **autenticación de múltiples factores**, o sea otra prueba además de la contraseña. En esta práctica no hacemos esa columna.

**Si un PDF no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá que no contestaste estas preguntas.

**Para retomar:** guardá las respuestas.

## 2. Tres servicios, con lo que cuenta la dirección (25 min)

**Ficha de la academia.** Caso ficticio. Esto es todo lo que contó la dirección:

1. La academia de idiomas tiene 22 personas y 900 estudiantes adultos. Todas las clases son por videollamada. Los 14 docentes trabajan desde su casa y las otras ocho personas, en la sede, que es una oficina.
2. **Inscribir.** Quien quiere estudiar completa un formulario en la plataforma de inscripciones. La plataforma guarda sus datos en una base de datos y le manda un correo con un enlace. La inscripción queda confirmada cuando la persona abre ese enlace.
3. Después, alguien de Inscripciones le asigna un grupo en la plataforma. En ese momento la plataforma le manda por correo el enlace de la sala de su grupo. Se manda una sola vez y sirve todo el curso.
4. **Dar clase.** Cada docente abre la sala de videollamada con su cuenta de la academia. Sus estudiantes entran con el enlace que ya recibieron.
5. **Cobrar.** El día 5 de cada mes, la plataforma le manda por correo a cada estudiante un enlace para pagar en la pasarela de cobros, el servicio que recibe los pagos con tarjeta. Ese enlace sirve hasta fin de mes. No hay otra forma de pagar.
6. La pasarela le avisa directamente a la plataforma quién pagó, sin usar el correo. A fin de mes, Administración pasa los totales al programa de contabilidad.
7. Para entrar al correo, a la plataforma y a las videollamadas, quien trabaja en la academia pasa por el sistema de identidad. Pide una contraseña y un código que muestra una aplicación del teléfono.
8. La plataforma y su base de datos funcionan en un alojamiento: computadoras de otra empresa. Los mensajes de la plataforma salen por el servicio de correo de la academia.
9. El correo y la plataforma usan el dominio de la academia, que es el nombre que va después de la arroba. Se alquila por año. Si deja de estar a su nombre, no funciona ninguno de los dos.
10. En agosto, Darío reemplazó a Gastón en soporte.

Para cada servicio (inscribir, dar clase y cobrar) dibujá sus dependencias con flechas que se lean «necesita». Partí del servicio y repetí «¿y para eso?» al menos dos veces. Al lado de cada flecha poné la línea que la muestra.

Después marcá:

- las dependencias que aparecen en más de un servicio;
- al menos una persona de la que dependa un servicio;
- algo que la academia usa y que **no** hace falta para ninguno de los tres.

**Para retomar:** guardá los tres dibujos.

## 3. Cruzar las tres listas (35 min)

Son del 1 de diciembre. Las tres están completas para lo que cada una mira.

**Facturas pagadas en noviembre**

| N.º | Qué se pagó | Contacto que figura | Cómo se pagó |
| --- | --- | --- | --- |
| F1 | Alojamiento de la plataforma y de su base de datos | `dario@` | Débito de la academia |
| F2 | Servicio de correo | `dario@` | Débito de la academia |
| F3 | Sistema de identidad | `dario@` | Débito de la academia |
| F4 | Comisión de la pasarela de cobros | `nora@` | Débito de la academia |
| F5 | Programa de contabilidad | `nora@` | Débito de la academia |
| F6 | Videollamadas | `bruno@` | Débito de la academia |
| F7 | Dominio, renovación por un año | `gaston@` | Débito de la academia |
| F8 | Internet de la sede | `dario@` | Débito de la academia |
| F9 | Asistente automático de consultas, plan mensual | `tomas@` | Débito de la academia |
| F10 | Pizarra en línea, plan para diez docentes | Correo personal de Lucía | Tarjeta de Lucía; la academia le devolvió la plata |
| F11 | Alquiler de la sede | `elvira@` | Transferencia |
| F12 | Café y agua de la sede | `celia@` | Efectivo |

**Cuentas activas.** Salen del sistema de identidad: están todas las de correo, plataforma y videollamadas, y ninguna de otros servicios. Un correo a una dirección de la academia que no está en la lista se rechaza.

| N.º | Cuenta | Qué puede hacer | Quién la usa |
| --- | --- | --- | --- |
| C1 | 22 cuentas personales | Correo y videollamadas; las de Inscripciones y Administración, también la plataforma | Una por cada persona del organigrama |
| C2 | `consultas@` | Recibir y contestar consultas | Tomás e Ivana |
| C3 | `agente-consultas` | Leer y contestar lo que llega a `consultas@`; leer en la plataforma los datos y los pagos de cada estudiante; dejar propuesta una devolución | Automática. La pidió Tomás |
| C4 | `pagos@` | Recibir y contestar preguntas sobre pagos | Nora, Raúl y Celia |
| C5 | `admin-identidad` | Crear y cerrar cuentas | Darío |
| C6 | `admin-plataforma` | Cambiar todo en la plataforma y en la base de datos | Darío |
| C7 | `impresora@` | Mandar por correo lo que se escanea en la sede | Automática. La pidió Gastón |
| C8 | `envios-plataforma` | Mandar los mensajes de la plataforma | Automática. La pidió Darío |

**Organigrama**

| Área | Personas | Sobre qué decide quien coordina |
| --- | --- | --- |
| Dirección | Elvira | Contratos, sede y todo lo que no tenga área |
| Administración | Nora (coordina), Raúl y Celia | Cobros, pagos y contabilidad |
| Inscripciones | Tomás (coordina) e Ivana | Cómo se inscribe, los datos de estudiantes y cómo se contestan las consultas |
| Académica | Bruno (coordina) y 14 docentes, entre ellos Lucía | Con qué se da clase |
| Soporte | Darío | Equipos, internet, correo, cuentas y accesos |

Hacé una lista con los veinte números, de F1 a F12 y de C1 a C8. Al lado de cada uno poné su **destino**: a qué fila va, o por qué no hace falta una. Varios pueden ir a la misma.

Elegí las **tres sorpresas** que más te preocupen: cosas que la ficha de la dirección no contaba, o que solo se ven al comparar. Fijate en quién paga, quién puede leer datos y a quién le llegan los avisos. Si encontrás más, anotalas aparte. Para cada una escribí:

- qué se sabe, con los números que lo muestran;
- qué no se sabe;
- a quién le preguntarías y qué.

**Para retomar:** guardá la lista de destinos y las tres sorpresas.

## 4. Armar el inventario (45 min)

Pasá todo a una tabla con estas columnas:

| Qué es | Para qué se usa | Qué datos toca | De qué depende | Si falta, qué pasa | Responsable | De dónde salió |
| --- | --- | --- | --- | --- | --- | --- |
| Videollamadas (ejemplo) | Dar clase | La ficha no lo dice | Sistema de identidad; su proveedor | No hay clases | Bruno | Líneas 4 y 7; F6, C1 |

- Tiene que haber filas de sistemas, de datos, de una persona y del agente. Los proveedores pueden ir en «de qué depende».
- Donde el caso no contesta, escribí «no lo dice».
- En **responsable**, usá las tres condiciones de la lectura 3. Si nadie lo tiene asignado, poné «propuesto» y quién lo confirma.
- Arriba de la tabla poné la fecha y de qué listas salió.

**Para retomar:** guardá la tabla.

## 5. Un día sin correo (20 min)

Imaginá que el servicio de correo no anda en todo el día: no sale ni entra ningún mensaje. **Sin mirar tus dibujos**, escribí qué pasa con cada servicio (se detiene, sigue en parte o sigue igual) en dos fechas distintas:

| | Si es el día 5 | Si es el día 12 |
| --- | --- | --- |
| Inscribir | | |
| Dar clase | | |
| Cobrar | | |

Ahora sí, seguí las flechas y comprobá las seis casillas. Para cada una nombrá a alguien que **no** puede terminar, o decí por qué todos pueden, con la línea. Después contestá:

1. ¿Qué casilla no habías acertado, y qué línea no habías tenido en cuenta? Si acertaste las seis, ¿cuál dudaste más?
2. ¿Quienes trabajan ahí pueden entrar ese día a la plataforma?
3. Si lo que falta no es el correo sino el dominio, ¿qué cambia el día 12?

## 6. Comprobar el inventario (10 min)

Antes de abrir la solución:

- [ ] Los veinte números tienen su fila o una razón escrita.
- [ ] Siguiendo las filas, cada servicio llega hasta algún proveedor, y hay al menos una fila de una persona.
- [ ] Ningún responsable es «sistemas», «todos», un proveedor o el agente.
- [ ] Cada responsable puede decidir sobre esa fila según el organigrama, o dice «propuesto».
- [ ] Nada que hayas supuesto está escrito como un dato.

Si algo no pasa, corregilo y anotá qué faltaba.

## 7. Otro caso, sin guía (15 min)

Caso ficticio. Un club de remo presta botes los sábados. Esto es todo lo que se sabe, y las listas están completas:

1. Para sacar un bote, cada socia o socio se anota antes en una planilla compartida en internet. Hugo entrega los botes mirando esa planilla: si alguien no figura, no le entrega ninguno.
2. La planilla es gratuita. La creó Sandra con su cuenta personal cuando estaba en la comisión. Dejó la comisión en octubre y sigue siendo socia.
3. El galpón tiene un candado electrónico. Cada mañana, el sistema del candado le manda a Hugo un código nuevo por correo. El del día anterior deja de servir y no hay otra manera de abrirlo.
4. Un agente lee la planilla y manda todos los viernes un resumen con el pronóstico del tiempo.
5. Facturas del mes: el candado, el agente, internet y el seguro de los botes.
6. En la comisión están Irma, que preside y decide sobre contratos y herramientas, y Hugo, que está a cargo del galpón y de los préstamos.

Contestá con las líneas a la vista:

- Dos sistemas necesarios para prestar botes no aparecen en las facturas. ¿Cuáles? Escribí la fila completa del que hoy depende de alguien que ya no está en la comisión.
- ¿Qué pasa el sábado si el correo no anda desde el viernes a la noche hasta el domingo?
- ¿Qué pasa el sábado si el agente no anduvo en toda la semana?

Al terminar, guardá en el campo de la práctica los destinos, las sorpresas, el inventario, la tabla del día sin correo y este último caso. Si trabajaste en papel, no hace falta pasar todo: escribí las tres sorpresas y la tabla del día sin correo, y anotá dónde quedó el resto. Recién ahí se abre la solución.
