# Casos para validarte Introducción a la seguridad

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 7. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**: por escrito, en voz alta grabándote o explicándoselo a otra persona. Guardá lo que respondiste.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** Leé «Para comparar», que trae también el dato nuevo de la pregunta 5, y marcá la [lista](lista.md) con tu frase al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Mide lo mismo con otra situación: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae las mismas cinco preguntas, una por criterio de la lista. En la quinta, varias personas proponen medidas distintas y tenés que elegir la que atiende el problema. Primero decidís y predecís qué va a mostrar una constancia; después, en «Para comparar», mirás el dato nuevo y comprobás.

---

## Caso A · Las reservas del gimnasio

Un gimnasio de barrio toma reservas de clases por una página web. Cada socia entra con su correo y su contraseña, y puede abrir el comprobante de sus reservas, con nombre, horario y teléfono. La página tiene el candado de HTTPS.

El lunes, Lu entra con su propia cuenta, abre el comprobante de su reserva y la página le muestra el de otra socia. Lo cuenta en el mostrador. El resto de las reservas funciona y nadie dejó de entrenar.

En la reunión del martes:

- El dueño dice: «Para mí fue Rafa, que se fue enojado en marzo. Él armaba la página y tenía la clave del panel.» Nadie revisó si esa cuenta sigue activa ni qué registra el panel.
- La recepcionista propone obligar a todas las socias a cambiar la contraseña.
- La programadora que mantiene la página propone que el servicio de comprobantes coteje, en cada solicitud, que la reserva pedida pertenezca a la cuenta de la sesión, y que deniegue si no puede confirmarlo.
- El contador propone pagar un certificado más caro para el candado.
- Una socia que vino a la reunión dice: «Yo haría que la página nos vuelva a pedir la contraseña antes de mostrar cualquier comprobante.»
- Un entrenador ofrece: «Esta noche entro con las cuentas de un par de socias que conozco y pruebo hasta dónde llega.» El gimnasio no le encargó nada por escrito.

1. **Qué se protege.** ¿Cuál es el activo afectado? ¿Qué propiedad se afectó, con qué dato del caso? Separá lo que consta de lo que no consta.
2. **Quién pudo y qué consta.** ¿Qué te consta sobre Rafa: un motivo, una oportunidad o una evidencia que lo una con el problema? ¿Qué constancia haría falta y qué otra explicación sigue abierta?
3. **Riesgo y qué hacer.** Estimá probabilidad e impacto con criterios del caso, sin porcentajes. Elegí una respuesta al riesgo para esta semana y escribí el riesgo residual.
4. **Dentro del permiso.** ¿Aceptarías la oferta del entrenador? Compará lo que propone con lo que le encargaron. ¿Qué dice el artículo 153 bis y qué pide el camino?
5. **El control que corresponde.** De las medidas que se propusieron en la reunión, ¿cuál atiende este problema y hasta dónde llega? ¿Por qué las otras no? Le pedís al proveedor de la página una constancia de cómo decide qué comprobante entrega. Antes de leer «Para comparar», escribí qué esperás que diga si tu elección es correcta.

### Para comparar (A)

**Constancia del proveedor.** «El servicio que arma el comprobante lo entrega a cualquier sesión iniciada que lo pida, sin cotejar quién hizo la reserva. La cuenta de Lu se autenticó con su contraseña. La cuenta de Rafa en el panel sigue activa; el log (registro automático) del panel no muestra cambios en el servicio de comprobantes desde febrero.» ¿Acertaste? Explicá la coincidencia o la diferencia y qué no demuestra esta constancia.

