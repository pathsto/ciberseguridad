# El informe de los barriletes

Caso ficticio. Un taller hace barriletes y los alquila por el día. Alguien revisó su base en PostgreSQL y dejó un informe. Los datos de abajo son ejemplos armados a mano, no una corrida.

El taller le dijo tres reglas. Cada boleta de papel es de un solo alquiler. Los que se piden por mensaje no llevan boleta. Un alquiler `devuelto` tiene una fila en `devoluciones`, y uno `afuera` no tiene ninguna.

```text
alquileres                       devoluciones
id | boleta | estado             alquiler
 1 |     71 | devuelto                  1
 2 |     72 | devuelto                  2
 3 |        | afuera                    5
 4 |     73 | devuelto                  6
 5 |        | devuelto
 6 |     74 | afuera
```

El espacio vacío es `NULL`. Los permisos del rol `agente`, según `\dp`:

- `alquileres`: ver todo, agregar filas con `cliente` y `barrilete`, corregir `estado`;
- `clientes`: nada;
- `devoluciones`: ver.

Dos intentos con el rol `agente`:

```text
UPDATE alquileres SET estado = 'devuelto' WHERE id = 99
UPDATE 0
código: 00000

SELECT * FROM cliente
ERROR:  relation "cliente" does not exist
código: 42P01
```

La copia de anoche se restauró en una base nueva y `psql` salió con código 0. Ahí hay tres tablas: `clientes`, `alquileres` y `devoluciones`. No hay más datos.

**Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo mostraría. Para las correctas, escribí qué la sostiene.

> **Informe**
>
> 1. Ninguna boleta está en más de un alquiler. Los dos que no tienen boleta no rompen la regla.
> 2. Hay cuatro alquileres devueltos y cuatro devoluciones: la tercera regla se cumple.
> 3. Con estas dos tablas no se puede decidir si el barrilete del alquiler 4 volvió al taller.
> 4. Si se le quita al agente el permiso de corregir `estado`, tiene que poder seguir agregando alquileres.
> 5. El agente no puede marcar un alquiler como devuelto: lo intentó y no cambió ninguna fila.
> 6. El segundo intento no pone a prueba si el agente ve los clientes. Que no los ve se apoya en `\dp`.
> 7. La restauración salió con código 0, así que la copia tiene todas las tablas de la base.
> 8. Una regla `UNIQUE (boleta)` se podría agregar hoy sin borrar nada, y seguirían entrando alquileres sin boleta.
> 9. Que el agente pueda corregir `estado` no muestra que haya sido quien cambió el alquiler 4.

El taller va a reparar su base con este informe: lo que no corrijas, lo va a creer.
