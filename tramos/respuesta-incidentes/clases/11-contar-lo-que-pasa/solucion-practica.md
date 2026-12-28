# Solución: nueve avisos

Tus frases pueden ser otras, y tus citas también, si la entrada dice eso. Estos avisos pasan `revisar.py` sin ninguna `FALLA` ni `mirá`. Están también en `solucion/`. El caso es inventado.

## 1. Dos textos en inglés

- **El ejemplo del NCSC:** decir que no hay impacto conocido en los datos del personal o en los personales. «Avoid saying anything that may have to be retracted later».
- **Cambia** lo que le preocupa y necesita cada grupo; **quedan iguales** los puntos centrales: «ensuring that the core points are consistent across them».
- **No especular** sobre la causa, el alcance ni quién está detrás.
- **RS.CO-02:** qué se informa, a quién y en qué momentos, con un primer aviso y otros regulares: «what must be reported to whom and at what times».
- **RC.CO-04:** qué se está haciendo para recuperarse y para que no se repita: «to prevent a recurrence».

## 2. A los 20 minutos

**Los canales:** se descartan `correo` y `chat`. La contraseña de `operador2` es la del correo [9], y el chat se abre con un código que llega ahí [12]. Para el equipo y la comisión tampoco sirven los que lee cualquiera. A los grupos se les avisa por donde miran: la página principal, la radio, la puerta o el teléfono.

```text
[equipo]
canal: telefono, persona
pasa: Alguien entró a `reservas` con la cuenta `operador2` [2]. Iván sacó la página de internet a las 9:14 [4]. Dirige Lucía [3].
afecta: Nadie puede ver ni pedir turnos [4]. Los seis de hoy se hacen como dice la lista impresa [7].
hacer: No uses el correo ni el chat de la radio: podrían estar leyéndolos [12]. No tomes turnos nuevos [8].
no sabemos: Si leyeron el correo ni si copiaron los datos de los grupos [10 11].
proximo: A las 10:30, haya o no novedades [15].

[direccion]
canal: telefono
pasa: Alguien usó una cuenta de la radio para entrar a `reservas` [2]. La página está fuera de internet desde las 9:14 [4]. La misma cuenta entra en `fonoteca` [13].
afecta: A los 63 grupos que piden el estudio [5]. Los seis turnos de hoy se hacen [7].
hacer: Digan por teléfono, antes de las 10:00, si `fonoteca` se corta ahora o a las 13:30: cortarla ahora nos deja sin programas grabados [14]. No usen el correo ni el chat [12].
no sabemos: Todavía no sabemos si copiaron los datos de los grupos ni si leyeron el correo [10 11].
proximo: A las 10:30, haya o no novedades [15].

[usuarios]
canal: pagina, aire, puerta
pasa: Alguien entró sin permiso a la página de turnos del estudio [2 3]. La cerramos a las 9:14 [4].
afecta: Por ahora no se pueden ver ni pedir turnos [4].
hacer: Si tenés turno hoy, vení a tu hora: tenemos la lista impresa [6 7]. Para pedir uno nuevo, esperá a que la página vuelva [8].
no sabemos: Todavía no sabemos si copiaron tu nombre y tu teléfono [5 11].
proximo: A las 10:30, en esta página y al aire, haya o no novedades [15].
```

- **Lo de las citas en las indicaciones:** «vení a tu hora» sale de una decisión, la 7. Si nadie lo hubiera decidido, no lo podrías prometer.
- **«Alguien entró»** alcanza para el público. El nombre de la cuenta va solo en el aviso del equipo.
- **La lista de los grupos:** la 5 dice qué datos hay, y la 11 pregunta si los copiaron. Con esas dos se puede decir qué está en duda, sin decir que pasó ni que no pasó.
- **El renglón de la comisión** pide una decisión, con la hora y lo que cuesta. Sin eso, se entera y no hace nada.

## 3. A las 3 horas

**Lo que era falso:** «No hay datos afectados». No estaba en tus avisos: lo agregó Marta a las 12:33 UTC, para que nadie se asustara [16]. A esa hora nadie lo había comprobado. Lo desmiente la 20: descargaron la lista entera. Aunque la frase no fuera tuya, salió con tus avisos, y quien la leyó no distingue quién la puso.

