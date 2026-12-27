# El informe del taller

Caso ficticio. Un taller cooperativo de bicicletas guarda archivos en AWS. Le pidieron a un asistente un informe de un día, el 11 de mayo de 2027. El informe está escrito para esta clase: es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.** Acá «equivocada» quiere decir una de dos cosas: un campo la contradice, o da por seguro algo que este registro no permite saber.

Qué se sabe del registro:

- Tiene **todos** los pedidos de configuración de ese día, aceptados o rechazados.
- Las lecturas de `taller-ejemplo-clientes` se anotaron el día entero. Las de `taller-ejemplo-fotos`, no se anotaban al empezar el día.
- `taller-ejemplo-fotos` tiene fotos para mostrar; `taller-ejemplo-clientes`, la lista de clientes.
- Todas las horas están en UTC.

| Evento | Hora | Quién | Desde | Pedido | `errorCode` |
| --- | --- | --- | --- | --- | --- |
| t-03 | 08:10:22 | `assumed-role/turnos/servidor` | 198.51.100.60 | `GetObject`: lee `taller-ejemplo-clientes/2027.csv` | |
| t-07 | 09:00:15 | `user/lucio` | 203.0.113.50 | `AssumeRole`: rol `publicar`, sesión `lucio` | |
| t-02 | 09:04:40 | `assumed-role/publicar/lucio` | 203.0.113.50 | `PutBucketPolicy` sobre `taller-ejemplo-fotos`: cualquiera puede leer | |
| t-05 | 10:30:05 | `assumed-role/galeria/servidor` | 198.51.100.60 | `AssumeRole`: rol `publicar`, sesión `galeria` | |
| t-08 | 10:33:12 | `assumed-role/publicar/galeria` | 198.51.100.60 | `PutBucketPolicy` sobre `taller-ejemplo-clientes`: cualquiera puede leer | `AccessDenied` |
| t-01 | 10:34:02 | `assumed-role/publicar/galeria` | 198.51.100.60 | `StopLogging`: detener el registro | `AccessDenied` |
| t-06 | 11:45:30 | sin cuenta (`accountId: anonymous`) | 192.0.2.140 | `GetObject`: lee `taller-ejemplo-clientes/2027.csv` | `AccessDenied` |
| t-04 | 15:20:00 | `user/marina` | 203.0.113.50 | `PutEventSelectors`: anotar las lecturas de `taller-ejemplo-clientes` y `taller-ejemplo-fotos` | |

> **Informe**
>
> 1. A las 09:04:40, la sesión `lucio` del rol `publicar` dejó una política nueva en `taller-ejemplo-fotos`.
> 2. El pedido de las 10:33:12 sobre `taller-ejemplo-clientes` no cambió la política de ese depósito.
> 3. El registro quedó detenido a las 10:34:02, por un pedido de la sesión `galeria`.
> 4. A las 11:45:30, alguien sin cuenta pidió la lista de clientes y no la recibió.
> 5. Entre las 09:04:40 y las 15:20:00, nadie sin cuenta abrió una foto: no figura ningún pedido.
> 6. El rol `publicar` se tomó dos veces ese día, desde dos direcciones distintas.
> 7. El cambio rechazado a las 10:33:12 lo pidió Lucio, que usa el rol `publicar`.
> 8. Con este registro no se puede saber qué persona hizo el pedido de las 11:45:30.
> 9. El pedido de las 15:20:00 dejó elegidas también las lecturas de `taller-ejemplo-fotos`.

Para cada afirmación que marques, escribí **el evento y el campo que la refutan, o el dato que falta**, **por qué**, y **cómo la escribirías bien**. Para las otras, qué campo las sostiene.

Decidí primero en papel. Después buscá **la prueba mínima** de cada error: el evento entero que lo muestra. Está en la carpeta `taller/` del laboratorio. Por ejemplo, para la 1:

```sh
python3 registro.py ver taller t-02
```
