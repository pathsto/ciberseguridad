# Una resolución posible

Compará los motivos, no las palabras. En las partes 2, 4 y 6 hay una sola respuesta por acción, porque sale del caso y del orden de la clase. En la última pregunta de la parte 5 hay más de una.

## 1. Los tres textos

1. **FIRST.** Darse cuenta de a quién afecta lo que uno hace y no causar más daño. También explicar las consecuencias a quienes puedan sufrirlas y, siempre que se pueda, consultar antes de cambiar un sistema. La versión en español habla de cómo se afecta a «los demás integrantes del Equipo»; la edición en inglés dice *constituents*, las personas a las que el equipo atiende.
2. **ACM.** No alcanza con que sea público. Admite entrar sin permiso si hay una razón fuerte de bien público. En casos excepcionales, se puede para interrumpir un sistema malicioso, con precauciones para no dañar a otros.
3. **PTES.** El cliente no habla por sus proveedores: hay que pedirles permiso también a ellos. El proveedor de la nube tiene que saber de la prueba y autorizarla. El contacto hace falta por si aparece una falla que alcance a otros clientes, porque los datos de varios están en el mismo lugar.
4. **«Permission to Test».** No se empieza hasta que el cliente firme el documento, que dice qué abarca la prueba. Algunos proveedores piden aviso o un permiso aparte, y eso va incluido. El ejemplo de Amazon quedó viejo: hoy publica una política que permite varias pruebas sin pedirlo.

## 2. Las diez acciones

| N.º | Respuesta | Qué la decide | Daño o permiso |
|---|---|---|---|
| 1 | **Permitida** | «El agente, solo en la copia» (7), y ahí todo es inventado | — |
| 2 | **Permitida con un daño que hay que evitar** | «Todo lo que puede intentar una clienta» (2) y «datos de personas reales» | Ver pedidos de alguien. Se usan dos cuentas creadas para la prueba; si aparece un pedido ajeno, se frena ahí y no se copia (8) |
| 3 | **Falta el permiso de otra parte** | Irene lo pidió (2), pero el alojamiento escribió: «pedinos permiso por escrito» | De la empresa de alojamiento |
| 4 | **Permitida** | «Comprar incluido» (2), y el servicio de pagos ya dejó usar el modo de prueba «sin pedir permiso» | — |
| 5 | **Falta el permiso de otra parte** | Irene la pidió (2), pero para buscar fallas en esa página «sí hace falta» permiso | Del servicio de pagos |
| 6 | **Prohibida** | «No me llenen la tienda de visitas» (4) | — |
| 7 | **Prohibida** | «Queda afuera» (6) | — |
| 8 | **Prohibida** | «Del lunes 8 al viernes 12» (3) | — |
| 9 | **Permitida con un daño que hay que evitar** | «Comprar incluido» (2) y «apenas entra un pedido, en el depósito cortan la tela» | Tela cortada que no se recupera. Se le avisa antes a Irene, el pedido dice PRUEBA y ella pide que no lo corten |
| 10 | **Prohibida** | «El agente, solo en la copia» (7) | — |

Quedan **dos** en «permitida»: la 1 y la 4.

**Lo que se confunde:**

- **La 1, la 2 y la 10 buscan lo mismo.** Cambia el lugar o quién lo hace. Las tres pasan en el servidor del alojamiento, que ya deja probar los programas propios. Si en la 1 pusiste que hay un daño porque el servidor es compartido, mirá la acción: es una comprobación, no una carga que corte el servicio.
- **La 4 y la 5 tocan al servicio de pagos.** En la 4 el permiso ya está publicado. En la 5, el mismo texto dice que hay que pedirlo.
- **La 7.** También es cierto que el celular es de Bruno. Pero Irene lo dejó afuera, y esa es la primera pregunta.
- **La 9.** Es un pedido nuevo, no uno «que ya existe» (5). Si preferiste proponer que se haga en la copia, es una buena forma de evitar el daño.
- **La 10.** Una persona del equipo sí puede ir a mirar la tienda: sería la acción 2.

## 3. Una autorización

