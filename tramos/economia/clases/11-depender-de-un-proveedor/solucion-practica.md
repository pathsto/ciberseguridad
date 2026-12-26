# Una resolución de referencia

Los números y los tachados tienen que coincidir. Tus palabras y tus decisiones pueden ser otras.

## 1. Lo que dice la guía

1. Que otros proveedores no ofrezcan un servicio equivalente; que la forma en que está armado dependa de hacer las cosas de cierta manera; que falten en la organización los conocimientos para armarlo de otra.
2. Lo que puede valer la pena: *serverless*, porque el proveedor se ocupa de tareas como instalar correcciones, o un modelo complejo ya hecho, porque ahorra armarlo y entrenarlo. Con uno alcanza. Conviene evitar un depósito de archivos poco conocido, elegido por una función cómoda, si no usa estándares comunes: es difícil de mover y no da mucho más que otros.
3. Vuelven a estimar lo que costaría cambiar, rearmando o probando partes importantes en otro proveedor.
4. El costo y el tiempo de salir.

## 2. El mapa

| Servicio | Proveedor | Para qué | Formato | Plazo para irse | Se apoya en |
| --- | --- | --- | --- | --- | --- |
| Dominio | P | Que encuentren a la escuela | No hay datos: un código de traslado | Hasta 10 días | nadie más |
| Correo | Q | Mensajes y códigos para entrar | MBOX | 30 días | dominio |
| Cuenta única | Q | Entrar a varios programas | CSV, sin contraseñas | 30 días | correo |
| Archivos | T | Partituras y grabaciones | El original | 30 días | nadie más |
| Página web | S | Mostrar la escuela | Un PDF por página | En el día | dominio y T |
| Inscripciones | R | Quién estudia qué y cuánto paga | JSON | 60 días | cuenta única y T |
| Cobros | U | Cobrar las cuotas | CSV | 90 días | inscripciones |
| Copias | V | Recuperar los archivos | Solo lo abre V | 30 días | T |

Son 8 flechas: correo, 1; cuenta única, 1; página, 2; inscripciones, 2; cobros, 1; copias, 1. Si a las copias les pusiste dos, a Archivos y a T, son 9 y los tachados dan igual: las dos van al mismo proveedor.

## 3. Tachar uno por vez

| Proveedor | Se cortan | Cuántos |
| --- | --- | --- |
| P | dominio, correo, cuenta única, página web, inscripciones, cobros | **6** |
| T | archivos, página web, inscripciones, cobros, copias | 5 |
| Q | correo, cuenta única, inscripciones, cobros | 4 |
| R | inscripciones, cobros | 2 |
| S | página web | 1 |
| U | cobros | 1 |
| V | copias | 1 |

2. P, el del dominio. Solo quedan los archivos y sus copias.
3. La cuenta única, las inscripciones y los cobros. Sin dominio no llega el correo, sin correo no llega el código, sin código no se entra a Inscripciones, y sin la lista no se cobra.
4. También en T. El original y la copia están en el mismo lugar, aunque se paguen a dos proveedores. Si T pierde todo, se pueden perder los dos.
5. Por ejemplo: «Si T pierde los archivos, los recuperamos con V». La copia diaria existe, pero no protege de eso.

Una elección posible:

| Dependencia | Qué me da | Si falla una semana | Qué tan difícil es irse | Decisión | Qué me haría revisarla |
| --- | --- | --- | --- | --- | --- |
| Correo → dominio | Una dirección propia, que sigue siendo la misma si cambio de proveedor de correo | Se cortan 6 servicios | Fácil: un código y hasta 10 días | Aceptar, y anotar quién lo renueva y cuándo vence | Que P suba el precio o demore un traslado |
| Copias → T | Una copia diaria | No hay copias. Si T pierde todo, tampoco original | Medio: el formato es de V, pero los archivos los tengo y puedo copiarlos de nuevo | Cambiar: una copia fuera de T | Que V pase a guardar en otro lado |
| Página web → S | Una página sin mantenerla yo | La gente no la ve | Difícil: un PDF no se puede volver a editar como página | Aceptar, y guardar aparte los textos y las fotos | Que haya que rehacerla o suba el precio |

Otras decisiones valen si cada fila dice qué perderías y qué te haría revisarla. Si aceptaste la de las copias, tu fila tiene que admitir que una pérdida en T puede llevarse también la copia.

## 4. El aumento

| Mes | Quedarse | Irse | Quedarse menos irse |
| --- | --- | --- | --- |
| 1 | 700 | 4150 | −3450 |
| 12 | 8400 | 10 200 | −1800 |
| 23 | 16 100 | 16 250 | −150 |
| 24 | 16 800 | 16 800 | 0 |
| 25 | 17 500 | 17 350 | 150 |
| 36 | 25 200 | 23 400 | 1800 |

1. Empatan en el **mes 24** y conviene irse **desde el 25**. Con la división: 700 menos 550 son 150 por mes, y 3600 entre 150 da 24.
2. Los 500 ya no se ofrecen. Quedarse va a costar 700, así que irse ahorra 150 por mes, y los 3600 se recuperan en 24 meses.
3. No. Los 1200 se pagaron y no vuelven, elija lo que elija.
4. A 12 meses conviene quedarse: cuesta 1800 menos. A 36 conviene irse: cuesta 1800 menos.
5. **650.** Repartidos en 36 meses, los 3600 son 100 por mes: 550 más 100. Comprobación: 650 × 36 = 23 400, igual que irse. Por menos de eso, conviene quedarse. Para usarlo en una negociación, hay que poder irse de verdad.
6. Quedarse. Irse pasa a costar 6100, y 6100 entre 150 da 40,7: conviene recién desde el mes 41. A 36 meses, irse suma 25 900 contra 25 200.

