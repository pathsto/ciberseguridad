# Coherente no es lo mismo que cierto (8 min)

Una historia cierra con las cuatro fechas. Falta una pregunta: ¿se les puede creer a las fechas?

## Tres maneras de que mientan

**1. El reloj estaba mal.** Las fechas salen del reloj del equipo. Si andaba dos horas adelantado, todo lo que se escribió ese día está dos horas adelantado, y **coincide entre sí**. Mirando ese solo disco no se nota.

**2. Alguien las puso.** El comando `touch` cambia la de contenido, la de acceso o las dos. No hace falta ser root: alcanza con ser quien tiene el archivo. Al hacerlo deja un rastro, porque los metadatos cambian en ese momento.

**3. Alguien escribió directo en el disco.** Quien controla el equipo entero puede cambiar también la de metadatos y la de nacimiento, sin pasar por el sistema. Es más trabajo y pide más permisos, y existe: hay herramientas de reparación que lo hacen.

La guía del NIST nombra el reloj y las fechas alteradas entre las razones para desconfiar. Es de 2006, y en eso sigue valiendo.

## Entonces, ¿para qué sirven?

Para descartar, para saber dónde seguir y para compararlas con algo de afuera. Una fecha gana fuerza cuando coincide con una fuente **que no salió del mismo equipo**: el registro de otra computadora, un correo que ya se había mandado, una copia guardada en otro lado.

Que dos fechas del mismo archivo coincidan no es eso. Las puso el mismo reloj.

## Cómo se escribe

Se anota lo que el disco **muestra**, y aparte lo que se piensa de eso.

| Dice de más | Se puede defender |
| --- | --- |
| Se creó el 14 a las 16:05 | El disco marca el 14 a las 16:05:30Z como nacimiento |
| Lo trajeron de otro disco | Pudo traerse con `mv` de otro disco. También cierra que alguien le haya puesto las fechas |
| Nadie lo leyó desde agosto de 2025 | La última lectura anotada es de agosto de 2025 |
| Las fechas son correctas | Las cuatro cierran con esa historia. No comparé el reloj |

Si ya habías escrito la columna de la izquierda en la **bitácora**, la lista de lo que se supo y se hizo en un incidente, no la borres. Se agrega una entrada nueva que corrige a la anterior.

## Para decidir

**Caso ficticio.** Una orquesta de barrio encuentra `repertorio.txt`, con las cuatro fechas del 3 de abril a las 20:15:00Z. Olga dice: «coinciden las cuatro, así que ese día se escribió». Pensá qué dos historias distintas dejan eso, y qué mirarías fuera de ese equipo. No hay una respuesta escrita: en el chequeo hay algo parecido.

## Para llevarte

- Primero preguntá si es el mismo archivo o uno nuevo.
- Se descarta con una fecha que no cierra. Lo que queda es posible, no probado.
- Que el acceso no se mueva no quiere decir que nadie leyó.
- Fechas coherentes pueden ser falsas. Un dato de otro equipo vale más que otra fecha del mismo archivo.

> **Fuente:** que el reloj puede estar mal y que alguien pudo alterar las fechas, del §4.2.3 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis y ejemplos propios. **Solo enlace:** qué fechas cambia `touch`, de [touch(1)](https://manpages.debian.org/trixie/coreutils/touch.1.en.html); que un dato de un archivo se puede cambiar directo en el disco, de `set_inode_field` en [debugfs(8)](https://manpages.debian.org/trixie/e2fsprogs/debugfs.8.en.html).
