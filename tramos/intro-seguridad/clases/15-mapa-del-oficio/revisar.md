**Ayuda permitida:** Sin ayuda. Usá la tercera lectura y la regla de las clases 10 a 12 sobre constancias.

# El modelo de El Banco Largo

## Dos revisiones de un proyecto ajeno (45 min)

**Caso ficticio.** El Banco Largo es una biblioteca barrial de herramientas: presta taladros, escaleras y lijadoras. Nahir escribió su modelo de amenazas y te pide que lo revises antes de publicarlo.

**Todo es inventado, también el proyecto.** Tiene **siete fallas puestas a propósito**: cuatro en lo que mira la Revisión 1 y tres en lo que mira la Revisión 2. Vas a hacer las dos. No se prueba nada en ningún sistema.

### Lo que consta

| Código | Constancia |
|---|---|
| B1 | La gente pide una herramienta por la página, con su nombre y su teléfono. No tiene cuenta. |
| B2 | El programa de la página guarda el pedido en la lista de préstamos. |
| B3 | Los voluntarios y la coordinadora entran a Mostrador, otro programa, cada uno con su usuario y su contraseña; no se les pide nada más. Ven la lista completa y marcan entregas y devoluciones. La coordinadora también cambia fechas. |
| B4 | La página muestra qué herramientas están prestadas y hasta cuándo. No muestra quién las tiene. |
| B5 | El día antes de la devolución, Mostrador le manda el teléfono y el nombre de la herramienta a una empresa de mensajes, que le avisa a la persona. |
| B6 | El lunes se probó con una cuenta de voluntario: el programa no dejó cambiar la fecha de devolución. |
| B7 | Cada noche, un programa copia la lista en un disco que queda en el local. Nadie recuperó un préstamo desde ahí. |
| B8 | No consta si se cierra la cuenta de un voluntario cuando se va. |

### El proyecto de Nahir

**1. Diagrama.** Piezas: E1 Público; E2 Voluntarios y coordinadora; P1 Página; P2 Mostrador; P3 Backup nocturno; D1 Préstamos; D2 Disco del local.

| Flujo | De → a | Datos |
|---|---|---|
| F1 | E1 → P1 | Nombre, teléfono, herramienta |
| F2 | P1 → E1 | Herramientas prestadas y hasta cuándo |
| F3 | P1 → D1 | El pedido completo |
| F4 | D1 → P1 | Herramientas prestadas y hasta cuándo |
| F5 | E2 → P2 | Usuario y contraseña; entregas, devoluciones y fechas |
| F6 | P2 → E2 | Lista de préstamos completa |
| F7 | P2 → D1 | Entregas, devoluciones y fechas |
| F8 | D1 → P2 | Lista de préstamos completa |
| F9 | D1 → P3 | Lista de préstamos completa |
| F10 | P3 → D2 | Lista de préstamos completa |

Límites de confianza: entre el público y la página (F1, F2) y entre las personas y Mostrador (F5, F6). *Alcance: no se relevó dónde se guardan las cuentas.*

**2. Amenazas.**

| N.º | Lugar | Categoría | Qué podría pasar | ¿Consta un control? | Qué falta preguntar |
|---|---|---|---|---|---|
| 1 | E2 | Spoofing | Alguien usa la contraseña de un voluntario y entra a Mostrador | No consta | ¿Alguien presta su contraseña o la usa en otro lado? |
| 2 | D1 | Tampering | Alguien sin permiso cambia la fecha de devolución de un préstamo | No consta | ¿Qué cuentas pueden cambiarla? |
| 3 | F2 | Information disclosure | Cualquiera ve en la página el nombre y el teléfono de quien tiene una herramienta | No consta | ¿Se puede ocultar? |
| 4 | D1 | Denial of service | La lista de préstamos se pierde y no se sabe quién tiene qué | Sí: hay un backup cada noche (B7) | Nada |
| 5 | E1 | Spoofing | Alguien pide una herramienta con el nombre y el teléfono de otra persona | No consta | ¿Se comprueba algo al entregarla? |
| 6 | E2 | Repudiation | Una persona niega haber marcado una devolución y nadie puede mostrar quién fue | No consta | ¿Queda anotado qué cuenta la marcó? |
| 7 | P2 | Elevation of privilege | Alguien que dejó de ser voluntario entra con su cuenta y ve la lista | No consta (B8) | ¿Quién cierra las cuentas? |

**3. Árbol de ataque.** Raíz: *conseguir, sin permiso, los teléfonos de quienes tienen herramientas prestadas*.

| Nodo | Tipo | Estado y constancia |
|---|---|---|
| **Raíz** | OR | No consta |
| **1** Entrar a Mostrador | AND | No consta |
| 1.1 Tener el usuario y la contraseña de una cuenta abierta | hoja | No consta |
| 1.2 Que alcance con usuario y contraseña | hoja | Posible (B3) |
| **2** Leer el backup | AND | Cortada |
| 2.1 Llegar al disco del local | hoja | No consta |
| 2.2 Que el disco se pueda leer sin contraseña | hoja | Cortada: nunca hubo un problema con el disco |

**4. Controles propuestos.**

| | Control | Cómo se comprueba |
|---|---|---|
| C1 | Pedir una llave física, además de la contraseña, para entrar a Mostrador | Intentar entrar sin la llave: no tiene que dejar |
| C2 | Recordarles a los voluntarios que no presten su contraseña | Ya se dijo en la reunión de noviembre |
| C3 | Cerrar la cuenta de cada voluntario que se va | Intentar entrar con esa cuenta: no tiene que dejar |

Lo primero sería C1, porque la rama 1 es la única que no está cortada.

**5. Informe de verificación.** Comparé cada fila con las constancias, sin ayuda de nadie. No probé nada en el sistema. El árbol no demuestra que estén todas las ramas. Para que se entienda qué guarda la lista, copio un préstamo de verdad: *Elvira Q., 555-0147, amoladora, hasta el viernes*.

### Tu trabajo

**1. Primero, lo que no puede esperar (3 min).** Buscá si hay un dato de una persona. Si lo hay, es tu primera observación.

**2. Revisión 1 (18 min).** Diagrama y amenazas. Buscá cuatro fallas. Leé cada constancia y seguí el dato en los flujos; después, cada fila contra su constancia.

**3. Revisión 2 (14 min).** Árbol, controles e informe. Son tres fallas y ya tenés una. Recorré cada estado y cada «cómo se comprueba».

**4. Escribí (10 min).** Las siete, con sus cuatro partes: dónde, qué vi, por qué importa y qué pido, con su etiqueta. Agregá una cosa que esté bien y su razón. Anotá qué cambia en «lo primero sería C1».

Proponer una amenaza nueva es una buena idea y va aparte: no cuenta entre las siete.

Si después de una vuelta te faltan, contá las constancias que no usaste: cada B tendría que aparecer en algún lugar del proyecto. Si encontraste más de siete, fijate cuáles tienen una constancia o una regla detrás; las demás son sugerencias.

Escribí tus observaciones en el campo de resultado antes de abrir la referencia.

**Para retomar:** guardá el proyecto y tus observaciones. En la parte que sigue vas a estar del otro lado.
