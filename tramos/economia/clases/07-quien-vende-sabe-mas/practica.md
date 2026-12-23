**Ayuda permitida:** sin ayuda. Usá papel, una calculadora y las lecturas de esta clase. En las partes 1 y 3 abrís páginas; para las que están en inglés podés usar un traductor. Escribí cada respuesta antes de comprobarla.

# Once auditorías y diez frases (146 min)

**Caso ficticio.** Una red de bibliotecas populares tiene que comprar dos cosas: una auditoría de seguridad y un programa para manejar los préstamos. En las dos, quien vende sabe más. Vas a simular qué pasa si no hace nada al respecto y después vas a pedir evidencia.

Podés cortar al final de la parte 2 y seguir otro día. Guardá la tabla de rondas y tus predicciones.

## 1. Los autos usados (22 min)

Abrí la sección 12.6 de [La Economía 1.0, «Mercados inexistentes: Seguros y “limones”»](https://books.core-econ.org/the-economy-v1/book/es/text/12.html#126-mercados-inexistentes-seguros-y-limones). Leela desde el comienzo hasta el título «Selección adversa en el mercado de seguros». Donde nombra otros capítulos, seguí de largo.

Contestá con tus palabras:

1. ¿Qué sabe quien vende un auto que no sabe quien compra? ¿Cuánto ofrece quien compra, y de dónde saca ese número?
2. ¿Por qué se retira primero el auto que vale 9000? ¿Qué cambia al día siguiente?
3. Escribí una característica oculta y una acción oculta que nombre el texto.
4. Andá al final de la sección y hacé la pregunta 12.6 antes de mirar la respuesta. ¿Por qué en ese caso se venden todos los autos?

**Si la página no abre,** anotalo y usá este resumen. Diez autos valen 0, 1000, 2000 y así hasta 9000. Quien compra no los distingue y ofrece el valor promedio de los que se vendieron el día anterior: 4500 el primer día. Cada dueño vende solo si le pagan **más** de la mitad de lo que vale su auto. Una característica oculta es la salud de quien contrata un seguro médico; una acción oculta, el esfuerzo de un empleado. En la pregunta 12.6 hay seis autos que valen 9000 y cuatro que valen 0; quien compra conoce esa proporción y ofrece el promedio, y cada dueño acepta **desde** la mitad del valor.

## 2. Once auditorías (26 min)

Once equipos ofrecen auditar la red. Cada uno sabe cuánto va a gastar en hacer su auditoría: 1000, 1100, 1200 y así, de 100 en 100, hasta 2000. Estas son las reglas:

1. Para la red, cada auditoría vale un 20 % más de lo que cuesta hacerla.
2. La red no puede distinguirlas. Sabe qué costos quedan, pero no cuál es de quién.
3. En cada ronda ofrece un solo precio: el valor promedio de las que quedan.
4. Quien gastaría **más** de lo que le ofrecen se retira y no vuelve. Quien gastaría justo eso se queda.
5. Se repite hasta que en una ronda no se vaya nadie.

**Antes de calcular,** escribí cuántas creés que van a quedar y si va a estar la mejor.

Completá una fila por ronda, también la última, en la que nadie se va:

| Ronda | Costos que quedan | Costo promedio | Oferta (promedio × 1,2) | Quiénes se retiran |
| --- | --- | --- | --- | --- |
| 1 | 1000 a 2000 | | | |

Como los costos van de 100 en 100 y sin huecos, el promedio es la mitad de la suma entre el más bajo y el más alto.

**Comprobá:**

- con el último precio, ningún costo que quedó es mayor que la oferta;
- los que se fueron más los que quedaron suman once;
- cada retirado gastaría más que la oferta de **su** ronda.

Si algo no da, revisá si recalculaste el promedio después de cada retiro.

Después contestá:

1. Sumá lo que valían para la red las auditorías que se fueron y restale lo que costaba hacerlas. ¿Qué es ese número?
2. Si cada auditoría valiera un 40 % más de lo que cuesta, ¿quiénes se retirarían? Predecí y calculá.
3. En La Economía el mercado desaparece y acá no. Mirá cuánto cuesta la más barata en cada caso y proponé por qué.
4. Aparece un examen independiente. Cuesta 100, lo paga quien audita y muestra exactamente cuánto vale su auditoría. A quien lo muestra, la red le paga hasta ese valor. A quien no, le sigue ofreciendo tu último precio. ¿Les conviene pagarlo al equipo que gasta 2000 y al que gasta 1000? Hacé las dos cuentas con ese máximo.

## 3. Qué recomiendan preguntar (22 min)

Leé dos textos en inglés, cortos.

**Primero,** en la [guía Secure by Demand](https://www.ic3.gov/CSA/2024/240806.pdf), de CISA y el FBI, la introducción y la página que empieza con «Software Manufacturer Questions». Estas palabras te van a hacer falta:

- **SBOM:** la lista de componentes de terceros que usa un programa.
- **Logging:** guardar registros, o sea, anotar quién entró, cuándo y qué hizo.
- **SSO:** entrar a varios programas con una sola cuenta.
- **MFA:** pedir algo más que la contraseña para entrar.
- **CVE:** un registro público de una falla conocida, con su número.

1. Hay dos listas de evidencia: la que se le pide al fabricante y la que juntás vos. Copiá un ejemplo de cada una con tus palabras.
2. ¿Por qué la política para recibir avisos de fallas está en la lista de lo que juntás vos?

**Después,** en la [guía sobre pruebas de penetración del NCSC](https://www.ncsc.gov.uk/guidance/penetration-testing), solo el comienzo de «Using penetration testing effectively», hasta «Types of testing», y el primer párrafo de «Initial engagement of the external team».

3. ¿De qué depende la calidad de una prueba? ¿Qué habría que comprobar antes de contratar?
4. ¿Qué muestra una prueba terminada, y de qué día?

**Si alguna no abre,** anotalo y usá este resumen. La guía de CISA y el FBI propone pedirle al fabricante la lista de componentes y su plan para eliminar tipos enteros de fallas. Propone mirar por tu cuenta si la versión básica trae registros y SSO, si hay una política pública para avisar fallas y si publica sus CVE a tiempo. El NCSC dice que la calidad está muy atada a las capacidades de quienes hacen la prueba, que el equipo tiene que tener las calificaciones y habilidades adecuadas, y que una prueba solo puede validar que no hay problemas conocidos el día en que se hace.

## 4. Diez frases (26 min)

Un proveedor inventado le ofrece a la red el programa de préstamos y, además, una prueba de penetración por año. Esto es **todo** lo que la red tiene a mano hoy:

1. **Una cuenta de prueba**, abierta por 15 días. Es el plan básico, el mismo que compraría, con todas sus funciones. Se pueden crear todas las cuentas que haga falta.
2. **El borrador completo del contrato.** Dice que el segundo paso al entrar está incluido en el precio del plan básico. No habla de registros, de plazos para corregir fallas ni de quién puede mirar los datos.
3. **El sitio público del proveedor**, con todas sus páginas.
4. **El registro público de una entidad que certifica oficinas**, que no tiene relación con el proveedor. Ahí figura que la oficina del proveedor cumple la norma de seguridad, con un certificado vigente. Aclara que revisó la oficina y no el programa.
5. **Un correo de una red de clubes** que usa el plan básico hace tres años y no tiene otra relación con el proveedor. Cuenta tres cosas: usan el segundo paso al entrar; este mes bajaron los registros de acceso de los últimos seis meses y estaban completos; y cuando el servicio se cayó, el 9 de mayo a las 10 de la mañana, les avisaron una hora después.
6. **Una página que resume una prueba externa.** La escribió el proveedor y no dice qué empresa probó el programa. La red lo preguntó y le contestaron que es confidencial.
7. **La propuesta para la prueba anual.** Dice «equipo experto», sin nombres ni antecedentes.

Estas son las diez frases del proveedor:

| | Frase |
| --- | --- |
| **A** | «El segundo paso al entrar viene en el plan básico y no se paga aparte». |
| **B** | «Una empresa externa probó el programa este año y no encontró nada grave». |
| **C** | «Nuestra oficina cumple la norma de seguridad». |
| **D** | «Publicamos una página que explica cómo avisarnos de una falla». |
| **E** | «En el plan básico, los registros de acceso se guardan seis meses». |
| **F** | «Si aparece una falla grave, la vamos a corregir en menos de 72 horas». |
| **G** | «Cada cuenta nueva elige su primera contraseña: no entregamos una de fábrica». |
| **H** | «Cuando el servicio se cayó en mayo, le avisamos a la red de clubes el mismo día». |
| **I** | «Las dos personas que hacen nuestras pruebas anuales ya probaron redes como la de ustedes». |
| **J** | «Nadie de nuestra empresa va a mirar los datos de los lectores sin pedirles permiso». |

Poné cada una en **el primer lugar que le corresponda**, con lo que hay a mano hoy: la compruebo yo antes de firmar, la muestra un tercero o solo es su palabra. Al lado, escribí el número de la línea que usaste. Si va en el primer lugar, escribí también qué harías y qué resultado la desmentiría.

**Comprobá tu tabla:** toda frase que pusiste en los dos primeros lugares tiene una línea que habla de la frase entera. Toda frase que dejaste en «solo es su palabra» no tiene ninguna.

## 5. Antes o después (10 min)

1. Tomá las frases que quedaron en «solo es su palabra». Para cada una, decidí: ¿habla de algo que hoy ya es cierto o falso, o de algo que el proveedor va a hacer después de firmar?
2. Elegí una de las que podés comprobar vos. ¿Qué podría cambiar después de firmar aunque hoy dé bien?

## 6. Tres pedidos (22 min)

Elegí tres de las frases que son solo su palabra, con al menos una de cada tipo de la parte 5. Cambiá cada una por un pedido de evidencia y completá:

| Frase | Qué pido | Quién lo muestra y cuándo | Qué resultado descarta al proveedor | Por qué le costaría darlo si la frase fuera falsa |
| --- | --- | --- | --- | --- |

Para lo que viene después de firmar, el pedido lleva un compromiso escrito, una forma de verlo y una consecuencia.

**Comprobá cada pedido:**

- hacete la pregunta de los dos proveedores: si aquel para quien la frase es falsa te lo daría igual de fácil, cambialo;
- leé solo la columna del resultado: con eso solo tiene que poder decirse si pasó o no pasó.

Si un pedido no pasa, casi siempre falta quién lo muestra o un número.

## 7. Dos propuestas, sin guía (18 min)

**Caso ficticio.** Un club de remo elige quién guarda las copias de seguridad de sus inscripciones. Necesita una sola cosa: si los datos se borran, tenerlos de vuelta en menos de cuatro horas. Dos proveedores cobran lo mismo y dicen: «Recuperamos tus datos en menos de cuatro horas». No se sabe nada más que esto:

- **Proveedor X.** En el registro público de una entidad que certifica, su oficina cumple una norma de seguridad. El registro aclara que revisó la oficina, no los servicios. En su página hay logos de cuarenta clientes. No ofrece una prueba, «por seguridad». El contrato es por un año y no nombra ningún plazo de recuperación.
- **Proveedor Y.** No tiene certificados. Antes de firmar, deja que el club suba un archivo inventado del mismo tamaño que el suyo, lo borre y pida recuperarlo el día y a la hora que quiera. El club lo hizo un domingo a la noche: tardó dos horas y diez minutos. El contrato es mes a mes, y si una recuperación pasa de cuatro horas, ese mes no se paga.

Alguien del club escribió:

> «X es más seguro. Está certificado y tiene cuarenta clientes. En cambio, Y no puede mostrar ni un papel».

Decidí qué harías con lo que se sabe hoy y contestale. Tu respuesta tiene que decir qué muestra cada evidencia sobre las cuatro horas, qué sigue sin saberse de cada proveedor y un pedido a X, con el resultado que lo descartaría.

Antes de abrir la solución, anotá cuál de tus clasificaciones de la parte 4 te deja más dudas.