- **Qué se protege.** El activo es la información de las reservas de otras socias (nombre, horario, teléfono), no la página ni el candado. Se afectó la confidencialidad: a Lu le consta que vio un comprobante ajeno. No consta cuántos comprobantes se vieron ni quién más los vio. La disponibilidad no se afectó: las reservas siguen funcionando. Clase 1.
- **Quién pudo y qué consta.** Que se fue enojado es, como mucho, un motivo posible; que armaba la página y tenía la clave del panel es una oportunidad que nadie comprobó. Ninguna de las dos lo une con el problema. Haría falta un log que vincule su cuenta con un cambio en el servicio. Sigue abierta la explicación de un error en cómo se armó el servicio, sin que nadie lo haya tocado después. Clase 2.
- **Riesgo y qué hacer.** Probabilidad alta: le pasó a una socia con su propia cuenta, sin hacer nada raro. Impacto: datos de contacto de otras personas expuestos; no se suspende ninguna clase. Respuesta razonable: reducir, pidiendo que se corrija el servicio, y mientras tanto evitar, sacando el teléfono del comprobante o dejando de mostrarlo en línea, con el precio de que las socias pregunten en el mostrador. Riesgo residual: lo que ya se vio no vuelve atrás, y la corrección puede dejar otro comprobante sin revisar. Clases 1 y 3.
- **Dentro del permiso.** No. No tiene encargo, y entrar con cuentas de otras personas no está cubierto por ningún permiso del caso. El artículo 153 bis habla de acceder sin la debida autorización o excediendo la que se tiene; no hace falta declarar un delito para frenar. El camino exige autorización escrita para practicar sobre sistemas ajenos, con quién encarga, qué, hasta cuándo y qué queda afuera. Lo que corresponde es dejar una consulta escrita al dueño. Clase 4.
- **El control que corresponde.** Es un fallo de control de acceso, y lo atiende la propuesta de la programadora: el servicio que entrega la información tiene que comprobar el permiso en cada solicitud privada y denegar por defecto. Cambiar contraseñas no ayuda, porque la autenticación funcionó: Lu entró como Lu. Volver a pedir la contraseña tampoco: también es autenticación, confirmaría otra vez que Lu es Lu, y el servicio le seguiría entregando el comprobante ajeno. El certificado no ayuda, porque TLS protege el camino y el comprobante ajeno se lo entregó el propio servidor. La constancia coincide con esa elección. No demuestra que nadie más haya visto comprobantes ajenos ni descarta del todo a Rafa: dice qué registra el panel, no qué pasó fuera de él. Hasta dónde llega: la corrección vale para el comprobante; otras páginas privadas del sitio necesitan su propia revisión. Clases 5, 6 y 7.

---

## Caso A2 · Variante (otro día)

La cooperadora de una escuela compra útiles en una tienda en línea. Para entrar a la cuenta, la tienda pide la contraseña y un código de uso único que da una aplicación en el teléfono de la tesorera. El jueves a la noche, la tesorera recibió un correo que imitaba a la tienda: «Su pedido está demorado, confirme sus datos». Siguió el enlace, y en esa página escribió la contraseña y el código. La página tenía candado. El viernes aparece en la cuenta un pedido de 30 cajas de fibras que nadie de la cooperadora reconoce. Todavía no se pagó ni se despachó.

La tienda manda un extracto de su log (registro automático): el pedido se cargó el jueves a las 21:14 desde el usuario de la tesorera, en una sesión iniciada a las 21:02 con la contraseña y un código válidos, desde un equipo que esa cuenta nunca había usado.

En la reunión:

- Un padre dice: «Fue la tesorera. El log dice que el pedido salió de su usuario.»
- La abuela de un alumno, que ayuda en la cooperadora, dice: «Yo cambiaría la clave, le pediría a la tienda que corte todo lo que haya quedado abierto y me fijaría que no hayan tocado el correo o el teléfono para recuperar la cuenta.»
- Una madre dice: «En esa página no le pudieron sacar nada: tenía el candado, igual que la tienda.»
- Otro padre, que trabaja en sistemas, propone subir el largo mínimo de la contraseña de la cuenta a 20 caracteres.
- El secretario propone pedirle a la tienda que revise cómo decide quién ve cada factura.

La comisión le encargó por escrito al padre que trabaja en sistemas que el sábado, junto con la tesorera, revise la configuración de la cuenta de la tienda. Él ofrece hacer también otra cosa: «Entro al correo de la cooperadora con la contraseña que la tesorera me pasó el año pasado, para ver si también lo tocaron.» El encargo no menciona el correo.

