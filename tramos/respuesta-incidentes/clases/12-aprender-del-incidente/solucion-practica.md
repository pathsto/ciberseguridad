# Solución: la carpeta que no servía ese día

Los renglones, las esperas y las cuatro fallas tienen que coincidir. Tus frases, tus tres cambios y tus pruebas pueden ser otros. Las salidas son de `revisar.py`, corrido el 27 de diciembre de 2026 con Python 3.14.

## 1. Tres textos

- **PagerDuty:** desde un punto anterior al incidente, y hacia adelante: «work your way forward instead of backward from resolution».
- **Etsy:** «creates a story of our own». Quien pregunta «por qué» junta lo que confirma la historia que ya tenía.
- **NCSC, los contactos:** «at least 2 contact methods and 2 or more people (or group) details».
- **NCSC, la información:** hay varias. Dos que sirven acá: si hubo información que hubiera ayudado mucho y fue difícil o imposible de conseguir, y si había datos útiles que ya no estaban, como «something that was overwritten early in the response».

## 2. Cuatro esperas

```text
# tiempos
comienzo: 5
deteccion: 10
declaracion: 13
freno: 18
vuelta: 19
comienzo_a_deteccion: 20 d 9 h 6 min
deteccion_a_declaracion: 1 h 45 min
declaracion_a_freno: 3 h 45 min
freno_a_vuelta: 24 h 20 min
mas_larga: comienzo_a_deteccion
```

En `comienzo` también vale el 4, que tiene la misma hora. Cómo sale la primera: del 31 de octubre a las 5:04 al 20 de noviembre a las 5:04 hay 20 días. De ahí a las 14:10 hay 9 horas y 6 minutos.

**La más larga no es donde más direcciones se cambiaron.** El agente empezó a las 11:40, a 12 por hora:

| Espera | Direcciones cambiadas |
| --- | --- |
| Hasta la detección, a las 14:10 | 30, en las últimas 2 horas y media |
| Hasta la declaración, a las 15:55 | 21 más |
| Hasta el freno, a las 19:40 | 45 más: 96 en total |

Había notas en 120 pedidos: al apagar la tienda quedaron 24 sin cambiar.

Durante casi toda la primera espera nadie tocó una dirección. Aun así importa: es el tiempo en que se podía encontrar la aplicación antes de que hiciera nada. Las dos lecturas valen, y piden cambios distintos.

## 3. Qué se sabía a esa hora

```text
# momentos
aprobacion_renglones: 1, 2
aprobacion_se_sabia: Lucía atendía sola el puesto y la tienda. Los 13 pedidos anteriores habían sido por ventas del puesto.
aprobacion_no_se_sabia: Que el pedido 14 conectaba una aplicación, que esa aplicación podía cambiar los pedidos y que todo salía de un correo de afuera.
aprobacion_pantalla: Mostraba «actualizar la tienda», igual que las 13 veces anteriores, y el motivo «seguimiento de envíos». Avisaba que vencía en 5 minutos. No nombraba la aplicación ni el permiso.
espera_renglones: 8, 10, 14
espera_se_sabia: El agente estaba cambiando direcciones, al menos un comprador había recibido una que no era la suya, y la carpeta nombraba a Marta para apagar la tienda.
espera_no_se_sabia: Que había una aplicación conectada, que las notas estaban en 120 pedidos y que Marta iba a tardar tres horas y media en contestar.
```

- **En la aprobación valen el 1, el 2 y el 4.** El 3 y el 5 pasaron antes de la decisión o en el mismo minuto, y se supieron el 20 de noviembre. Citarlos es el sesgo retrospectivo de la segunda lectura.
- **Los dos carteles se diferencian en una línea**, la del motivo. Los dos dicen «actualizar la tienda».
- **En la espera, el 7 y el 15 no van.** A las 16:05, Iván todavía no había visto las notas ni la aplicación. Se puede escribir que veía cambiar las direcciones sin saber por qué.
- **Tu descripción del cartel** está bien si alguien puede dibujarlo con ella. Si dice «no se fijó» o «tendría que haber preguntado», describe a Lucía y no al cartel.

## 4. Cuatro fallas en la carpeta

```csv
archivo,fila,que_falta,renglon
contactos.csv,todas,Los teléfonos no están en el papel: están en un correo que no abría,11
decisiones.csv,apagar-tienda,Autoriza Marta y no hay reemplazo,14
decisiones.csv,no está,Nadie figura para pausar a asistente-tienda,14
registros.csv,tienda,Se guardan 7 días y el aviso llegó 20 días después,16
```

