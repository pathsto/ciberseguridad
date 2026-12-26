# Solución: elegir qué defender primero

Hay más de un plan bueno. Compará tres cosas: si cada defensa responde a un escenario, si lo que quedó afuera tiene quién lo acepta y hasta cuándo, y si podés decir qué dato te haría cambiar.

Las salidas son de los programas del laboratorio con estos mismos archivos, y las compara la prueba automática del repositorio. La copia es la del número 27.

## 1. Las dos guías

1. Las cuatro preguntas son en qué estamos trabajando, qué puede salir mal, qué vamos a hacer al respecto y si alcanzó. La primera ya la contestaste en la etapa 1, con el inventario y el diagrama.
2. Reducir, eliminar, transferir y aceptar. Transferir no baja por sí solo la probabilidad ni el daño: la guía pide anotar quién queda a cargo de lo que falta.
3. Si se pueden probar las medidas elegidas, y si se puede medir que funcionaron.
4. El perfil actual dice qué resultados consigue hoy la organización y en qué medida. El objetivo, cuáles eligió y en qué orden.
5. Comparar los dos perfiles, ver qué falta y armar un plan de acción con prioridades. Tu tabla de accesos es una parte del perfil actual.

## 3. Los escenarios

Son diez, para que puedas comparar. Con seis alcanza.

```csv
id,condicion,causa,que_pasa,a_quien,evidencia,veces_min,veces_max,horas_min,horas_max,supuesto,nivel
E1,texto-ajeno,El agente cancela la reserva que le digan y no mira de qué grupo es el mensaje,El mensaje de un grupo hace cancelar la reserva de otro,Al grupo que se queda sin vestuario,accesos.csv: el agente cancela la reserva de cualquier grupo,"0,5",6,1,10,Que a lo sumo 6 mensajes por año traen un número de préstamo ajeno; nadie los contó,alto
E2,error,La copia se hace con la web abierta y toma un solo archivo,Se rompe el disco y la copia no trae lo último que se cargó,A los grupos con reservas de esos días,copias/copiar.py: copia base.db y nada más,"0,1","0,5",10,30,Que el disco dure como hasta ahora: una rotura en cinco años,alto
E3,proveedor,El agente depende de una empresa externa,El proveedor no contesta y los mensajes quedan sin leer,A Nadia; y al grupo que espera respuesta,ficha.md: Los sistemas,2,6,1,6,Que el año que viene falle parecido a este,medio
E4,personas,La web no mira de quién es un préstamo y la carpeta compartida se abre con cualquier cuenta,Un grupo ve el correo y el teléfono de otro,A las seis personas de contacto,pruebas.txt: hugo /prestamos/1 y hugo /archivos/contactos.csv,2,10,2,5,Que pasa a lo sumo 10 veces por año; hay dos preguntas y ningún registro,alto
E5,personas,El secreto que firma las sesiones está en una nota de la carpeta compartida,Alguien arma la sesión de otra cuenta y entra sin su clave,A todas las personas con cuenta,archivos/como-arrancar.txt: punto 2,0,1,8,30,Que alguien usa ese secreto a lo sumo una vez por año; no se sabe quién leyó la nota,alto
E6,-,Aceptar un pedido no pide ser de Préstamos,Un grupo acepta su propio pedido y Depósito prepara algo que Nadia no revisó,A Nadia y a Teo,accesos.csv: hugo acepta el pedido 9,1,6,1,3,Que a lo sumo 6 veces por año un grupo acepta su propio pedido; nadie los contó,medio
E7,-,La búsqueda pega lo que se escribe adentro de la consulta a la base,Un apóstrofo la rompe; un texto armado para eso podría leer otras tablas,A Teo casi siempre; a todas las cuentas en el peor caso,web/rutas.py: ver_prendas,12,24,"0,2","0,5",Que nadie lo use a propósito; si pasa el daño no se mide en horas,alto
E8,-,La nota de un pedido se muestra como parte de la página,Lo que escribió un grupo se ejecuta en el navegador de Nadia y usa sus permisos,A Nadia y a los demás grupos,web/paginas.py: pedidos muestra la nota sin cambiarla,0,1,4,20,Que nadie escribe código en una nota más de una vez por año,alto
E9,personas,Las copias quedan con permiso de lectura para cualquier cuenta de la computadora y traen las claves tal cual,Quien usa esa computadora se lleva los contactos y las claves,A todas las personas con cuenta,copias/copiar.py: chmod,0,"0,5",8,30,Que en la computadora de la sede entra solo Simón; falta preguntarle cuántas cuentas tiene,alto
E10,personas,Hay una cuenta con rol de Préstamos que no figura en la ficha,Alguien que ya no está entra y ve los préstamos de todos,A los seis grupos,pruebas.txt: gaspar /archivos,0,1,2,8,Que la cuenta sea de alguien que se fue; todavía no se preguntó,alto
```

