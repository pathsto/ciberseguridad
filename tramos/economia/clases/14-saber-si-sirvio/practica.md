**Ayuda permitida:** sin ayuda. Usá una hoja de cálculo, o papel y calculadora, y las lecturas de esta clase. En la parte 1 abrís dos textos en inglés: ahí podés usar un traductor. Escribí cada respuesta antes de comprobarla.

# Dos sedes y un incidente que no ocurrió (136 min)

**Caso ficticio.** Una fábrica de sombreros tiene dos sedes, Norte y Sur. Norte empezó a usar un filtro que retiene los correos con archivos dañinos. Sur, no. Un **incidente** es una computadora en la que alguien abrió un archivo dañino y hubo que limpiarla. Las dos sedes los cuentan igual, antes y después.

Podés cortar al final de la parte 3 y seguir otro día. Guardá la hoja y tus predicciones.

## 1. Dos lecturas cortas (22 min)

**[Anexo A del Magenta Book](https://www.gov.uk/government/publications/the-magenta-book/magenta-book-annex-a-analytical-methods-for-use-within-an-evaluation-html), en inglés.** Buscá «A2.7. Difference-in-difference» y leé solo esa sección.

1. En el ejemplo del desempleo, ¿qué se miró antes de la intervención y qué se controló durante?
2. ¿De qué suposición depende el método? ¿Por qué no se puede comprobar del todo?

**[NIST SP 800-55, volumen 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-55v1.pdf), en inglés.** Leé los §§3.3.1 a 3.3.4, en las páginas 17 y 18 del documento.

3. ¿Por qué una organización nunca abandona del todo las medidas de implementación?
4. Copiá con tus palabras dos ejemplos de medidas de impacto.

**Si alguna no abre,** anotalo y usá este resumen. Magenta Book: se compara un área que recibió ayuda para conseguir empleo con otra que no. Antes, el desempleo de las dos se movía en paralelo. Durante el estudio no se vieron cambios importantes en otras cosas, como la cantidad de empresas. Entonces se supone que, sin la ayuda, habrían seguido en paralelo. El método depende de eso y suele pedir muchos datos. NIST: las medidas de implementación muestran cuánto se avanzó y son un registro de lo que existe y de lo que falta mejorar, así que no se dejan nunca del todo. Las de efectividad dicen si los controles funcionan y logran lo buscado. Las de eficiencia, a qué velocidad avisan y se resuelve. Las de impacto, qué significó para la organización: ahorros, costos de los incidentes, multas o confianza del público.

## 2. Cuánto bajó cada una (16 min)

| Incidentes | Trimestre 6, sin filtro | Trimestre 7, con filtro en Norte |
| --- | --- | --- |
| Norte | 40 | 26 |
| Sur | 38 | 30 |

1. ¿Cuánto bajó cada sede?
2. ¿Cuántos incidentes habría tenido Norte si hubiera cambiado igual que Sur?
3. ¿Cuánto se le podría atribuir al filtro? Escribí la condición en una frase.
4. Predecí: si Sur hubiera bajado lo mismo que Norte, ¿cuánto se le atribuiría?

## 3. Los seis trimestres anteriores (26 min)

Copiá esta tabla en la hoja, con el encabezado en la fila 1:

| Trimestre | Norte | Sur |
| --- | --- | --- |
| 1 | 45 | 41 |
| 2 | 42 | 45 |
| 3 | 46 | 40 |
| 4 | 44 | 43 |
| 5 | 39 | 41 |
| 6 | 40 | 38 |
| 7, con filtro en Norte | 26 | 30 |

En la columna D va lo que las separa y en la E, cuánto cambió. Escribí `=B2-C2` en D2 y copiala hasta D8. Escribí `=D3-D2` en E3 y copiala hasta E8.

**Antes de mirar los resultados,** escribí si creés que el cambio de E8 se va a destacar.

1. **¿Venían parecidas?** Miralo de dos maneras. A la larga: compará el promedio de lo que las separa en los trimestres 1 a 3 con el de los trimestres 4 a 6. ¿Una se va alejando de la otra? De un trimestre al siguiente: ¿en cuántos de los cinco cambios subieron o bajaron las dos juntas?
2. **¿Cuánto cambiaba solo?** Buscá el cambio más grande entre E3 y E7, hacia arriba o hacia abajo.
3. Escribí la conclusión sobre el filtro en una frase.
4. **¿Cuántos trimestres más?** Usá la tabla de la segunda lectura. ¿Cuántos hacen falta de cada lado, y cuántos faltan después del 7?

**Comprobá la hoja:** poné en C8 el número que tendría Sur si hubiera bajado lo mismo que Norte. E8 tiene que dar 0. Si no da 0, revisá si alguna fórmula tiene un número escrito a mano. Después volvé a poner 30.

**Pasan dos trimestres más.** En el 8, Norte tuvo 27 y Sur, 33. En el 9, Norte tuvo 22 y Sur, 30.

5. Calculá el promedio de lo que las separa en los trimestres 4 a 6 y en los 7 a 9. ¿Cuánto cambió? ¿Es más de lo que cambiaría solo un promedio de tres?
6. El filtro cuesta 750 por trimestre y cada incidente cuesta 150. ¿Cuántos tiene que evitar por trimestre para cubrirse? ¿Qué dirías con el resultado del punto 5, y con qué seguridad?

## 4. Ocho medidas (12 min)

Alguien junta estos datos para mostrar que el filtro sirvió. Poné cada uno en una de las cuatro clases: se instaló, funciona, ahorra tiempo o cambió algo para la organización.

| | Medida |
| --- | --- |
| **A** | El filtro está activo en 94 de cada 100 casillas de Norte. |
| **B** | De 50 correos de prueba con un archivo que imita a uno dañino, retuvo 46. |
| **C** | Los pedidos que salieron tarde por un incidente pasaron de 9 a 4 por trimestre. |
| **D** | De 200 correos retenidos, 14 eran legítimos. |
| **E** | Desde que alguien avisa hasta que se aísla la computadora pasan 50 minutos; antes, 3 horas. |
| **F** | Los dos servidores de correo tienen puesta la regla que retiene programas. |
| **G** | Los incidentes de Norte pasaron de 40 a 26 por trimestre. |
| **H** | En reparar computadoras se pagaron 1800 menos que el trimestre anterior. |

Después contestá: ¿cuáles comparan un antes con un después? ¿Qué le falta a cada una de esas para atribuirle el cambio al filtro?

## 5. El incidente que no ocurrió (14 min)

La fábrica también compró una defensa contra un ataque que le borraría todos los datos. Sin ella, la probabilidad de que ocurriera era del 20 % cada año, pase lo que pase los otros años. No ocurrió.

1. Predecí y después calculá: sin la defensa, ¿qué tan probable era no tener ese incidente en un año? ¿Y en tres?
2. ¿Cuántos años seguidos sin incidente harían falta para que eso pasara menos de 5 de cada 100 veces sin la defensa? Multiplicá por 0,8 hasta bajar de 0,05.
3. Alguien dice: «Tres años sin incidentes: la defensa funciona». Contestale en dos frases.
4. Proponé algo que se pueda medir este trimestre y diga más.

## 6. Tu plan de medición (26 min)

La fábrica tiene otras dos sedes, Este y Oeste. Quiere probar en Este un programa que guarda y completa las contraseñas, desde el 1 de enero. Todavía no lo compró. Esto es lo que se sabe:

- Cada vez que alguien olvida su contraseña, la mesa de ayuda anota un pedido. En los últimos seis trimestres, Este tuvo unos 100 por trimestre y Oeste, unos 96. Subieron y bajaron juntas.
- Lo que las separa cambió, como mucho, 24 de un trimestre al siguiente.
- Resolver cada pedido cuesta 20. El programa cuesta 600 por trimestre.

Escribí media página, como máximo, con:

1. qué se mide, quién lo anota y cómo se cuenta;
2. la línea de base;
3. la comparación y qué la arruinaría;
4. la fecha en que se decide, y cuántos trimestres entran de cada lado;
5. el resultado que haría dejar de pagar, con la cuenta de donde sale;
6. algo que el plan no va a poder decir.

**Comprobá tu plan** con tres resultados inventados por vos. Poné cuánto tuvo cada sede, en promedio, antes y después:

- uno en el que seguirías pagando;
- uno en el que dejarías de pagar;
- uno en el que Oeste baja lo mismo que Este: el efecto tiene que dar 0 y el plan, decir que no se paga más.

Si en alguno el plan no dice qué hacer, falta un número o una fecha. Fijate también si el resultado que corta es mayor que lo que cambia solo con tus trimestres: si no lo es, sumá trimestres.

## 7. Dos hoteles, sin guía (20 min)

**Caso ficticio.** Una empresa tiene dos hoteles, Lago y Bosque. Lago contrató un servicio que vigila sus computadoras y avisa cuando ve algo raro. Esto es todo lo que se sabe:

1. Incidentes anotados en los cuatro trimestres anteriores: Lago, 12, 14, 11 y 12; Bosque, 11, 12, 11 y 11.
2. En el primer trimestre con el servicio, Lago anotó 21 y Bosque, 12.
3. Antes, en los dos hoteles se anotaba solo lo que avisaba una persona. Bosque sigue igual.
4. De los 21 de Lago, 11 los avisó una persona. Los otros 10 los vio solo el servicio.
5. No se anotó cuánto costó cada incidente.

La gerencia escribe:

> «Lago subió 9 y Bosque, 1. Lo que los separa nunca había cambiado más de 2. El servicio nos trajo 8 incidentes más: hay que darlo de baja».

Contestale en no más de ocho líneas. Decí qué parte de su cuenta está bien, qué se puede concluir y qué no, y qué harías el próximo trimestre para poder decidir.

Antes de abrir la solución, anotá qué respuesta de toda la práctica te deja más dudas.