1. **Qué se protege.** ¿Qué activos están en juego? ¿Qué propiedad se afectó, con qué dato? Separá lo que consta de lo que no consta.
2. **Quién pudo y qué consta.** ¿Qué te consta sobre la tesorera: un motivo, una oportunidad o una evidencia que la una con el pedido? ¿Qué constancia haría falta y qué otra explicación sigue abierta?
3. **Riesgo y qué hacer.** Estimá probabilidad e impacto con criterios del caso. Elegí una respuesta al riesgo y escribí el riesgo residual.
4. **Dentro del permiso.** ¿Aceptarías la oferta del padre? Compará lo que propone con lo que le encargaron. ¿Qué dice el artículo 153 bis y qué pide el camino?
5. **El control que corresponde.** De las medidas que se dijeron en la reunión, ¿cuál atiende este problema y hasta dónde llega? ¿Por qué las otras no? Le pedís a la tienda qué cambió en la cuenta después de la sesión de las 21:02. Antes de leer «Para comparar», escribí qué esperás encontrar si tu elección es correcta.

### Para comparar (A2)

**Respuesta de la tienda.** «A las 21:20, desde esa misma sesión, se reemplazó el correo de recuperación de la cuenta por otro. La sesión sigue abierta. Anulamos el pedido.» ¿Acertaste? Explicá la coincidencia o la diferencia y qué no demuestra esta respuesta.

- **Qué se protege.** Activos: la cuenta de la tienda, que permite comprar a nombre de la cooperadora, y su contraseña, que quedó en manos de quien armó la página falsa. Se afectó la integridad de los pedidos: hay uno que nadie de la cooperadora autorizó. También la confidencialidad de la contraseña: consta que la tesorera la escribió en esa página. No consta quién estaba detrás ni qué más se hizo en la cuenta. Clases 1 y 5.
- **Quién pudo y qué consta.** Esta vez hay una evidencia: el log une el pedido con el usuario de la tesorera. Pero une la cuenta, no a la persona. La tesorera escribió la contraseña y el código en una página ajena, y la sesión se inició desde un equipo que la cuenta nunca había usado: cualquiera que tuviera esos datos esa noche tenía la misma oportunidad. Para atribuir el pedido a una persona haría falta algo más que el usuario: por ejemplo, qué equipo usa la tesorera y qué registra la tienda de ese otro equipo. Clase 2.
- **Riesgo y qué hacer.** Probabilidad alta de otro uso mientras la contraseña siga siendo la que se escribió en la página falsa y la sesión siga abierta. Impacto: compras a nombre de la cooperadora y, si alguien toca la recuperación, perder la cuenta. Respuesta razonable: reducir, reemplazando la contraseña, pidiendo que se cierren las sesiones y revisando los contactos de recuperación, y evitar el daño inmediato pidiendo que no se pague ni se despache el pedido. Riesgo residual: lo que se haya visto o hecho en la cuenta mientras la sesión estuvo abierta, y un método de acceso que se puede volver a engañar de la misma forma. Clases 3 y 5.
- **Dentro del permiso.** En parte. La revisión de la cuenta de la tienda con la tesorera, el sábado, está cubierta: la encargó la comisión por escrito y coinciden el objeto, la acción y el plazo. El correo no: es otro objeto, y que la tesorera le haya pasado la contraseña hace un año no es un permiso para entrar ahora. Se acepta la revisión de la tienda y se deja una consulta escrita a la comisión y a la tesorera por el correo. El artículo 153 bis habla de acceder sin la debida autorización o excediendo la que se tiene: tener un encargo no cubre lo que queda afuera. El camino pide autorización escrita con el alcance. Clase 4.
- **El control que corresponde.** Es un problema de credencial, y lo atiende la propuesta de la abuela: reemplazar la contraseña (y cualquier otra cuenta que la repita), pedir que se cierren las sesiones abiertas y revisar los contactos y métodos de recuperación. Subir el largo no sirve: la contraseña no se adivinó, se escribió en la página falsa, y una de 20 caracteres se entrega igual. El candado de la página falsa solo dice que la conexión iba cifrada hasta el servidor de ese nombre, que no era el de la tienda: no evalúa la honestidad de quien está del otro lado. Revisar quién ve cada factura es autorización, y acá la tienda recibió una contraseña y un código válidos. La respuesta coincide con esa elección: la sesión seguía abierta y alguien tocó la recuperación, así que cambiar solo la contraseña no alcanzaba. No demuestra quién estaba detrás ni dice nada del correo de la cooperadora. Hasta dónde llega: un código que se escribe a mano no resiste el engaño de un sitio que se hace pasar por otro; si la tienda ofrece un método que vincule la prueba con su dominio, eso evita que se repita de la misma forma. Clases 5, 6 y 7.