**Mirá tres decisiones.** E7 es una molestia de minutos, y aun así es alto: lo decide el peor caso, que cruza la línea B. E3 puede llevar más horas por año que E5, y es medio: ese trabajo lo absorbe Nadia y no cruza ninguna línea. En E10, «alguien que ya no está» es el supuesto, no un hecho: por eso figura en su columna.

## 4. Los rangos

```sh
python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2
```

```text
Horas de trabajo por año, según tus rangos:
 1. E1    de 0,5 a 60
 2. E4    de 4 a 50
 3. E3    de 2 a 36
 4. E5    de 0 a 30
 5. E8    de 0 a 20
 6. E6    de 1 a 18
 7. E2    de 1 a 15
 8. E9    de 0 a 15
 9. E7    de 2,4 a 12
10. E10   de 0 a 8
```

**Lo que muestra:** el orden por el extremo de arriba. **Lo que no:** que E1 vaya a costar más que E4. Sus rangos se superponen casi enteros. Tampoco muestra el daño a quien ve circular su teléfono.

## 5. La norma

Con Uruguay, el país de la solución de la etapa 1. Consultado el 26 de diciembre de 2026:

- [Ley 18.331](https://www.impo.com.uy/bases/leyes/18331-2008), artículo 10. Pide medidas para la seguridad y la confidencialidad de los datos personales, y nombra la adulteración, la pérdida y la consulta no autorizada.
- [Decreto 64/020](https://www.impo.com.uy/bases/decretos/64-2020), artículos 3 y 4. Si se constata un incidente con datos personales, hay que empezar a reducir su efecto en las primeras 24 horas. Una vulneración que incida en la protección de datos se comunica a la autoridad de control en un máximo de 72 horas desde que se la conoce. También se avisa a las personas afectadas de manera significativa.

**Qué cambia.** Por el extremo de arriba de las horas, E3 va antes que E5, E2 y E9. Pero E5 y E9 dejan datos personales al alcance de quien no debe, y E2 los pierde. El artículo 10 pide medidas para las dos cosas. Por eso los tres suben y E3 baja. Es una lectura propia, hecha para el ejercicio: no reemplaza a la de una persona que ejerce el derecho ahí.

## 6. El plan

```csv
medida,grupo,horas,responde,prueba
limites-agente,agente,12,E1,Con el mensaje 1 el agente pide cancelar la reserva 8 que es de otro grupo; hoy queda cancelada
prestamo-del-grupo,cuentas y permisos,4,E4,Hugo abre /prestamos/1 que es de otro grupo; hoy contesta 200 con el contacto de Vera
carpeta-del-equipo,cuentas y permisos,3,E4,Hugo abre /archivos/contactos.csv; hoy contesta 200
secreto-nuevo,secretos y cifrado,5,E5,Lola firma una sesión de Olga con el secreto de la nota y abre /informe; hoy contesta 200
copia-completa,base y copias,5,E2,Con la web abierta Lola carga un pedido y Simón hace la copia; hoy la copia no trae ese pedido
copia-privada,base y copias,2,E9,Simón hace una copia y otra cuenta de la computadora la abre; hoy la puede leer
busqueda-segura,aplicación web,4,E7,Nadia busca d'Artagnan; hoy contesta 500 y no encuentra la capa
texto-escapado,aplicación web,2,E8,Lola carga un pedido con <b>hola</b> en la nota; hoy Nadia la ve en negrita y no como Lola la escribió
aceptar-prestamos,cuentas y permisos,2,E6,Hugo manda aceptar el pedido 9; hoy queda aceptado
```

Son 39 horas: ocho defensas de cuatro grupos y los límites del agente. No usa la red.

```csv
escenario,decision,quien,hasta,por_que
E1,hacer,-,-,Cruza la línea A y es el de mayor rango
E2,hacer,-,-,Cruza la línea A; las copias son lo único que permite volver
E3,aceptar,Olga,31 de marzo de 2027 o la cuarta falla del año,Nadia puede leer los mensajes a mano y no cruza ninguna línea
E4,hacer,-,-,Cruza la línea B y ya hubo dos preguntas
E5,hacer,-,-,Cruza la línea B; el secreto ya se vio y hay que cambiarlo
E6,hacer,-,-,Es medio y cuesta 2 horas que quedaban
E7,hacer,-,-,El peor caso cruza la línea B y además molesta todos los meses
E8,hacer,-,-,Cruza la línea B con los permisos de Nadia
E9,hacer,Olga,31 de marzo de 2027,Cierra quién lee las copias; hasta esa fecha Olga acepta que las claves sigan escritas tal cual
E10,postergar,Olga,15 de enero de 2027,Primero hay que preguntarle a Olga de quién es la cuenta; darla de baja a ciegas puede cortar algo
```

**Por qué E10, que es alto, espera.** Preguntar no gasta horas del plan y hay que hacerlo antes. Si Olga contesta que la cuenta no corresponde, `revisar-cuentas` cuesta 3 horas y queda una: salen `texto-escapado` o `aceptar-prestamos`, y se vuelve a decidir. Dejarlo sin fecha sí sería una falla.

**Lo que queda afuera:** `claves-con-hash`, `pedidos-propios`, `reglas-de-red` y `revisar-cuentas`. De E9 se corrige solo una parte. Las claves siguen a la vista para quien abra `base.db`, y eso también lo acepta Olga.

```md
# Qué defender primero

## 1. Si no se hace nada

Siguen siendo posibles los diez escenarios. Según mis rangos, el que más horas puede llevar es E1, hasta 60 por año. Los contactos de los seis grupos quedan a la vista de cualquier cuenta, y si el disco se rompe no sé cuánto vuelve. Lo que se ahorra son 39 horas de trabajo, una sola vez, y el riesgo de cortar una tarea con un cambio. No sumo los diez rangos: son estimaciones, y varios escenarios pueden venir de un mismo hecho.

## 2. Un supuesto cambiado

E3 supone que el proveedor va a fallar entre 2 y 6 veces por año. Si fallara entre 6 y 12, pasaría de 2 a 36 horas a 6 a 72: del tercer puesto al primero. Cruzaría la línea C, sería alto y ya no alcanzaría con aceptarlo. Haría falta la medida de la parte 4 en lugar de aceptar-prestamos.

## 3. La norma

Uruguay. Ley 18.331, artículo 10: https://www.impo.com.uy/bases/leyes/18331-2008. Decreto 64/020, artículos 3 y 4: https://www.impo.com.uy/bases/decretos/64-2020. Consultados el 26 de diciembre de 2026. Piden medidas contra la pérdida y la consulta no autorizada de datos personales, y avisar una vulneración en 72 horas como máximo. Por eso E5, E2 y E9 van antes que E3, aunque E3 pueda llevar más horas. Es mi lectura: no reemplaza a la de una persona que ejerza el derecho ahí.

## 4. Medidas que sumé

Ninguna en este plan. Si cambia el supuesto de la parte 2: guardia-de-mensajes, 3 horas. Es escribir cómo se leen los mensajes sin el agente, quién reemplaza a Nadia y probarlo una tarde. Se parece a revisar-cuentas, que también es hablar y anotar.
```

## 7. Un supuesto cambiado

```sh
python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2 --cambiar E3 veces 6 12
```

```text
Horas de trabajo por año, según tus rangos:
 1. E1    de 0,5 a 60
 2. E4    de 4 a 50
 3. E3    de 2 a 36
 4. E5    de 0 a 30
 5. E8    de 0 a 20
 6. E6    de 1 a 18
 7. E2    de 1 a 15
 8. E9    de 0 a 15
 9. E7    de 2,4 a 12
10. E10   de 0 a 8

Si en E3 las veces fueran de 6 a 12:
 1. E3    de 6 a 72
 2. E1    de 0,5 a 60
 3. E4    de 4 a 50
 4. E5    de 0 a 30
 5. E8    de 0 a 20
 6. E6    de 1 a 18
 7. E2    de 1 a 15
 8. E9    de 0 a 15
 9. E7    de 2,4 a 12
10. E10   de 0 a 8

E3 pasa del puesto 3 al 1.
```

El plan nuevo saca `aceptar-prestamos`, de 2 horas, y suma `guardia-de-mensajes`, de 3: quedan 40 justas. E6 pasa a postergado. Hay siete defensas de cuatro grupos, porque la guardia no es de ninguno de los cinco.

El verificador, con los archivos del primer plan:

```text
Tu plan: 39 de 40 horas, 8 defensas de 4 grupos y los límites del agente.
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

## Otros planes que también entran

Con los costos de la ficha hay 589 combinaciones de seis defensas o más, de cuatro grupos, que entran junto con los límites del agente. En 418 no está la red. Lo cuenta la prueba automática. Que entren en las horas no quiere decir que todas sean buenas: hay que mirar qué escenario deja sin respuesta cada una. Dos que se pueden defender:

| Plan | Horas | Qué gana | Qué tiene que aceptar Olga |
| --- | --- | --- | --- |
| Límites, `prestamo-del-grupo`, `carpeta-del-equipo`, `revisar-cuentas`, `texto-escapado`, `copia-completa`, `copia-privada` y `claves-con-hash` | 39 | Las claves dejan de estar a la vista en la base y en las copias nuevas | El secreto de las sesiones ya se vio y sigue sirviendo. La búsqueda y quién acepta un pedido quedan como están |
| Límites, `prestamo-del-grupo`, `aceptar-prestamos`, `carpeta-del-equipo`, `texto-escapado`, `copia-completa`, `copia-privada` y `reglas-de-red` | 40 | La computadora de la sede deja de aceptar cualquier conexión | El secreto, la búsqueda y las claves a la vista. No queda margen, y la red pide una máquina virtual |

## 8. Tres mensajes de un viernes

Con los números del plan de referencia. Con los tuyos cambian las cuentas, no el razonamiento.

**Simón: no alcanza con su palabra.** Quien acepta es Olga, y Simón puede explicarle el costo. Tampoco va sin fecha. **Respuesta:** «Anoto lo que decís de las claves y se lo llevo a Olga con el costo y una fecha para volver a mirarlo. Hasta que ella conteste, la fila queda sin decidir». **Cambiaría si** Olga le hubiera dejado por escrito esa decisión a él.

**Pilar: el dato nuevo mueve un supuesto.** El rango de E4 iba de 2 a 10 veces por año, con dos casos conocidos en un año entero. Ahora hay dos en un mes. Si siguiera a ese ritmo serían 24 por año: con hasta 5 horas cada vez, 120. No se sabe si va a seguir, y el extremo de arriba ya no puede ser 10. E4 pasa del segundo puesto al primero. En el plan de referencia ya estaba adentro, así que cambia el orden: `prestamo-del-grupo` y `carpeta-del-equipo` se hacen antes que lo demás. **Respuesta:** «Pasa a ser lo primero que hago. Anotá la fecha, quién preguntó y qué dato tenía el otro grupo, y avisale hoy a Olga: puede haber una obligación de avisar, con plazo». **Cambiaría si** los grupos se hubieran pasado el teléfono entre ellos para una función compartida: entonces no salió de los sistemas.

**Olga: ocho horas menos.** Quedan 32. No se achica cada medida un poco: se saca alguna entera y se dice qué queda abierto. Las medidas que responden a E2, E4, E5, E7, E8 y E9 suman 25 horas y, sin contar los límites del agente, hay 20. **Algún escenario alto queda abierto con cualquier plan**, y eso es lo que hay que contarle. Una salida es sacar `copia-completa` y `busqueda-segura`: quedan 30 horas, seis defensas y cuatro grupos. E2 y E7 pasan a postergados, con el nombre de Olga y una fecha cercana. **Respuesta:** «Entra, pero la copia sigue sin traer lo último y la búsqueda queda como está. ¿Lo aceptás hasta fin de enero, o conseguimos tres horas más para la copia?». Otra salida deja afuera E4 y salva la copia; después del mensaje de Pilar es más difícil de defender. **Cambiaría si** alguien consiguiera otro disco para las copias o si el de la sede empezara a fallar: E2 pasaría primero.