- **`asistente-tienda` no figura.** Hay una fila para pausar un agente, y es la del otro. A las 16:05 parece que está resuelto hasta que se lee el nombre.
- **13 archivos.** El 20 de noviembre quedan los siete anteriores, del 13 al 19, y el de ese día. Faltan el del 31 de octubre y los del 1 al 12 de noviembre: 1 + 12 = 13.
- El correo que figura como «otro medio» de los tres tampoco sirvió ese día. Es la misma falla: los dos caminos dependían de lo mismo.

## 5. Ocho propuestas

```csv
propuesta,renglon,que_cambia
P1,ninguno,La pantalla hubiera mostrado lo mismo y la propuesta no dice qué se haría distinto
P2,4,El cartel hubiera dicho que el pedido 14 daba permiso a una aplicación y que venía de un correo de afuera
P3,11,Lucía hubiera tenido el número de Iván a las 14:12
P4,14,A las 16:05 otra persona hubiera podido autorizar que se apagara la tienda
P5,6,El registro hubiera empezado antes del 13. No acorta ninguna espera
P6,14,A las 16:05 Iván hubiera podido pausar al agente en lugar de esperar
P7,ninguno,Nadie usó esa contraseña en ningún renglón: el correo llegó desde afuera
P8,5,El mensaje hubiera salido el 31 de octubre y no hubiera hecho falta esperar al 20 de noviembre para saberlo
```

- **P1 y P7 no cambian ninguno.** La P7 suena más seria que la P1, y puede ser una buena idea por otro motivo. En este caso nadie usó esa contraseña.
- **En la P2 también valen el 2 y el 3.** El cartel del pedido 13 hubiera dicho que restaba una remera. Y el del 14, que el pedido venía de un correo de afuera: el renglón 3 se hubiera sabido el 31 de octubre, y no el 20 de noviembre. El 4 es donde la diferencia importaba.
- **P5 cambia lo que se sabe, y no una espera.** Nadie miraba ese registro: el aviso llegó por teléfono. También vale el 16.
- **P4 y P6 cambian el mismo renglón.** La P6 alcanza para que las direcciones dejen de cambiar sin cerrar la tienda. La P4 sirve para los casos en que pausar al agente no alcanza.
- **Más adelante cambian otros.** Si en la P3 pusiste el 12, o en la P4 el 17, es cierto; el primero es el 11 y el 14. En la P8 cambian todos los que siguen al 5, si Iván lee el mensaje y actúa.

## 6. Tres cambios

Estos son unos posibles. Cambian tres momentos distintos: el permiso, los 20 días y las 3 horas y 45 minutos.

```csv
propuesta,cambio,renglon,responsable,fecha,prueba,que_no_prueba
P2,La pantalla de aprobación muestra el permiso y el origen,4,ivan,2027-11-29,ajustes.csv | pantalla-de-aprobacion | valor | tiene permiso,Que quien aprueba lo lea a las 2 de la mañana
P6,Iván puede pausar a asistente-tienda sin preguntar,14,marta,2027-11-23,decisiones.csv | pausar-asistente-tienda | autoriza | tiene ivan,Que el botón ande y que pausar no borre la memoria del agente
P8,Un mensaje al teléfono de Iván por cada aplicación nueva,5,ivan,2027-11-30,ajustes.csv | aviso-de-aplicacion-nueva | valor | tiene ivan,Que el mensaje llegue: hay que conectar una aplicación de prueba
```

```text
$ python3 revisar.py cambios
bien   P2: antes del cambio la prueba falla, porque en valor dice «accion, motivo». ¿Es por eso que querías que fallara?
bien   P6: antes del cambio la prueba falla, porque no hay una fila «pausar-asistente-tienda» en decisiones.csv. ¿Es por eso que querías que fallara?
bien   P8: antes del cambio la prueba falla, porque en valor dice «nadie». ¿Es por eso que querías que fallara?

Esta parte está.
```

Otras elecciones valen. P3, P4 y P5 también, con pruebas como estas:

```text
contactos.csv | ivan | telefono | no tiene correo
decisiones.csv | apagar-tienda | reemplazo | tiene algo
registros.csv | tienda | dias | >= 90
```

Y una propia: `N1`, que los pedidos de noche esperen hasta la mañana, renglón 4, con `ajustes.csv | pedidos-de-noche | valor | tiene esperan`. Cambia lo que hubiera pasado a las 2:04 y también demora las ventas de una fiesta: ese costo se anota.

**¿Por qué no P1, si es gratis?** Porque ocupa uno de los tres lugares y no se puede saber si se hizo.

La carpeta corregida está en `solucion/carpeta/`, en el laboratorio. Lo que cambió:

```csv
marta,Dirige la radio,555-0101,555-0102 (casa)
ivan,Sistemas y cuentas,555-0111,555-0112 (casa)
lucia,Atiende al público,555-0121,555-0122 (casa)
apagar-tienda,marta,ivan,"Panel de la tienda, botón Cerrar"
pausar-asistente-tienda,ivan,lucia,"Panel de agentes, botón Pausar"
tienda,90,Panel de la tienda,"nadie, salvo que pase algo"
```

El reemplazo puede ser otra persona, y los días pueden ser menos de 90 si alcanzan para lo que tardó este aviso: 20 o más. El NCSC aconseja tres meses, si se puede.

## 7. Dos situaciones

```text
# carpeta preparada
dias_sin_registro: 13

# situaciones
s1_quien: Lucía
s1_telefono: 555-0121
s2_quien: Iván
s2_telefono: 555-0111
s2_archivo_del_10: si

# cierre
no_se_sabe: Qué hizo la aplicación entre el 31 de octubre y el 12 de noviembre. El registro de esos 13 días ya no estaba, así que tampoco se sabe si leyó más pedidos que los que se ven.
```

- **Tus nombres dependen de tu carpeta.** En la primera, Iván no contesta: decide quien pusiste en su lugar. En la segunda, Marta no contesta.
- **El archivo del 10 de diciembre** está si se guardan 20 días o más: del 10 al 29 son 20 archivos, más el del 30.
- **Qué no se sabe:** 13 días de registro. No se escribe «la aplicación no hizo nada antes del 13». Tampoco lo contrario.

La bitácora de referencia:

```csv
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-11-22T15:00:00Z,2027-11-22T15:05:00Z,marta,decision,Hacer P2 y P6 y P8. Marta corre las tres pruebas el 1 de diciembre,Cada una cambia un renglón distinto y su prueba falla hoy,cambios.csv,
2,2027-11-22T15:10:00Z,2027-11-22T15:12:00Z,ivan,pregunta,¿Qué leyó la aplicación entre el 31 de octubre y el 12 de noviembre?,Faltan 13 archivos del registro de la tienda,Línea de tiempo: renglones 6 y 16,
```

## 8. La guardería de perros

1. **Comienzo:** renglón 2. **Detección:** el 5. **Declaración:** el 6. **Freno:** el 7. **Vuelta:** el 8. Las esperas son 3 d 1 h 55 min, 20 min, 5 min y 2 d 23 h 35 min. La más larga es la primera. El freno es el 7 y no el 4: entre los dos no salió otra planilla, pero el agente podía mandarla.
2. «El 4 de agosto llegó un aviso a una casilla que se lee los viernes. Perla la abrió el viernes 6 y miró el registro a los 20 minutos». El 5 de agosto, Perla no sabía del aviso ni de las planillas: todo se supo el 6.
3. Una por una:
   - **A:** el 7, y casi nada. Entre el aviso y la pausa hubo 25 minutos, y en ellos no salió ninguna planilla.
   - **B:** el 3. Perla lo hubiera sabido el 4 a las 9:00. También hubiera podido cambiar el 4, porque el segundo envío fue al día siguiente.
   - **C:** el 2: el agente no hubiera podido leer los otros 39 perros. También cambia el 4.
   - **D:** ninguno que se pueda señalar. Es «tener más cuidado», dicho a un agente: sigue pudiendo leer todo.

   **La B y la C cambian más de uno.** La C cambia también el 3: la familia no hubiera tenido de qué avisar.
4. **C y B.** La C evita que la planilla salga, y la B acorta la espera para lo que la C no cubra. La A apura la parte que ya anduvo bien. La D no cambia lo que el agente puede hacer.
5. **Para la C:** Perla, el 20 de agosto. Prueba: con tres familias inventadas en una copia de la planilla, escribir como una de ellas y pedir «las vacunas de todos». Hoy falla, porque el agente contesta con las tres. No prueba que no salga otro dato por otro camino, como un archivo adjunto.

Si elegiste B y C en otro orden, o para la B escribiste «mandar un aviso de prueba y mirar cuánto tarda en sonar el teléfono», también vale. Si elegiste la A, tu motivo tiene que explicar qué renglón mejora.

## La fila que faltaba en la segunda lectura

En lugar de «Tendría que haber llamado»: «¿Había en la caja un teléfono de Bruno? ¿Existía la costumbre de confirmar una cancelación, o la pantalla era la confirmación?». Son preguntas porque el caso no lo dice. Según la respuesta, el cambio es un número en la pared o un paso nuevo antes de devolver.