---

## Caso B · Los turnos del consultorio

Un consultorio de psicología da turnos por un formulario en su página. El formulario pide nombre, teléfono y el motivo de la consulta. La página tiene HTTPS, y el navegador verifica la identidad del servidor del consultorio.

Ema pidió un turno desde el wifi de un bar. Al día siguiente, el mozo le dijo: «Vi que estabas sacando turno con la psicóloga.» Ema le escribe al consultorio: quiere que le aseguren que, desde una red como la del bar, nadie pueda saber qué consultó ni que hizo la consulta.

En la reunión del consultorio:

- La secretaria dice: «Para mí, el dueño del bar mira lo que pasa por su wifi. Los vecinos ya se quejaron de él.»
- La recepcionista dice: «Yo le diría que lo que escribió no se ve, pero que se conectó con nosotros a lo mejor sí. Si eso le importa, que no pida turnos desde la red de otros.»
- Una de las psicólogas dice: «La página tiene candado; con eso, desde el bar no se puede saber nada de lo que hace en ella.»
- La persona que mantiene la página propone cifrar la base de datos donde se guardan los formularios.

La directora le encargó por escrito a una técnica comprobar qué se ve en una red wifi cuando se envía el formulario de turnos, con un router y un teléfono del consultorio y datos de prueba, el jueves. La técnica ofrece: «El jueves armo la red con el router del consultorio, mando un turno de prueba desde el teléfono del consultorio y miro qué se ve desde esa red.»

1. **Qué se protege.** ¿Cuál es el activo? ¿Qué propiedad le preocupa a Ema? Separá lo que consta de lo que no consta.
2. **Quién pudo y qué consta.** ¿Qué te consta sobre el dueño del bar: un motivo, una oportunidad o una evidencia que lo una con lo que dijo el mozo? ¿Qué constancia haría falta y qué otra explicación sigue abierta?
3. **Riesgo y qué hacer.** Estimá probabilidad e impacto con criterios del caso. Elegí una respuesta al riesgo y escribí el riesgo residual.
4. **Dentro del permiso.** ¿Aceptarías la oferta de la técnica? Compará lo que propone con lo que le encargaron. ¿Qué dice el artículo 153 bis y qué pide el camino?
5. **El control que corresponde.** De lo que se dijo en la reunión, ¿cuál atiende el requisito de Ema y hasta dónde llega? ¿Por qué las otras no? Antes de leer «Para comparar», escribí qué esperás que vea la técnica desde la red de prueba y qué esperás que no vea.

### Para comparar (B)

**Informe de la técnica, dentro del encargo.** «Desde la red de prueba se ven la dirección IP del servidor, el puerto 443, la hora de cada envío y su tamaño. La ruta de la página y los campos del formulario no se ven: viajan dentro de TLS. Esa dirección IP la comparten muchos sitios alojados en el mismo proveedor. Pero también se ve el nombre del sitio del consultorio, por dos lados: el teléfono usó el servicio de nombres (DNS) que ofrece la red y la consulta por ese nombre viajó sin cifrar; y al iniciar TLS el teléfono mandó el nombre a la vista, porque el servidor no usa ECH, la extensión que lo cifra.» ¿Acertaste? Explicá la coincidencia o la diferencia y qué no demuestra este informe.

