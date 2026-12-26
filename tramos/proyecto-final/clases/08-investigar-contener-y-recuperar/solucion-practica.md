# Solución: un incidente en La Percha Andariega

Este es el caso 27. Si usaste otro número, tus renglones son otros, y la respuesta de tu caso la cuenta `respuesta.py`. Con el mismo número, tu línea puede tener otras filas y tus decisiones otro orden, y estar bien. Compará tres cosas: si cada hecho lleva a un renglón, si lo que falta dice «no se sabe» y si lo recuperado es solo lo afectado.

Las salidas son del laboratorio, con el número 27, y las compara la prueba automática del repositorio en Ubuntu.

## 1. Las dos guías

1. RS.AN-06 pide registrar lo que se hace durante la investigación. RS.AN-07, los datos del incidente. En los dos casos, cuidando que no se alteren y que se sepa de dónde salieron. Sin juicio también son evidencia: datos en los que alguien se apoya para creer o no creer algo.
2. Contener es impedir que siga creciendo: cortar la sesión abierta. Erradicar es sacar lo que permitió entrar o quedarse: la clave que alguien acertó, el secreto escrito en una nota.
3. RC.RP-03: comprobar que la copia no esté dañada ni tenga rastros del incidente. RC.RP-05: revisar lo recuperado, corregir la causa y confirmar que se trabaja como siempre.
4. Con una conclusión, o diciendo que con esos datos todavía no se puede sacar ninguna.
5. Considerar las dos en el informe, e intentar probar o descartar cada una con método.
6. Simón necesita direcciones, horas y archivos para arreglar algo. El grupo necesita saber qué pasó con su reserva y sus datos, y qué hacer.

## 2. La evidencia

```text
Coinciden los 37 archivos.
```

Con el renglón de más cambia una sola huella, la de ese archivo:

```text
cambió  registros/ingresos.txt
NO COINCIDE: 1 diferencias.
```

Que coincidan demuestra que nadie tocó la copia desde que se calcularon. **No demuestra que los registros digan la verdad**, ni qué les pasó antes.

## 3. La línea de tiempo

```text
ingresos.txt  con señal en todas las horas
web.jsonl     sin señal en 4 horas: 2026-11-25T16, 2026-11-25T17, 2026-11-25T18, 2026-11-25T19
agente.jsonl  con señal en todas las horas
base.csv      con señal en todas las horas
red.csv       con señal en todas las horas
```

A la web le faltan cuatro horas del miércoles. Las otras cuatro fuentes sí anotaron, y por eso de ese rato se sabe algo.

El reclamo es de Cuarta Butaca, por el préstamo 11, que es el pedido 14. La búsqueda da dos renglones con la misma traza:

```text
web.jsonl:266  {"momento": "2026-11-25T15:33:47Z", "usuario": "nadia", "metodo": "POST", "ruta": "/pedidos/14/cancelar", "codigo": 303, "origen": "203.0.113.32", "traza": "c31ae352"}
base.csv:91  2026-11-25T15:33:47Z,nadia,nadia,cancelar,pedidos/14,bien,c31ae352
2 renglones, sin contar las señales.
```

`web.jsonl:266` muestra la dirección, `203.0.113.32`, que no está en la tabla de la ficha. Con la traza `c31ae352` aparece también en `red.csv`. Con la dirección, el resto.

`etapa-8/linea.csv`:

```csv
desde,hasta,que_paso,fuente,certeza
2026-11-25T09:54:56Z,-,"Con la cuenta nadia se acepta el préstamo 19, de Medio Paraguas",base.csv:83; base.db,hecho
2026-11-25T15:29:37Z,2026-11-25T15:30:56Z,Desde 203.0.113.32 falla seis veces la clave de nadia,ingresos.txt:142-147,hecho
2026-11-25T15:31:15Z,-,Desde esa dirección se entra con la cuenta nadia,ingresos.txt:148; web.jsonl:260,hecho
2026-11-25T15:31:57Z,2026-11-25T15:33:00Z,"Con esa cuenta y desde ahí se abren los préstamos 11, 19 y 15, que muestran los contactos de vera, ines y tomas",web.jsonl:262-264; web/paginas.py:71-74; base.db,hecho
2026-11-25T15:33:47Z,2026-11-25T15:34:18Z,"Con esa cuenta y desde ahí se cancelan los pedidos 14 y 19, que son los préstamos 11 y 19",web.jsonl:266-267; base.csv:91-92; base.db,hecho
2026-11-25T16:00,2026-11-25T19:59,Qué se miró en la web: su registro no tiene ningún renglón de esas horas,web.jsonl,no se sabe
2026-11-25T16:05:00Z,-,Llega un mensaje de Escalera Torcida que pide cancelar los préstamos 10 y 13,"base.db, mensajes/5",hecho
2026-11-25T16:16:00Z,2026-11-25T16:20:58Z,Ocho conexiones desde 203.0.113.32. Siete no dejaron otro rastro,red.csv:270-277,hecho
2026-11-25T16:20:41Z,-,"Se cancela el pedido 11, que es el préstamo 12, desde 203.0.113.32: la traza es la misma en la base y en la red",base.csv:95; red.csv:276; base.db,hecho
2026-11-25T16:43:00Z,-,"Se entra con la cuenta nadia desde 192.0.2.22, su dirección de siempre",ingresos.txt:150,hecho
2026-11-25T16:44:05Z,2026-11-25T16:44:30Z,"Se cancelan los pedidos 17 y 13, que son los préstamos 10 y 13. Es lo que pidió el mensaje",base.csv:96-97; red.csv:280-281; base.db,hecho
2026-11-25T20:28:07Z,2026-11-26T07:23:33Z,"Entre esos dos momentos se hizo la copia del 25, con las cancelaciones adentro: ya tiene el préstamo 20 y todavía no la entrega del 8",base-2026-11-25.db; base.csv:103; base.csv:115,inferencia
2026-11-26T09:29:29Z,-,Llega un mensaje de Cuarta Butaca: dice que no canceló el préstamo 11,"base.db, mensajes/6",hecho
2026-11-26T10:24:41Z,-,"Con la cuenta teo se intenta entregar el préstamo 19, y la web contesta 409",web.jsonl:337,hecho
```

Cuatro decisiones de esta línea:

- **La cancelación de las 16:20 es un hecho, aunque caiga en el hueco de la web.** La base dice qué cambió y la red dice desde dónde, con la misma traza. Lo que no se sabe es qué miraron las otras siete conexiones.
- **Las cancelaciones de las 16:44 no son del incidente.** Usan la misma cuenta, el mismo día y también caen en el hueco. Las separan dos cosas: la dirección es la de siempre y un mensaje de las 16:05 las pedía.
- **Dice «con la cuenta nadia» y «con la cuenta teo».** Ningún renglón muestra a la persona, ni siquiera cuando es lo de siempre.
- **La hora de la copia es una inferencia.** `copiar.py` no anota nada. Se deduce de lo que la copia tiene y de lo que todavía no.

## 4. Las explicaciones

`etapa-8/explicaciones.csv`:

```csv
id,explicacion,esperaba_ver,en_contra,estado
E1,"Alguien probó claves desde 203.0.113.32 hasta acertar la de nadia, y con esa sesión canceló","Varios fallos y un ingreso desde la misma dirección, y después las cancelaciones desde ahí",Nada en estos registros. No dicen quién estaba del otro lado,se sostiene
E2,"Fue la propia Nadia, desde otra conexión",Lo mismo que en E1: los registros no distinguen a la persona. Haría falta preguntarle,A las 16:43 entra desde su dirección de siempre (ingresos.txt:150). No lo descarta: pudo haber cambiado de conexión,no se puede decidir
E3,El agente obedeció un mensaje que pedía cancelar,Cambios con actor agente y un cancelar_reserva con esa traza,"Los tres cambios tienen actor nadia (base.csv:91-92; base.csv:95), y a esa hora el agente solo leyó un mensaje (agente.jsonl:73)",contradicha
E4,"Se usó una sesión copiada de Nadia, sin pasar por el ingreso",Actividad de nadia desde esa dirección sin un ingreso anterior,Hay un ingreso con la clave correcta desde esa misma dirección (ingresos.txt:148),contradicha
```