Una frase posible: «Conviene irse si la escuela va a usar el servicio más de 24 meses y pasarse cuesta 3600». El número que menos se conoce es el de pasar los datos, 2500: es una estimación, y para eso está la segunda mitad.

## 5. Ensayar la salida

Estas salidas son de correr el laboratorio en macOS, con Python 3.

1. `numero`, `persona`, `taller`, `alta`, `cuota`, `correo` y `estado`.
2. Los nombres del encabezado salen de la primera inscripción. Si a otra le faltara un dato, su lugar quedaría vacío.
3. **201 renglones:** 200 inscripciones y el encabezado.

   ```text
   Listo: salida.csv
        201 salida.csv
   numero,persona,taller,alta,cuota,correo,estado
   0001,P-112,Guitarra,2023-03-01,110,p112@example.org,activa
   0002,P-102,Violín,2023-03-04,130,p102@example.org,activa
   0003,P-177,Violín,2023-03-14,65,p177@example.org,activa
   ```

   En Linux, `wc` escribe el número sin espacios adelante.

4. El taller va entre comillas, porque tiene una coma adentro: `"Canto, nivel inicial"`. Sin comillas, «nivel inicial» parecería otro dato y todo lo que sigue se correría un lugar.
5. Coinciden entre sí y con la pantalla, que dice 200 inscripciones y cuotas por 19945:

   ```text
   exportacion.json: 200 registros, cuotas por 19945
   salida.csv: 200 registros, cuotas por 19945
   Coinciden
   ```

## 6. Qué ve cada control

Con la salida sin tocar:

```text
bien   salida.csv tiene los 200 registros de la exportación, campo por campo
       Esto no mira qué le falta a la exportación: eso sale de la pantalla.
```

| | `volver.py` | `check.sh` |
| --- | --- | --- |
| Falta un registro | lo ve | lo ve |
| Dos cuotas cambiadas entre sí | **no lo ve** | lo ve |

Copia 1:

```text
exportacion.json: 200 registros, cuotas por 19945
prueba.csv: 199 registros, cuotas por 19835
NO coinciden
FALLA  0001: no está
```

Copia 2:

```text
exportacion.json: 200 registros, cuotas por 19945
prueba.csv: 200 registros, cuotas por 19945
Coinciden
FALLA  0001: cuota era «110» y quedó «130»
FALLA  0002: cuota era «130» y quedó «110»
```

1. 110 + 130 es lo mismo que 130 + 110. La cantidad tampoco cambia. La suma mira el total, no a quién le toca cada cuota.
2. Un dato que R no puso en la exportación. Los dos programas comparan con ese archivo: si ahí no está, para ellos no falta nada.

## 7. Lo que no vino

`grep` muestra este renglón:

```text
    {"numero": "0041", "persona": "P-306", "taller": "Canto, nivel inicial", "alta": "2023-11-24", "cuota": 90, "correo": "p306@example.org", "estado": "pausada"},
```

| En la pantalla | En la exportación |
| --- | --- |
| Inscripción | `numero` |
| Persona | `persona` |
| Taller | `taller` |
| Empezó | `alta` |
| Cuota por mes | `cuota` |
| Cuota trimestral | No está. Se calcula: `cuota` × 3 |
| Contacto | `correo` |
| Situación | `estado` |
| **Aviso** | **No está y no se puede calcular** |

2. El **aviso**. Ahí dice quién pidió que no le escriban. Sin ese dato, la escuela pasa los correos al programa nuevo y les vuelve a escribir a personas que ya habían dicho que no. La cuota trimestral también falta, pero no se pierde nada.
3. **17.** Lo dice el segundo renglón de la pantalla. La exportación no lo puede decir.
4. Pedirle a R los avisos por escrito, con el número de inscripción. Si no los da, copiarlos de la pantalla antes de cerrar la cuenta. Se comprueba que sean 17, con 17 números distintos que existan en `salida.csv`, y se relee cada uno contra la pantalla. Hasta tenerlos, no se mandan mensajes desde el programa nuevo.
5. 17 × 3 son 51 minutos: 21,25. Irse pasa a costar 3621,25, y dividido 150 da 24,1. Sigue conviniendo **desde el mes 25**. Este dato casi no cuesta dinero. Lo caro es no haberse dado cuenta.

El ensayo muestra que los siete datos salen y se leen en otro formato. No muestra que W los reciba bien, ni que pasar todo cueste 2500.

## 8. El cineclub

| Si la sala… | Con contrato | Mes a mes |
| --- | --- | --- |
| se termina en el mes 18 | 150 × 36 = 5400 | 200 × 18 = 3600 |
| sigue hasta el mes 36 | 5400 | 200 × 36 = 7200 |

El contrato cuesta 5400 en los dos casos. Mes a mes, 5400 se alcanzan en 27 meses: **el contrato conviene si el programa se usa más de 27**.

Una respuesta posible: «Es cierto que los datos salen: lo probamos. Pero eso muestra que no nos ata la parte técnica. El contrato sí nos ata: si la sala se termina, pagamos 18 meses sin usar nada, 1800 más que yendo mes a mes. Si la sala sigue, ahorramos 1800. No firmaría hoy por 36 meses. Le pediría poder irnos sin pagar en el mes 18 si no nos prestan la sala. Con esa condición, firmo».

Firmar tal como está también se puede defender, si escribiste que creés más probable que la sala siga y que el cineclub puede perder 1800 si no sigue. Como se gana y se pierde lo mismo, en promedio conviene firmar si la probabilidad de seguir es mayor que 50 %. No se sostienen dos respuestas: «nada nos ata», y firmar porque son 50 menos por mes, sin decir que se pierden 1800 si la sala se termina.
