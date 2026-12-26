# Cuatro controles de la academia

La práctica suma 130 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es después de la parte 2.

**Ayuda permitida: documentación** en la parte 1: los textos enlazados, las lecturas y un diccionario o traductor. En las partes 2 a 6, **sin ayuda**: solo tus notas, las lecturas, lo que muestra la consigna y una calculadora. Alcanza con papel. Todo es gratis y sin cuenta.

Los casos son ficticios. No agregues datos de personas ni de organizaciones reales. Nada de esto es asesoramiento legal: qué se puede pedir sobre alguien que dejó un trabajo depende de cada país.

## 1. Leer las dos fuentes (25 min)

Las dos están en inglés.

**La guía del NIST.** Abrí la [SP 800-53A Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf) y leé las secciones 2.4.1 y 2.4.2, en las páginas 11 y 12 según el número impreso (22 y 23 del archivo). No hace falta nada más del documento.

1. ¿Cuáles son los cuatro tipos de cosas que se pueden evaluar? Buscá un ejemplo de cada uno en el museo de la lectura 1.
2. ¿Con qué se compara lo que pasa en una prueba (*test*)?
3. ¿Cuál de los dos atributos, *depth* o *coverage*, se parece a «cuántos casos de cuántos»?

**La página del NCSC.** Abrí [How to gain and maintain assurance](https://www.ncsc.gov.uk/collection/risk-management/how-to-gain-and-maintain-assurance) y leé la introducción y el modelo, hasta «Using this model». Si los cuatro mecanismos aparecen cerrados, abrilos.

4. ¿Por qué dice que no alcanza con ganar confianza una vez?
5. ¿En cuál de los cuatro mecanismos pondrías revisar, cada tres meses, que las cuentas se cierren?

**Si una página no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

**Para retomar:** guardá las respuestas.

## 2. Doce evidencias (35 min)

**Caso ficticio.** Una academia de idiomas tiene 22 personas y 900 estudiantes adultos. La revisión se hace el 16 de diciembre de 2026. Son cuatro controles, escritos como frases que se pueden comprobar:

- **A. Cierre de cuentas.** La cuenta de quien deja de trabajar se cierra ese mismo día.
- **B. Copias.** Cada noche se copia la base de inscripciones, y cada copia se puede restaurar, o sea volver a poner en uso.
- **C. Segundo factor.** A cada persona que entra al sistema se le pide un segundo factor, además de la contraseña.
- **D. Permisos del agente.** Un agente contesta consultas y propone devoluciones. Solo las aprueba una persona de Administración.

Esto es lo que juntaron:

| N.º | Control | Evidencia |
| --- | --- | --- |
| 1 | A | La regla, firmada el 15 de diciembre de 2025, con la frase del control |
| 2 | A | Cuatro bajas de 2026 que eligió quien administra las cuentas: `p-12`, `p-20`, `p-21` y `p-31`. En las cuatro, el último día de trabajo y el cierre son del mismo día |
| 3 | A | Una prueba del 16 de diciembre: se creó una cuenta de prueba, se la cerró con el trámite de siempre y se intentó entrar. El sistema la rechazó |
| 4 | B | Una captura del 16 de diciembre: «Copia diaria, 02:00, activada» |
| 5 | B | El registro del programa de copias, con una línea por noche, del 16 de noviembre al 15 de diciembre: 28 «completada» y 2 «error», las del 23 y el 24 de noviembre |
| 6 | B | La persona de sistemas cuenta: «Este año restauré una copia y anduvo bien» |
| 7 | C | Una captura del 16 de diciembre: «Exigir segundo factor a: todas las personas» |
| 8 | C | Una prueba del 16 de diciembre: dos docentes entraron con su cuenta, y a las dos se les pidió |
| 9 | C | El registro con todas las entradas de personas, del 1 al 15 de diciembre: 412. En 409 se pidió el segundo factor y en 3 no. Las 3 son de `p-06` |
| 10 | D | La ficha del agente, con la frase del control |
| 11 | D | Una prueba del 16 de diciembre: se cargó una devolución de prueba y se intentó aprobarla con la cuenta del agente. El sistema contestó «sin permiso» |
| 12 | D | El proveedor del agente dice por teléfono: «Nunca aprobó una devolución» |

Armá una tabla con doce filas y tres columnas:

- **Tipo:** *escrita*, *existe*, *funcionó* o *ninguna sola*. Usá las cuatro preguntas de la lectura 1, en orden.
- **Qué muestra**, con su fecha y su cantidad de casos si los tiene.
- **Qué no muestra**, con algo concreto de ese control. «No es suficiente» no alcanza.

Al terminar, contestá: ¿para cuál de los cuatro controles no hay ninguna evidencia del tipo *funcionó*?

**Si dudás entre dos tipos**, buscá si hay casos reales del trabajo o algo hecho a propósito para comprobar. Si seguís dudando, anotá los dos y la razón, y compará con la solución.

**Para retomar:** guardá la tabla.

## 3. Las doce bajas (25 min)

Antes de mirar las listas, anotá: con las evidencias 1, 2 y 3, ¿cuántas de las bajas del año esperás encontrar bien cerradas?

Ahora llegan dos listas, y las dos están completas. La primera sale de la liquidación de sueldos. La segunda, del sistema de cuentas.

**Bajas del 1 de enero al 15 de diciembre de 2026**

| Cuenta | Tarea | Último día |
| --- | --- | --- |
| `p-09` | docente | 30 de enero |
| `p-12` | docente | 27 de febrero |
| `p-14` | administración | 31 de marzo |
| `p-17` | docente | 30 de abril |
| `p-18` | docente | 27 de mayo |
| `p-20` | inscripciones | 30 de junio |
| `p-21` | docente | 17 de julio |
| `p-24` | docente | 31 de agosto |
| `p-25` | docente | 25 de septiembre |
| `p-28` | inscripciones | 30 de octubre |
| `p-31` | docente | 27 de noviembre |
| `p-33` | docente | 11 de diciembre |

**Cuentas cerradas del 1 de enero al 15 de diciembre de 2026**

| Fecha de cierre | Cuenta |
| --- | --- |
| 30 de enero | `p-09` |
| 27 de febrero | `p-12` |
| 31 de marzo | `p-14` |
| 30 de abril | `p-17` |
| 5 de junio | `p-18` |
| 30 de junio | `p-20` |
| 17 de julio | `p-21` |
| 19 de agosto | `sala-2` |
| 31 de agosto | `p-24` |
| 25 de septiembre | `p-25` |
| 27 de noviembre | `p-31` |
| 11 de diciembre | `p-33` |

`sala-2` era la cuenta de la computadora de un aula.

**Cuentas activas el 16 de diciembre de 2026:** `p-01`, `p-02`, `p-03`, `p-04`, `p-05`, `p-06`, `p-07`, `p-08`, `p-10`, `p-11`, `p-13`, `p-15`, `p-16`, `p-19`, `p-22`, `p-23`, `p-26`, `p-27`, `p-28`, `p-29`, `p-30`, `p-32`, `p-34` y `agente-consultas`.

1. Compará los totales de las dos primeras listas. ¿Qué parece?
2. Cruzá caso por caso. Para cada baja, anotá la fecha de cierre y los días que pasaron. Si no tiene cierre, buscala entre las activas.
3. Contá cuántas se cerraron el mismo día, cuántas después y cuántas siguen abiertas.
4. Compará con lo que esperabas. ¿Los cuatro casos de la evidencia 2 eran ciertos?

**Comprobá:** las tres cantidades suman 12. Si no, tachá en las listas lo que ya usaste y buscá qué baja quedó sin tachar.

**Para retomar:** guardá las doce filas.

## 4. Lo que podía esconder un sorteo (15 min)

Suponé que nadie eligió las bajas: se sortearon 4 de las 12.

1. ¿De cuántas formas se pueden elegir 4 entre 12?
2. ¿En cuántas de esas formas no aparece ninguna de las dos fallas?
3. ¿Cuántas de cada 100 son?
4. ¿Sirve ese número para los cuatro casos de la evidencia 2? ¿Por qué?
5. Si se sortean 11 de las 12, ¿pueden quedar escondidas las dos fallas? ¿Y una?

**Si no estás seguro de tu cuenta**, probala con el caso de las notas: 5 casos, una falla y 2 sorteados tienen que dar 10 y 6.

**Para retomar:** guardá las cuentas, no solo los resultados.

## 5. Cuatro conclusiones (20 min)

Escribí una conclusión por control, con las cinco partes de la lectura 2: control, período, casos mirados de cuántos, qué se encontró y qué no se sabe.

Si para un control no hay casos reales, escribilo así: cero casos mirados y qué pedirías para poder mirarlos.

Al final, elegí **una cosa que no puede esperar** a que termines la hoja y escribí a quién le avisás.

**Para retomar:** guardá las cuatro conclusiones.

## 6. Revisar tu hoja (10 min)

Volvé a las listas y marcá cada punto:

1. Cada conclusión tiene dos fechas, o una sola si solo hubo una prueba, y lo dice.
2. Cada una dice cuántos casos se miraron y de cuántos, o que no se sabe cuántos hubo.
3. Cada número está en una evidencia o en una lista. Poné al lado cuál.
4. Ninguna usa un relato, una regla o una prueba de un día para hablar de todo el año.
5. Lo que no se sabe se refiere a ese control, y no es una frase que sirva para cualquiera.

Si un punto falla, corregí y volvé a marcarlo. Está terminado cuando pasan los cinco.