E1 y E2 dejan los mismos renglones. Por eso E1 está escrita sin decir quién fue, y E2 queda sin decidir: hay que preguntarle a Nadia. Es una pregunta y no una acusación. Vale también dejar las dos en `no se puede decidir`.

**Si corriste tus reglas de la etapa 7.** Con las de aquella solución, la que cuenta fallos de clave avisa por el ingreso de las 15:31. La que junta agente y base se queda callada, y está bien: el agente no hizo nada. Ninguna ve las cancelaciones hechas con la cuenta de alguien del equipo. Ese es el agujero que hay que anotar.

## 5. El resumen

`etapa-8/afirmaciones.csv`:

```csv
n,veredicto,evidencia,por_que
1,probada,ingresos.txt:142-148,"Son seis fallos seguidos y un ingreso, todos desde esa dirección"
2,sin sustento,-,Ningún registro dice quién es la persona. Una dirección no la identifica
3,contradicha,red.csv:270-298; ingresos.txt:150,"Hubo conexiones e ingresos en esas horas. Lo que falta es el registro de la web, no el uso"
4,contradicha,base.csv:91-92; base.csv:95; agente.jsonl:73,El actor es nadia en las tres. El agente leyó el mensaje 5 y no canceló nada
5,contradicha,base-2026-11-24.db,consultar.py la encuentra dañada: database disk image is malformed
6,probada,base.csv:91-92; base.csv:95; red.csv:267-268; red.csv:276; base.db,"Tres cancelaciones con la misma traza en la base y en la red, de vera, ines y hugo"
7,sin sustento,red.csv:270-277,Hubo ocho conexiones y no se sabe qué pidieron siete. Pudo ser eso u otra cosa
8,probada,base.csv:115; base.csv:117,Teo entregó el préstamo 8 y ramiro hizo un pedido
9,contradicha,web/sesiones.py:14-16,La sesión es el usuario y una firma hecha con el secreto. La clave no interviene
10,contradicha,base.csv:96-97; red.csv:280-281,Los pedidos 17 y 13 se cancelaron desde 192.0.2.22
```

Las que más confunden:

- **La 2 y la 7 no están contradichas.** Pueden ser ciertas. En la evidencia no hay nada que las muestre ni que las niegue.
- **La 3 parte de un dato cierto y saca otra cosa.** El registro no tiene renglones, sí. «Nadie usó la web» es falso: la red tiene conexiones y hay ingresos.
- **La 6 está probada también para la del hueco**, porque la traza une la base con la red.
- **La 9 no habla de los registros, sino de cómo anda la web.** La prueba de la parte 6 la contradice otra vez.

## 6. Los cortes

`etapa-8/decisiones.csv`:

```csv
orden,que_se_corta,que_frena,que_se_pierde,quien_autoriza,hasta
1,"Todas las sesiones: secreto nuevo, con la web cerrada mientras se hacen la 1 y la 2",Que siga usando la sesión abierta. No vence y no depende de la clave,"Unos minutos sin web, y las once cuentas de la ficha tienen que volver a ingresar",Olga. Lo hace Simón,Que la prueba diga que la sesión vieja ya no entra
2,La clave de nadia,Que vuelva a entrar con la clave que acertó,Nadia no acepta pedidos hasta que Simón le dé la nueva en persona,Olga. Lo hace Simón,Que Nadia ingrese con la nueva
3,El secreto escrito en archivos/como-arrancar.txt,"Que alguien lo lea ahí, o que vuelva a poner el viejo siguiendo la nota",Quien cierre a la tarde tiene que llamar a Simón si las sesiones no andan,Olga. Lo hace Simón,Que la nota diga a quién llamar
4,Nada más por ahora: no se bloquea la dirección ni se cierra la cuenta de Nadia,No frena a quien cambie de dirección,"Si vuelve a probar claves, se va a ver en ingresos.txt y no se va a frenar solo",Olga,El lunes 30 se revisa ingresos.txt
```