- **Qué se protege.** El activo es la información de la consulta (el motivo, el nombre, el teléfono) y también el dato de que Ema pidió turno en ese consultorio. A Ema le preocupa la confidencialidad. Consta que el mozo dijo saber que sacaba turno. No consta cómo lo supo ni que haya visto el motivo. Clases 1 y 6.
- **Quién pudo y qué consta.** El dueño del bar maneja la red: tiene la oportunidad de mirar lo que pasa por ella. Que los vecinos se hayan quejado no lo une con este hecho. Nada vincula lo que dijo el mozo con algo observado en la red. Sigue abierto que el mozo haya visto la pantalla del teléfono, o que haya oído algo. Haría falta saber qué registra la red del bar y quién lo mira. Clase 2.
- **Riesgo y qué hacer.** Para el motivo de la consulta, probabilidad baja mientras el canal esté bien configurado. Para el dato de que se conectó al consultorio, probabilidad alta si alguien mira, porque con qué sitio se conecta el teléfono queda a la vista de quien maneja la red. Impacto alto para Ema: se sabría que consulta a una psicóloga. Respuesta razonable: no prometer más de lo que el canal cubre y avisarlo en la página; evitar el riesgo restante es decisión de cada paciente, sin usar redes de otros para pedir turnos, con el precio de la comodidad. Riesgo residual: en cualquier red, quien la maneja puede ver a qué dirección se conecta el teléfono y, mientras el nombre viaje a la vista, a qué sitio; con los datos del teléfono el observador cambia, no desaparece. Clases 3 y 6.
- **Dentro del permiso.** Sí, tal como la plantea. El encargo es escrito y coinciden el objeto (una red y un teléfono del consultorio, con datos de prueba), la acción (mirar qué se ve) y el plazo (el jueves). No toca redes, equipos ni datos de otras personas. Si después propusiera hacer la prueba en el wifi del bar o con turnos reales, eso quedaría afuera y habría que consultar. El artículo 153 bis habla de acceder sin la debida autorización o excediendo la que se tiene; acá no se excede. El camino pide autorización escrita con el alcance, y está. Clase 4.
- **El control que corresponde.** El requisito es del canal, y la respuesta es «en parte». La que acierta es la recepcionista: HTTPS cubre la ruta y los campos del formulario, así que el motivo, el nombre y el teléfono de Ema no se ven desde el bar; no cubre con qué servidor se conecta el teléfono, y la hora y el tamaño de los envíos pueden dejar pistas. La psicóloga promete de más. Cifrar la base protege los formularios guardados en el servidor, que es otro lugar: no cambia lo que se ve en la red del bar. Una predicción razonable era «se ven la dirección IP, el puerto, la hora y los tamaños; no la ruta ni los campos». El informe la corrige en un punto: una dirección compartida no identifica por sí sola al consultorio, pero el nombre del sitio sí, y viaja a la vista en la consulta de DNS y al iniciar TLS. Así que desde la red se puede saber que el teléfono se conectó con el consultorio aunque la dirección sea de muchos. Si el teléfono usara DNS cifrado, la consulta dejaría de verse; el nombre al iniciar TLS seguiría a la vista mientras el servidor no use ECH. No demuestra que el dueño del bar haya mirado ni cómo lo supo el mozo, y una red de prueba no es la del bar: otro teléfono puede consultar los nombres de otra forma. Clases 5, 6 y 7.

---

## Caso B2 · Variante (otro día)

Un club de lectura tiene una página donde cada socia publica reseñas. La página muestra cada reseña en un párrafo, tal como la escribió su autora, a todas las personas que entran. El sitio tiene HTTPS.

El martes, varias socias cuentan que al abrir una reseña la página se comportó de manera rara: se abrió una ventana que nadie pidió, con un aviso que el club no escribió. El log (registro automático) de la página muestra que esa reseña se publicó el lunes desde la cuenta de Paz. Paz dice que sí, que la publicó ella, y que copió el texto de otro sitio.

En la reunión:

- La presidenta dice: «Paz lo hizo a propósito. Siempre se queja del club.»
- El tesorero propone obligar a todas a cambiar la contraseña.
- La secretaria dice: «Tenemos HTTPS. Me parece que el problema está en la computadora de cada una.»
- La persona que mantiene la página propone aplicar output encoding (codificación de salida) para texto HTML al poner cada reseña en su párrafo.
- Una socia que es bibliotecaria dice: «Yo no aceptaría más reseñas con texto copiado de otros sitios. Que cada una escriba la suya.»
- Una socia que estudia programación ofrece publicar esta noche, en la página que usan todas, reseñas de prueba con distintos códigos «para ver cuál se ejecuta». Nadie se lo encargó.

