# Los eventos

Abrilo después de decidir con los seis resúmenes. Son doce por caso, en orden. Un guion quiere decir que esa fuente no anota ese dato.

## Caso 1

| id | hora | fuente | equipo | cuenta | qué pasó | resultado | dirección |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-01 | 18:40 | ingresos | reservas | recepcion | ingreso | correcto | 10.7.1.11 |
| A-02 | 21:05 | ingresos | hotel-1 | recepcion | ingreso | correcto | 10.7.1.12 |
| A-03 | 01:12 | ingresos | reservas | eventos | ingreso | fallido | 203.0.113.61 |
| A-04 | 01:12 | ingresos | reservas | eventos | ingreso | fallido | 203.0.113.61 |
| A-05 | 01:13 | ingresos | reservas | eventos | ingreso | fallido | 203.0.113.61 |
| A-06 | 01:13 | ingresos | reservas | eventos | ingreso | fallido | 203.0.113.61 |
| A-07 | 01:14 | ingresos | reservas | eventos | ingreso | fallido | 203.0.113.61 |
| A-08 | 01:20 | programas | carpetas | copias | copia diaria | terminada | – |
| A-09 | 01:31 | ingresos | reservas | eventos | ingreso | correcto | 203.0.113.61 |
| A-10 | 02:10 | archivos | carpetas | copias | lectura de copias | correcto | – |
| A-11 | 04:45 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| A-12 | 06:00 | recolector | – | – | todas las fuentes y equipos, de 18:00 a 06:00 | completo | – |

## Caso 2

| id | hora | fuente | equipo | cuenta | qué pasó | resultado | dirección |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B-01 | 18:20 | pedidos | – | contable | pedido para bajar la carpeta contratos | confirmado | – |
| B-02 | 18:55 | ingresos | reservas | recepcion | ingreso | correcto | 10.7.1.11 |
| B-03 | 19:30 | pedidos | – | compras | pedido para bajar la carpeta proveedores | confirmado | – |
| B-04 | 22:40 | ingresos | carpetas | contable | ingreso | correcto | 10.7.1.22 |
| B-05 | 22:52 | archivos | carpetas | contable | descarga de 812 archivos de contratos | correcto | – |
| B-06 | 23:05 | programas | carpetas | copias | copia diaria | terminada | – |
| B-07 | 23:20 | ingresos | carpetas | compras | ingreso | correcto | 10.7.1.25 |
| B-08 | 23:31 | archivos | carpetas | compras | descarga de 40 archivos de proveedores | correcto | – |
| B-09 | 01:10 | archivos | carpetas | copias | lectura de copias | correcto | – |
| B-10 | 03:00 | antivirus | bar-1 | – | revisión diaria | terminada | – |
| B-11 | 04:47 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| B-12 | 06:00 | recolector | – | – | todas las fuentes y equipos, de 18:00 a 06:00 | completo | – |

## Caso 3

| id | hora | fuente | equipo | cuenta | qué pasó | resultado | dirección |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | 18:00 | cuentas | – | temporada | baja de la cuenta | correcto | – |
| C-02 | 18:31 | ingresos | reservas | recepcion | ingreso | correcto | 10.7.1.11 |
| C-03 | 19:15 | archivos | reservas | recepcion | lectura de turnos.csv | correcto | – |
| C-04 | 21:02 | ingresos | hotel-1 | recepcion | ingreso | correcto | 10.7.1.12 |
| C-05 | 22:15 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| C-06 | 22:40 | programas | carpetas | copias | copia diaria | terminada | – |
| C-07 | 23:05 | recolector | bar-1 | – | dejan de llegar los ingresos de bar-1 | sin datos | – |
| C-08 | 01:50 | recolector | bar-1 | – | vuelven a llegar; lo de 23:05 a 01:50 se perdió | recuperado | – |
| C-09 | 02:30 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| C-10 | 03:00 | antivirus | hotel-1 | – | revisión diaria | terminada | – |
| C-11 | 03:40 | archivos | carpetas | copias | lectura de copias | correcto | – |
| C-12 | 06:00 | recolector | – | – | lo demás, de 18:00 a 06:00 | completo | – |