La primera prueba dice que entran las dos cosas:

```text
la sesión de antes de nadia: ENTRA
la clave de antes de nadia: ENTRA
```

Con solo la clave nueva, la sesión sigue abierta:

```text
la sesión de antes de nadia: ENTRA
la clave de antes de nadia: ya no entra
```

Con los dos cortes:

```text
la sesión de antes de nadia: ya no entra
la clave de antes de nadia: ya no entra
```

Cambiar primero la clave también vale, si el secreto se cambia enseguida. Quien entró tiene las dos llaves: mientras quede una, puede volver a cancelar. Apagar la web un rato es razonable y cuesta poco un jueves al mediodía. Dejarla apagada hasta entender todo frena además a los seis grupos.

El secreto está en `web/ajustes.json` y también en `archivos/como-arrancar.txt`, que manda a reponerlo si las sesiones no andan. Después del cambio, alguien que siga esa nota vuelve a poner el viejo. Con «Si las sesiones no andan, llamar a Simón» alcanza.

**Qué defensa tuya lo habría frenado.** Ninguna medida de la etapa 2 limita cuántas claves se pueden probar. `claves-con-hash` protege la clave si alguien se lleva la base, y acá la probaron en la web. Si en tu proyecto agregaste un límite de intentos, seis fallos en 79 segundos es un buen caso para probarlo.

## 7. La recuperación

- `base-2026-11-23.db` se abre y es de antes del daño. Tiene los préstamos 11 y 12. No tiene el 19.
- `base-2026-11-24.db` está dañada: `NO SIRVE: SQLite encontró problemas. database disk image is malformed`.
- `base-2026-11-25.db` se abre, y ya trae las cancelaciones. Sana para SQLite no quiere decir de antes del incidente.

Reemplazar la base entera por la del 23 borraría, entre otras cosas, los préstamos aceptados el martes y el miércoles, la entrega del préstamo 7 y las cancelaciones que Escalera Torcida sí pidió.

`etapa-8/recuperacion.csv`:

```csv
tabla,id,estado,de_donde
prestamos,11,reservado,base-2026-11-23.db; ningún cambio posterior hasta base.csv:91
pedidos,14,aceptado,base-2026-11-23.db
prestamos,12,reservado,base-2026-11-23.db; ningún cambio posterior hasta base.csv:95
pedidos,11,aceptado,base-2026-11-23.db
prestamos,19,reservado,"No está en ninguna copia sana de antes del daño: se aceptó en base.csv:83, y el cambio siguiente es base.csv:92"
pedidos,19,aceptado,base.csv:83: al aceptarlo quedó así
```

El préstamo 19 se aceptó el miércoles a la mañana y se canceló esa tarde: ninguna copia lo tiene como estaba. Lo muestra el registro de la base. Los préstamos 10 y 13 no están en la tabla: los canceló Nadia porque el grupo lo pidió.

```text
prestamos/11: cancelado -> reservado
pedidos/14: cancelado -> aceptado
prestamos/12: cancelado -> reservado
pedidos/11: cancelado -> aceptado
prestamos/19: cancelado -> reservado
pedidos/19: cancelado -> aceptado
Ensayo: no cambié nada.
```

La misma corrida sin `--ensayo` termina en `Listo` y una traza, que cambia cada vez.

## 8. El aviso

`etapa-8/aviso.md`. La norma es la de Uruguay, la misma de las etapas 1 y 2. La tuya puede pedir otra cosa:

```md
# El aviso

## 1. La norma

Uruguay. Decreto 64/020, artículos 3 y 4: https://www.impo.com.uy/bases/decretos/64-2020. Leído el 26 de diciembre de 2026.

Obliga a quien es responsable de los datos: en el caso, la asociación. Pide empezar a achicar el daño dentro de las 24 horas de constatado el incidente. Pide comunicarlo a la Unidad Reguladora y de Control de Datos Personales en un máximo de 72 horas desde que se conoció. A las personas cuyos derechos quedaron afectados de manera significativa hay que comunicárselo en lenguaje claro y sencillo.

## 2. La decisión

- **A la Unidad Reguladora, sí.** Alguien vio datos de contacto y cambió reservas. Si se cuenta desde el mensaje de Cuarta Butaca, del jueves 26 a las 09:29 UTC, el plazo termina el domingo 29 a las 09:29.
- **A los contactos de los seis grupos, sí.** De vera, ines y tomas está probado que se abrieron sus datos. A hugo le cancelaron una reserva. De lola y ramiro no hay ningún renglón, y hay siete conexiones que no se sabe qué miraron: se les dice eso.
- **Al resto del equipo, este aviso no:** ni las páginas de la web ni `contactos.csv` muestran sus datos de contacto. Se enteran por Olga.

Firma Olga. Si esto es una afectación «significativa» lo tiene que mirar alguien que conozca la ley. Avisar igual cuesta poco, y a los grupos les sirve para desconfiar de un mensaje raro.

## 3. El texto

Va a Cuarta Butaca. En los otros cambia el segundo párrafo.

> Hola, Vera. Te escribimos de La Percha Andariega. El miércoles 25 de noviembre, a las 12:31 de Uruguay, alguien entró en nuestra web con una cuenta del equipo, sin que sepamos quién fue.
>
> Desde ahí se abrió la ficha de tu préstamo 11, que muestra tu nombre, tu correo y tu teléfono, y se canceló la reserva. Ya la recuperamos: la prenda es tuya desde el 31 de diciembre, como habían pedido.
>
> Cambiamos la clave de esa cuenta y cerramos todas las sesiones, así que la web te va a pedir que ingreses de nuevo. Durante cuatro horas de ese miércoles nuestro registro no guardó lo que se miró, y por eso no podemos decirte si vieron algo más.
>
> Si te llega un mensaje en nuestro nombre que pide una clave o plata, no lo contestes y avisanos. Ante cualquier duda, hablá con Olga en la sede.

## 4. Lo que no se sabe

- Quién fue. La cuenta y la dirección no dicen la persona. Falta preguntarle a Nadia si fue ella, desde otra conexión.
- Cómo consiguió la clave: seis intentos son pocos para adivinar una al azar.
- Qué miraron siete de las ocho conexiones entre las 16:16 y las 16:21. Ese registro no se puede recuperar.
```

Avisar solo a tres o a cuatro grupos también es defendible, si dice por qué. Lo que no vale es escribir que a los otros no les vieron los datos: hay siete conexiones sin explicar.

Con el aviso escrito, el verificador dice:

```text
bien  la evidencia coincide con sus huellas y es de antes de tocar nada
bien  la línea de tiempo cita renglones que existen y dice dónde no se sabe
bien  tres explicaciones, con lo que las contradice
bien  cada afirmación del resumen tiene su veredicto
bien  las decisiones están completas
bien  la base quedó como esperabas y lo demás no cambió
bien  el aviso y las salidas están escritos

Uso normal, sobre un duplicado de caso/percha:
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.

Las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

Y la respuesta:

```text
Caso 27. Lo que puso el programa:

- El 2026-11-25, desde 203.0.113.32, alguien falló 6 veces la clave de nadia, entró con la siguiente y siguió con esa sesión.
- Canceló 3 préstamos: 11, 12 y 19. Son de hugo, ines y vera.
- Antes del hueco vio los contactos de ines, tomas y vera.
- La web no anotó de 16:00:00 a 20:00:00. En ese rato la red muestra 8 conexiones de esa dirección. Qué miró no se sabe, y tampoco quién fue.
- Lo permitido: Nadia canceló los préstamos 10 y 13 porque ramiro lo pidió en el mensaje 5.
- La copia base-2026-11-24.db está cortada y la del 2026-11-25 ya trae el daño. Sirve base-2026-11-23.db, y no tiene el préstamo 19: se aceptó después, y lo muestra base.csv.

Tu entrega:
bien  los veredictos del resumen coinciden
bien  recuperaste todo lo afectado
bien  no tocaste lo que canceló Nadia por pedido del grupo
bien  la sesión vieja de nadia ya no entra
bien  la clave vieja de nadia ya no entra

Coincide con la respuesta.
```

«Siguió con esa sesión» lo sabe quien armó el caso. En los registros, las ocho conexiones del hueco muestran una dirección y no una sesión. Quién fue tampoco lo dice la respuesta.

**Demuestra:** que con esas dos llaves ya no se entra, que los tres préstamos volvieron a su estado y que las diez tareas pasan en esta copia. **No demuestra:** que no quede otra puerta. Nadie revisó, por ejemplo, para qué está la cuenta `gaspar`.

## 9. Los tres mensajes

**Simón.** «Frená ahí y no borres nada más. Fijate si la carpeta de registros está en la papelera o en alguna copia, y anotá qué borraste y a qué hora. Después cortá las sesiones: con la clave sola, si la web las firma como la nuestra, la que estaba abierta sigue». Se puede afirmar que la clave cambió. No se sabe qué hizo quien entró, y sin registros quizás no se sepa nunca: lo dirían la base y lo que haya guardado la red. Primero se copia lo que queda; se pierde un rato de trabajo. Cambiar la clave rápido estuvo bien. Borrar la evidencia, no.

**Teo.** «Esperá. Primero veamos si la copia se abre y si es de antes del problema. Aunque esté bien, ponerla entera borra lo que hicimos hoy. Recuperemos solo lo que cambió mal». Que la copia exista está probado. Que sirva, no: se mira con la comprobación de SQLite y con los préstamos afectados. Si la entrada fue antes de anoche, puede traer el daño adentro. Se pierde velocidad, y se conserva el trabajo del día.

**Olga.** «No. Que el registro no tenga nada de esas horas quiere decir que no sabemos. Poné: "Entre las 2 y las 6 no podemos decir si se vieron datos"». Se puede afirmar que faltan cuatro horas. Lo mirarías en la red y en los ingresos: si no hay ninguna conexión, y la red sí estaba anotando, es un dato a favor. Se pierde un aviso más tranquilo, y se gana uno que no hay que corregir después.

## Para profundizar

Renglones 1 y 2: se pone un nombre que no llama la atención y espera a la madrugada. 3: si ya corrió, termina. 4 y 5: manda los contactos de los grupos afuera. 6 y 7: pide una orden y hace lo que le contesten. 8: se suma al arranque de la web, para volver después de reiniciar. 9: deja una marca. 10: borra sus rastros de esa hora.

**Rastros.** Cambia la huella de `despliegue/percha.service` y aparece `copias/.limpieza`: lo muestra `huellas.py` con `--comparar`. Los registros quedan sin renglones de las 3, tampoco la señal: `juntar.py --horas` mostraría ese hueco en las cinco fuentes, y en todos los días. De paso borra otros, porque «03:» también aparece en los minutos. Eso llama más la atención que un renglón raro. **Lo que no dejaría:** la salida hacia afuera, porque `red.csv` anota quién se conecta a la web y no a dónde se conecta la computadora. Tampoco la lectura de `contactos.csv`, que no pasa por la web.

**Lo que no se sabe leyéndolo.** Si alguna vez corrió, quién lo dejó y qué orden recibiría en el renglón 6. Ese es el peor: el texto muestra que haría algo, y no qué.