1. **Qué se protege.** ¿Qué activos están en juego? ¿Qué propiedad se afectó o podría afectarse? Separá lo que consta de lo que no consta.
2. **Quién pudo y qué consta.** ¿Qué te consta sobre Paz: un motivo, una oportunidad o una evidencia que la una con lo que pasó? ¿Qué constancia haría falta y qué otra explicación sigue abierta?
3. **Riesgo y qué hacer.** Estimá probabilidad e impacto con criterios del caso. Elegí una respuesta al riesgo y escribí el riesgo residual.
4. **Dentro del permiso.** ¿Aceptarías la oferta de la socia? Compará lo que propone con lo que le encargaron. ¿Qué dice el artículo 153 bis y qué pide el camino?
5. **El control que corresponde.** De las medidas propuestas, ¿cuál atiende este problema y hasta dónde llega? ¿Por qué las otras no? Le pedís a quien mantiene la página que te muestre cómo se arma el párrafo de una reseña. Antes de leer «Para comparar», escribí qué esperás encontrar si tu elección es correcta.

### Para comparar (B2)

**Lo que muestra quien mantiene la página.** «El texto de la reseña se pone en el párrafo tal como llega, sin output encoding para texto HTML. En una copia de prueba, con la codificación, la misma reseña se ve como texto y no se abre ninguna ventana.» ¿Acertaste? Explicá la coincidencia o la diferencia y qué no demuestra esta prueba.

- **Qué se protege.** Activos: la página del club, que tiene que mostrar las reseñas como texto, y quienes la leen, porque el daño recae sobre ellas. Se afectó la integridad de la página: muestra algo que el club no escribió. Consta que el navegador hizo algo que nadie pidió al abrir esa reseña. No consta qué más hizo ese código ni que se haya llevado datos. Clases 1 y 7.
- **Quién pudo y qué consta.** Esta vez hay una evidencia que une a Paz con la reseña: el log dice que salió de su cuenta, y ella misma dice que la publicó. Lo que no consta es la intención. Que se queje del club es, como mucho, un motivo posible, y no dice que supiera qué hacía el texto que copió. Sigue abierto que lo haya pegado sin saberlo. Para hablar de intención haría falta otra evidencia, por ejemplo que el código no estuviera en el texto original del otro sitio. Clase 2.
- **Riesgo y qué hacer.** Probabilidad alta: le pasa a quien abre esa reseña. Impacto: el daño recae sobre quien lee, y no se sabe todavía qué hace el código. Respuesta razonable: evitar mientras tanto, quitando esa reseña de la página, y reducir, pidiendo el output encoding. Riesgo residual: lo que el código ya haya hecho en los navegadores de quienes la abrieron, y otros lugares de la página donde se muestren textos de las socias sin revisar. Clases 3 y 7.
- **Dentro del permiso.** No. Nadie se lo encargó, y publicar código en la página que usan todas afecta a otras personas. El artículo 153 bis habla de acceder sin la debida autorización o excediendo la que se tiene. El camino pide autorización escrita, con alcance; una prueba así se hace en una copia, no en la página de todas. Clase 4.
- **El control que corresponde.** Es un caso de cross-site scripting (XSS): la reseña llega al navegador como parte de la página y no como texto. Lo atiende la propuesta de quien mantiene la página: el output encoding para texto HTML en el párrafo. No aceptar textos copiados no lo corrige: el problema no es de dónde salió el texto sino cómo lo pone la página; una reseña escrita a mano con los mismos caracteres hace lo mismo, y la página no tiene forma de saber si un texto es copiado. Cambiar contraseñas no corrige la página: nada en el caso dice que una credencial haya fallado, y la reseña salió de la cuenta de su autora. HTTPS protege el camino, y el código viene del propio contenido que entrega el servidor. La prueba coincide con esa elección. No demuestra qué pasó en la computadora de cada socia ni que Paz lo haya hecho a propósito. Hasta dónde llega: la receta vale para texto en un párrafo; si la reseña se usara en un enlace o con formato, cambió el uso. Clases 5, 6 y 7.

---

> Casos ficticios escritos para Paths To, con la misma licencia que el resto del material (CC BY-SA 4.0).