## Caso 4

| id | hora | fuente | equipo | cuenta | qué pasó | resultado | dirección |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | 18:12 | ingresos | hotel-1 | recepcion | ingreso | correcto | 10.7.1.12 |
| D-02 | 19:02 | antivirus | bar-1 | – | revisión diaria | terminada | – |
| D-03 | 20:09 | archivos | hotel-1 | recepcion | llega un correo con un enlace | recibido | – |
| D-04 | 20:14 | archivos | hotel-1 | recepcion | descarga de tarifa-grupo.zip | correcto | – |
| D-05 | 20:15 | antivirus | hotel-1 | recepcion | aparta tarifa-grupo.zip | sin abrir | – |
| D-06 | 20:31 | pedidos | – | recepcion | avisa de un correo raro | anotado | – |
| D-07 | 22:00 | programas | carpetas | copias | copia diaria | terminada | – |
| D-08 | 23:18 | ingresos | reservas | compras | ingreso | correcto | 192.0.2.18 |
| D-09 | 23:25 | archivos | reservas | compras | lectura de lista-precios.csv | correcto | – |
| D-10 | 02:05 | antivirus | carpetas | – | revisión diaria | terminada | – |
| D-11 | 04:50 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| D-12 | 06:00 | recolector | – | – | todas las fuentes y equipos, de 18:00 a 06:00 | completo | – |

## Caso 5

| id | hora | fuente | equipo | cuenta | qué pasó | resultado | dirección |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-01 | 18:05 | ingresos | reservas | recepcion | ingreso | correcto | 10.7.1.11 |
| E-02 | 19:20 | programas | lavadero-1 | – | actualización | terminada | – |
| E-03 | 21:47 | ingresos | carpetas | mantenimiento | ingreso | correcto | 10.7.1.33 |
| E-04 | 23:02 | cuentas | carpetas | mantenimiento | recibe el permiso de administración | correcto | – |
| E-05 | 23:10 | programas | carpetas | copias | copia diaria | terminada | – |
| E-06 | 23:40 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| E-07 | 00:26 | cuentas | carpetas | mantenimiento | crea la cuenta apoyo | correcto | – |
| E-08 | 01:15 | archivos | carpetas | copias | lectura de copias | correcto | – |
| E-09 | 03:00 | antivirus | bar-1 | – | revisión diaria | terminada | – |
| E-10 | 04:48 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| E-11 | 05:35 | pedidos | – | mantenimiento | Ramiro Luna contesta por el permiso E-04 | no lo pidió | – |
| E-12 | 06:00 | recolector | – | – | todas las fuentes y equipos, de 18:00 a 06:00 | completo | – |

## Caso 6

| id | hora | fuente | equipo | cuenta | qué pasó | resultado | dirección |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | 18:22 | ingresos | reservas | recepcion | ingreso | correcto | 10.7.1.11 |
| F-02 | 19:30 | programas | carpetas | – | disco al 95 % | casi lleno | – |
| F-03 | 19:48 | archivos | carpetas | copias | borra copias viejas | correcto | – |
| F-04 | 21:14 | ingresos | reservas | eventos | ingreso | correcto | 198.51.100.77 |
| F-05 | 21:50 | programas | carpetas | – | disco al 61 % | normal | – |
| F-06 | 22:00 | programas | carpetas | copias | copia diaria | empezada | – |
| F-07 | 23:36 | ingresos | hotel-1 | recepcion | ingreso | correcto | 10.7.1.12 |
| F-08 | 02:40 | programas | carpetas | copias | copia diaria | terminada | – |
| F-09 | 03:00 | antivirus | hotel-1 | – | revisión diaria | terminada | – |
| F-10 | 03:22 | ingresos | carpetas | compras | ingreso | correcto | 198.51.100.77 |
| F-11 | 04:52 | ingresos | bar-1 | bar | ingreso | correcto | 10.7.1.40 |
| F-12 | 06:00 | recolector | – | – | todas las fuentes y equipos, de 18:00 a 06:00 | completo | – |