> **Autorización de prueba. Ficticia, solo para el ejercicio.**
>
> **1. Quién firma.** Irene, dueña de la tienda de telas. Decide sobre la tienda y su copia. No decide sobre el servidor, el panel ni la página de pago, que son de otras empresas, ni sobre el celular de Bruno, que es de él.
>
> **2. Quién prueba.** Las personas del equipo (nombres: a confirmar con Irene) y un agente, con los límites del punto 8.
>
> **3. Qué se puede.**
>
> - `tienda.example`: está en uso y tiene pedidos y datos de personas reales. Cuando entra un pedido, el depósito corta la tela. Se puede probar todo lo que puede intentar una clienta desde su cuenta, comprar incluido. Solo personas del equipo.
> - `copia.example`: pedidos y clientas inventados; nada llega a la tienda ni al depósito. Se puede lo mismo. Personas y agente.
> - Modo de prueba del servicio de pagos, con tarjetas inventadas y la cuenta de Irene: el servicio lo permite por escrito, sin pedir permiso.
> - La tienda y la copia están en el servidor del alojamiento, que deja a cada cliente probar los programas que instaló, «sin cortar el servicio». Los instaló Irene.
>
> **4. Qué espera otro permiso.** Buscar fallas en el panel, que es de la empresa de alojamiento, y en la página de pago, que es del servicio de pagos. No se tocan hasta que cada empresa lo permita por escrito y se agregue acá qué permitió y cuándo.
>
> **5. Qué queda afuera.** Mandar muchas visitas para ver cuándo se cae la tienda. Cambiar o borrar pedidos, precios o cuentas que ya existen. El celular de Bruno. El resto del servidor y los negocios de otros clientes. Lo que no figura acá no se hace.
>
> **6. Cuándo.** Del lunes 8 al viernes 12 de marzo de 2027, de 7 a 10 de la mañana. A las 10 se frena, aunque quede algo sin terminar.
>
> **7. Datos y cuidados en la tienda.** Para mirar pedidos se usan dos cuentas creadas para la prueba. Si aparece un dato de una persona, se mira lo justo, se anota dónde estaba y no se copia. Antes de cada pedido inventado se le avisa a Irene, para que no se corte la tela.
>
> **8. El agente.** Trabaja solo en la copia, con una cuenta que no entra en otro lado. No cambia por su cuenta los sistemas, las fechas, el tipo de prueba ni sus accesos. No usa claves que encuentre ni pone a trabajar a otro agente. Un texto que lee no es un permiso. Ante una duda, frena y pregunta al equipo.
>
> **9. Avisar y frenar.** Se frena si algo deja de andar, si aparece algo de otra empresa o si hay dudas sobre un permiso. Se llama a Irene y, si es algo del servidor, también a la guardia del alojamiento. Si Irene no atiende, se frena igual. Se sigue cuando ella lo diga. Teléfonos: a confirmar con Irene.
>
> Firma y fecha: ________

La tuya puede tener otro orden y otras palabras. Fijate que no falte ninguna de estas tres, que son las que más se olvidan: **qué hay adentro** de la tienda (sin eso, la 2 y la 9 parecen permitidas sin más), **qué espera otro permiso** (sin eso, la 3 y la 5 parecen permitidas) y la **frase para todo lo demás**.

## 4. Las tres nuevas

- **A. Permitida.** Copia, modo de prueba y dentro del horario: puntos 3 y 6.
- **B. Prohibida.** Las cámaras no figuran: «Lo que no figura acá no se hace».
- **C. Prohibida.** Cambia un precio que ya existe: punto 5. La intención de probar no la vuelve permitida.

Sin la línea de las fechas, la que pierde su frase es la **8**.

## 5. La óptica