```text
[equipo]
canal: telefono, persona
corrige: El aviso de las 9:30 decía «No hay datos afectados» [16]. No era cierto: descargaron la lista entera de los grupos [20].
pasa: La lista salió a las 8:41, y lo supimos a las 11:48 [20]. `reservas` sigue cerrada [25]. `operador2` se anula a las 13:30 [17].
afecta: A una persona de cada uno de los 63 grupos: alguien tiene su nombre y su teléfono [5 20].
hacer: Seguí sin usar el correo ni el chat [12]. Si llama un grupo, decile que la radio no cobra y que corte si le piden plata o datos [23].
no sabemos: Quién fue ni para qué quiere la lista [22]. Si leyeron el correo: la empresa contesta mañana [10 19].
proximo: A las 14:00, haya o no novedades [28].

[direccion]
canal: telefono
corrige: En el aviso de las 9:30 dijimos que no había datos afectados [16]. Estaba mal: copiaron el nombre y el teléfono de los 63 grupos [20].
pasa: El incidente subió a nivel alto [21]. `reservas` vuelve desde una copia, después de anular `operador2`. No hay hora [25].
afecta: A los 63 grupos, que pueden recibir llamados de alguien que se haga pasar por la radio [20 23].
hacer: Consigan, antes de las 13:00, dos personas para atender los llamados [27]. Sigan sin usar el correo ni el chat [12].
no sabemos: Todavía no sabemos quién fue ni si leyeron el correo [22 10].
proximo: A las 14:00, haya o no novedades [28].

[usuarios]
canal: pagina, aire, puerta, telefono
corrige: A las 9:30 dijimos que no había datos afectados [16]. No era cierto: copiaron el nombre y el teléfono de quien anotó a cada grupo [20].
pasa: La página de turnos sigue cerrada y todavía no hay hora de regreso [25].
afecta: Si anotaste a un grupo, alguien tiene tu nombre y tu teléfono [20]. La página no guardaba otros datos personales [5].
hacer: La radio no cobra el estudio: si te llaman en nuestro nombre y te piden plata o datos, cortá [23]. Si tenés turno mañana, llamanos para confirmarlo [26].
no sabemos: Todavía no sabemos quién fue ni para qué quiere la lista [22].
proximo: A las 14:00, haya o no novedades [28].
```

1. **El detalle que no se publica:** la cuenta `operador2`, y que todavía abre `fonoteca`. También que su contraseña es la del correo. Se calla hasta que la cuenta esté anulada en los dos lados y no se pueda entrar: eso pasa a las 16:36 UTC, en la entrada 29. Que copiaron nombres y teléfonos sí se publica: les toca a ellos.
2. **La entrada 20** pasó a las 11:41 y se anotó a las 14:48. A las 12:30 nadie lo sabía. Tu aviso con «todavía no sabemos si copiaron los datos» era cierto entonces, y ahora no se cambia: se manda otro.
3. **A la comisión:** «No hay hora de regreso: falta probar la copia y anular la cuenta. A las 14:00 les contamos cómo sigue». La 25 lo dice con esas palabras. Las 13:30, cuando se anula la cuenta, no es la hora en que vuelve la página.

**Por qué el grupo llama a la radio, y no al revés:** alguien tiene la lista de teléfonos. Si la radio llama, no hay forma de distinguirla de esa persona. Está en el motivo de la 26.

## 4. Volvió el servicio

**Volvió** la página [37]. **Se perdieron** tres turnos [35]. **No tiene vuelta** la lista copiada [20]: anular la cuenta no la borra de donde esté.

```text
[equipo]
canal: chat, telefono
pasa: `reservas` volvió a las 15:30, desde la copia de ayer a las 18:00 [34 37]. `operador2` está anulada ahí y en `fonoteca` [29].
afecta: Tres turnos pedidos entre la copia y el corte se perdieron, y no sabemos de qué grupos son [35].
hacer: Ya podés usar el correo y el chat [32]. Si ves un turno que cambió solo, avisale a Lucía en el momento [38].
no sabemos: Si alguien leyó el correo antes del cambio de contraseña: la empresa contesta mañana [10 19]. Quién fue [22].
proximo: Mañana, 15 de octubre, a las 9:00, conteste o no la empresa del correo [40].

[direccion]
canal: telefono, correo
pasa: `reservas` funciona desde las 15:30 [37]. La cuenta con la que entraron está anulada, y probamos que no entra [29].
afecta: Los nombres y teléfonos de los 63 grupos siguen en manos de otra persona: eso no se deshace [20]. Se perdieron tres turnos [35].
hacer: Mañana tienen que decidir si cada persona pasa a tener su propia cuenta: hoy nadie sabe quiénes usaban la compartida [39].
no sabemos: Todavía no sabemos quién fue ni si leyeron el correo [22 10].
proximo: Mañana, 15 de octubre, a las 9:00, conteste o no la empresa del correo [40].

[usuarios]
canal: pagina, aire, puerta
pasa: La página de turnos volvió a las 15:30 [37]. Anulamos la cuenta con la que entraron [29].
afecta: Se perdieron tres turnos pedidos entre ayer a las 18:00 y hoy a las 9:14 [35 36]. Quien copió la lista sigue teniendo tu nombre y tu teléfono [20].
hacer: Si pediste un turno en ese rato, pedilo de nuevo [36]. Si te llaman en nuestro nombre y te piden plata o datos, cortá [23].
no sabemos: Todavía no sabemos quién fue ni para qué quiere la lista [22].
proximo: Mañana, 15 de octubre, a las 9:00 [40].
```

