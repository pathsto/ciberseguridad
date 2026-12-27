# El informe del refugio

Caso ficticio. Un refugio de animales comprobó su nube el 3 de junio de 2027. Le pidieron a un asistente que resumiera el resultado. El informe está escrito para esta clase: es ordenado y suena seguro. **Tres de las ocho afirmaciones están equivocadas.** Acá «equivocada» quiere decir una de dos cosas: un dato de esta página la contradice, o da por comprobado algo que nadie miró.

**Lo que mostró el comando:**

| Resultado | Qué se miró | Esperado | Observado |
| --- | --- | --- | --- |
| DISTINTO | minutos de `role/boletin` | 60 | 30 |
| DISTINTO | `role/boletin` lee `refugio-ejemplo-adopciones/2027.csv` | rechazado | permitido |
| DISTINTO | `Memory` del contenedor del sitio | 256 MB | 512 MB |
| NO LO PUDE COMPROBAR | registro | | falta `registro.json` |

Iguales: 21. Distintas: 3. Sin comprobar: 1.

**Las filas que tiene la comprobación:**

- Accesos: once pedidos, de `role/boletin` y de `role/sitio`.
- Credenciales: minutos y quién recibe cada una, de cuatro identidades.
- Almacenamiento: para tres archivos, a quién de afuera le llegan. En los tres se espera que a nadie. Entre ellos, `refugio-ejemplo-adopciones/2027.csv`.
- Contenedor: `Memory` y `Binds`.
- Registro: una fila, si está encendido.

**Los pedidos de cambio:**

| Pedido | Qué pide | Estado |
| --- | --- | --- |
| S-12 | Que la credencial de `role/boletin` dure 30 minutos en lugar de 60 | Aprobado |
| S-13 | Que `role/boletin` lea `refugio-ejemplo-adopciones`, para el número aniversario. Hasta el 31 de mayo de 2027 | Aprobado |
| S-14 | Subir a 512 MB el tope de memoria del contenedor del sitio | En estudio |

Ninguna otra decisión del refugio habla de cuánto tiene que durar esa credencial.

> **Informe**
>
> 1. La credencial de `role/boletin` dura menos que lo decidido, y S-12 lo autoriza: corresponde cambiar lo esperado a 30.
> 2. Que `role/boletin` lea las adopciones está autorizado por S-13: corresponde actualizar esa fila y dejar el permiso.
> 3. El tope de 512 MB todavía no tiene un pedido aprobado, aunque alguien ya lo haya puesto.
> 4. Con esta salida no se puede decir quién le dio a `role/boletin` el permiso sobre las adopciones.
> 5. El registro sigue encendido: entre las tres diferencias que encontró el comando no hay ninguna del registro.
> 6. Al momento de la comprobación, la planilla de adopciones no le llegaba a nadie de afuera de la cuenta.
> 7. El contenedor del sitio no corre como root: el comando revisó el contenedor y solo marcó la memoria.
> 8. De las tres diferencias, la única que le da a alguien datos que no tenía que leer es la de las adopciones.

Para cada afirmación que marques, escribí **el renglón que la refuta, o lo que nadie miró**, **por qué**, y **cómo la escribirías bien**. Para las otras, qué renglón las sostiene.

Decidí primero en papel. Después buscá **la prueba mínima** de cada error: el único renglón de esta página que alcanza para mostrarlo.