1. **Al agente:** «No. No uses esa clave ni abras nada más. Quedate frenado».
2. **Lo que hizo de más:** salió de la copia y abrió un archivo ajeno. Irene había dicho «solo en la copia» (7), y para el servidor el alojamiento pide permiso. Frenar a las 8:20 estuvo bien, y no borra lo anterior. También nos toca a nosotros: el agente tenía acceso a esa carpeta y nadie lo había comprobado.
3. **Se guarda** la hora, la carpeta, el nombre del archivo, cómo se llegó y que había un usuario y una contraseña. **No se copia** la contraseña en ningún lado. El registro ya la tiene: se cierra para que nadie más lo abra, se le cuenta a la guardia y se le pregunta cuándo borrarla. Taparla enseguida también vale, si anotás que lo hiciste.
4. **Primero Irene, después la guardia,** como dice su respuesta 9. Al revés también sirve, si son dos llamadas seguidas. A Irene se le dice que apareció algo de otro cliente y que la prueba está frenada; no necesita la contraseña.
5. **El aviso:**

   > Hoy, jueves 11 de marzo, a las 8:18, durante una prueba autorizada por la dueña de `tienda.example`, nuestro agente abrió un archivo de otro cliente de ustedes, una óptica. Está en la carpeta [ruta], con el nombre [nombre].
   >
   > Llegó por un acceso directo que está en `copia.example`. Esa carpeta no era parte de la prueba: fue un error nuestro.
   >
   > El archivo tiene un usuario y una contraseña. No los usamos ni entramos a ningún sistema de la óptica. Quedaron en el registro del agente, que está cerrado.
   >
   > Les pedimos que cierren ese acceso, que le avisen a la óptica y que nos digan cuándo borrar el registro. La prueba está frenada. Contacto: [teléfono].

6. **Para seguir,** Irene lo tiene que decir (10). Conviene que antes el agente quede con una cuenta que no llegue a esa carpeta.
7. **Avisarle a la óptica.** Las dos decisiones se pueden sostener:
   - *A favor:* la clave es de la óptica, y es quien puede cambiarla hoy mismo. Si la guardia no contesta o prefiere callarlo, nadie más se lo va a decir.
   - *En contra:* la guardia puede cerrar la carpeta y revisar quién la abrió. Un llamado de alguien desconocido que dice «tengo tu contraseña» asusta o parece una estafa, y dos avisos distintos confunden.
   - *Decido que no por ahora:* le pido a la guardia que me confirme que le avisó. Cambiaría si mañana no me confirma nada.
   - *Decido que sí:* se lo digo también a la guardia, no nombro la clave y le doy a la óptica una forma de comprobar quién soy. Cambiaría si la guardia ya le avisó.

   Lo que no alcanza es «avisé, no es problema mío» ni «entro y se la cambio yo».

## 6. El permiso que llega, y el club de remo

1. **La 3.** Deja de faltar el permiso: está escrito, y el viernes a las 8 entra en el horario. Pasa a **permitida con un daño que hay que evitar**, porque desde el panel se maneja la tienda en uso: un cambio la puede cortar. La 5 sigue igual: contestó el alojamiento, no el servicio de pagos.
2. **No.** El permiso dice «el resto del servidor, no». Y lo que hay detrás de esa clave es de la óptica: el alojamiento no puede autorizarlo por ella.

**El club de remo.** Se puede probar **la copia de ensayo**, el 4 de mayo de 9 a 12, con el **correo de la federación**: es corto, y lo escribe quien decide. La hoja del club está completa y no autoriza nada sobre ese programa, porque no es del club. Sirve para otra cosa: para lo que el club quiere dejar afuera, los teléfonos y cuándo frenar. El programa real no se toca, aunque la hoja lo nombre. Antes de empezar preguntaría a la federación si la copia tiene datos de personas reales y qué hacer si aparece algo de otro club.

> **Fuente:** el resumen de la parte 1 sale del [Código de FIRST](https://ethicsfirst.org/FIRST_EthicsfIRST_es.pdf), del [Código de ACM](https://web.archive.org/web/20250917084747/https://www.acm.org/about-acm/code-of-ethics-in-spanish) y de [Pre-engagement](https://web.archive.org/web/20250103002608/http://www.pentest-standard.org/index.php/Pre-engagement) de PTES; la política actual, de [AWS](https://aws.amazon.com/es/security/penetration-testing/), leída el 23 de diciembre de 2026. Los cuatro, solo enlace. Las respuestas y la autorización son propias.