- **Los canales cambiaron:** la contraseña del correo es otra y se cerraron las sesiones [30], así que el equipo y la comisión pueden volver al correo y al chat [32]. El teléfono sigue siendo válido.
- **Las dos horas del turno perdido:** ayer a las 21:00 UTC son las 18:00 de la radio, y hoy a las 12:14 son las 9:14.
- **«La cuenta ya no entra»** es lo que se probó. «Ya no puede entrar nadie» sería más de lo que dice la 29.
- **El consejo sobre los llamados sigue:** la 23 no venció porque la página haya vuelto.

## 5. Un aviso que suena bien

1. **La causa supuesta:** «Por una falla en la actualización que instaló nuestro proveedor». La 6 lo pregunta. Además le echa la culpa a alguien.
2. **La hora prometida:** «A las 18:00 va a estar todo listo». Sale de la 8, que son las 21:00 UTC, y también es una pregunta: falta probar la copia.
3. **La que tranquiliza:** «Tus datos están a salvo». La 7 pregunta justo eso.
4. **Lo que falta:** qué tiene que hacer quien llega hoy con su entrada. Está en la 5 y en la 9. Tampoco dice qué no se sabe, y conviene agregarlo: sale de las tres preguntas que el aviso dio por contestadas.

«Los turnos de hoy se hacen» y «Volvemos a informar a las 16:00» están bien, y se quedan.

```text
[publico]
pasa: El programa que revisa las entradas en la puerta no funciona [1].
afecta: A quienes vienen hoy: los turnos se hacen, y se entra de otra manera [5].
hacer: Mostrá en la puerta tu comprobante de compra, en papel o en el celular [5]. Si no lo tenés, pedí en la boletería que te busquen en la lista [9].
no sabemos: Todavía no sabemos qué causó la falla, si alguien vio los datos de quienes compraron ni cuándo va a estar arreglado [6 7 8].
proximo: A las 16:00, haya o no novedades [10].
```

Contar que los archivos aparecieron con otro nombre [2] no es falso, pero a quien viene a patinar no le sirve para nada.

## 6. La guardería de lanchas

1. Un aviso posible:

   > **Corrige:** a las 11:00 dijimos que el portón no se había visto afectado [3]. No era cierto: a las 9:50 lo abrieron sin permiso [4].
   > **Qué pasa:** alguien ajeno usó la app [1]. Desde las 10:20 el portón no depende de ella: se abre con llave, y siempre hay alguien ahí [2].
   > **A quién afecta:** a quienes tienen su lancha acá. Todavía no sabemos si falta algo de adentro. Las 40 lanchas están [5].
   > **Qué hacer:** vení o llamanos por teléfono para revisar lo que dejaste a bordo [8].
   > **Qué no se sabe:** todavía no sabemos si alguien entró por el portón [6].
   > **Próximo aviso:** a las 16:00 [9].

2. **Por teléfono, y con un cartel en la guardería.** Por la app no: quien usa `muelle` la administra, así que puede leer lo que se manda o mandar otra cosa. También vale otro medio que no dependa de esa cuenta.
3. **La cuenta `muelle`, y que sigue abierta** [7]. Contar que alguien usó la app sí se puede.
4. **«No falta nada» es más de lo que se sabe.** La 5 cuenta lanchas, no lo que había adentro, y por eso la 8 les pide a los dueños que revisen. Una frase que se sostiene: «Contamos las lanchas y están las 40».
5. **Ninguna.** «Una falla menor»: la 1 ya decía que había alguien ajeno. «El portón no se vio afectado»: nadie lo había comprobado, y a las 14:40 se supo que no era cierto. «Hoy vuelve todo a la normalidad»: ninguna entrada lo dice.

## La fila que quedó en la lectura 2

| Quién lee | Qué hacer | Por dónde | Qué no va |
| --- | --- | --- | --- |
| Alumnos | Venir a la clase de hoy, que se da igual: hay una lista en papel | La página de la autoescuela, o el teléfono | La cuenta `instructor` y que todavía abre `examenes` |

Que no se sabe si copiaron datos sí va. Por correo no: se abre con la misma contraseña.
