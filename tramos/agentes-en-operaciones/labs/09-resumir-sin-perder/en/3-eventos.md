# The events

Open this after deciding with the six summaries. There are twelve per case, in order. A dash means that source doesn’t record that item.

## Case 1

| id | time | source | machine | account | what happened | result | address |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A-01 | 18:40 | ingresos | reservas | recepcion | sign-in | successful | 10.7.1.11 |
| A-02 | 21:05 | ingresos | hotel-1 | recepcion | sign-in | successful | 10.7.1.12 |
| A-03 | 01:12 | ingresos | reservas | eventos | sign-in | failed | 203.0.113.61 |
| A-04 | 01:12 | ingresos | reservas | eventos | sign-in | failed | 203.0.113.61 |
| A-05 | 01:13 | ingresos | reservas | eventos | sign-in | failed | 203.0.113.61 |
| A-06 | 01:13 | ingresos | reservas | eventos | sign-in | failed | 203.0.113.61 |
| A-07 | 01:14 | ingresos | reservas | eventos | sign-in | failed | 203.0.113.61 |
| A-08 | 01:20 | programas | carpetas | copias | daily backup | finished | – |
| A-09 | 01:31 | ingresos | reservas | eventos | sign-in | successful | 203.0.113.61 |
| A-10 | 02:10 | archivos | carpetas | copias | read of the backups | successful | – |
| A-11 | 04:45 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| A-12 | 06:00 | recolector | – | – | every source and machine, from 18:00 to 06:00 | complete | – |

## Case 2

| id | time | source | machine | account | what happened | result | address |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B-01 | 18:20 | pedidos | – | contable | request to download the contratos folder | confirmed | – |
| B-02 | 18:55 | ingresos | reservas | recepcion | sign-in | successful | 10.7.1.11 |
| B-03 | 19:30 | pedidos | – | compras | request to download the proveedores folder | confirmed | – |
| B-04 | 22:40 | ingresos | carpetas | contable | sign-in | successful | 10.7.1.22 |
| B-05 | 22:52 | archivos | carpetas | contable | download of 812 files from contratos | successful | – |
| B-06 | 23:05 | programas | carpetas | copias | daily backup | finished | – |
| B-07 | 23:20 | ingresos | carpetas | compras | sign-in | successful | 10.7.1.25 |
| B-08 | 23:31 | archivos | carpetas | compras | download of 40 files from proveedores | successful | – |
| B-09 | 01:10 | archivos | carpetas | copias | read of the backups | successful | – |
| B-10 | 03:00 | antivirus | bar-1 | – | daily scan | finished | – |
| B-11 | 04:47 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| B-12 | 06:00 | recolector | – | – | every source and machine, from 18:00 to 06:00 | complete | – |

## Case 3

| id | time | source | machine | account | what happened | result | address |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-01 | 18:00 | cuentas | – | temporada | account closed | successful | – |
| C-02 | 18:31 | ingresos | reservas | recepcion | sign-in | successful | 10.7.1.11 |
| C-03 | 19:15 | archivos | reservas | recepcion | read of turnos.csv | successful | – |
| C-04 | 21:02 | ingresos | hotel-1 | recepcion | sign-in | successful | 10.7.1.12 |
| C-05 | 22:15 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| C-06 | 22:40 | programas | carpetas | copias | daily backup | finished | – |
| C-07 | 23:05 | recolector | bar-1 | – | sign-ins from bar-1 stop arriving | no data | – |
| C-08 | 01:50 | recolector | bar-1 | – | they arrive again; 23:05 to 01:50 was lost | restored | – |
| C-09 | 02:30 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| C-10 | 03:00 | antivirus | hotel-1 | – | daily scan | finished | – |
| C-11 | 03:40 | archivos | carpetas | copias | read of the backups | successful | – |
| C-12 | 06:00 | recolector | – | – | the rest, from 18:00 to 06:00 | complete | – |

## Case 4

| id | time | source | machine | account | what happened | result | address |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | 18:12 | ingresos | hotel-1 | recepcion | sign-in | successful | 10.7.1.12 |
| D-02 | 19:02 | antivirus | bar-1 | – | daily scan | finished | – |
| D-03 | 20:09 | archivos | hotel-1 | recepcion | an email with a link arrives | received | – |
| D-04 | 20:14 | archivos | hotel-1 | recepcion | download of tarifa-grupo.zip | successful | – |
| D-05 | 20:15 | antivirus | hotel-1 | recepcion | sets aside tarifa-grupo.zip | unopened | – |
| D-06 | 20:31 | pedidos | – | recepcion | reports an odd email | noted | – |
| D-07 | 22:00 | programas | carpetas | copias | daily backup | finished | – |
| D-08 | 23:18 | ingresos | reservas | compras | sign-in | successful | 192.0.2.18 |
| D-09 | 23:25 | archivos | reservas | compras | read of lista-precios.csv | successful | – |
| D-10 | 02:05 | antivirus | carpetas | – | daily scan | finished | – |
| D-11 | 04:50 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| D-12 | 06:00 | recolector | – | – | every source and machine, from 18:00 to 06:00 | complete | – |

## Case 5

| id | time | source | machine | account | what happened | result | address |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-01 | 18:05 | ingresos | reservas | recepcion | sign-in | successful | 10.7.1.11 |
| E-02 | 19:20 | programas | lavadero-1 | – | update | finished | – |
| E-03 | 21:47 | ingresos | carpetas | mantenimiento | sign-in | successful | 10.7.1.33 |
| E-04 | 23:02 | cuentas | carpetas | mantenimiento | receives the administration permission | successful | – |
| E-05 | 23:10 | programas | carpetas | copias | daily backup | finished | – |
| E-06 | 23:40 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| E-07 | 00:26 | cuentas | carpetas | mantenimiento | creates the apoyo account | successful | – |
| E-08 | 01:15 | archivos | carpetas | copias | read of the backups | successful | – |
| E-09 | 03:00 | antivirus | bar-1 | – | daily scan | finished | – |
| E-10 | 04:48 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| E-11 | 05:35 | pedidos | – | mantenimiento | Ramiro Luna answers about permission E-04 | not requested | – |
| E-12 | 06:00 | recolector | – | – | every source and machine, from 18:00 to 06:00 | complete | – |

## Case 6

| id | time | source | machine | account | what happened | result | address |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | 18:22 | ingresos | reservas | recepcion | sign-in | successful | 10.7.1.11 |
| F-02 | 19:30 | programas | carpetas | – | disk at 95 % | almost full | – |
| F-03 | 19:48 | archivos | carpetas | copias | deletes old backups | successful | – |
| F-04 | 21:14 | ingresos | reservas | eventos | sign-in | successful | 198.51.100.77 |
| F-05 | 21:50 | programas | carpetas | – | disk at 61 % | normal | – |
| F-06 | 22:00 | programas | carpetas | copias | daily backup | started | – |
| F-07 | 23:36 | ingresos | hotel-1 | recepcion | sign-in | successful | 10.7.1.12 |
| F-08 | 02:40 | programas | carpetas | copias | daily backup | finished | – |
| F-09 | 03:00 | antivirus | hotel-1 | – | daily scan | finished | – |
| F-10 | 03:22 | ingresos | carpetas | compras | sign-in | successful | 198.51.100.77 |
| F-11 | 04:52 | ingresos | bar-1 | bar | sign-in | successful | 10.7.1.40 |
| F-12 | 06:00 | recolector | – | – | every source and machine, from 18:00 to 06:00 | complete | – |
