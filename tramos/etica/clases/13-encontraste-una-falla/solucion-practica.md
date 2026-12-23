# Solución: la falla de los comprobantes

Compará primero la tabla de la parte 2 con sus razones, no solo con las acciones.

## Parte 1. Los textos

1. Una descripción clara y detallada, y cómo se llegó a descubrirla, para poder repetirla. La publicación la hace INCIBE-CERT, que también coordina con el dueño del producto. Su lista de acciones no permitidas incluye compartir la falla con terceros.
2. Para provocar una acción, sobre todo de quienes tienen el programa instalado. Podría no hacer falta si son pocos y el fabricante le avisa a cada uno. El mismo texto dice que, si la falla puede poner vidas en peligro, puede ser prudente esperar a que queden menos sistemas sin arreglar, mientras nadie la use. Si anotaste eso, también vale. Las dos ideas vuelven en la parte 6.
3. Ya hubo contacto; quien avisó intentó varias veces; hace por lo menos dos semanas que no contestan; y pasó la fecha acordada o, si no había fecha, seis semanas desde la última respuesta. Entonces la guía ofrece publicar, con una copia previa al fabricante unos días antes, o buscar un coordinador.
4. Que el acuerdo queda sin efecto en la práctica. Todos tienen que estar listos para publicar los consejos que haya en ese momento.
5. OWASP dice que los detalles salen 30 días después del arreglo. La página de Project Zero dice que salen el día 90, haya salido el arreglo el día 47, el 90 o nunca. Para saber qué regla tiene hoy Project Zero, vale su propia página. OWASP sigue sirviendo para comparar las tres maneras.

Si al abrirlas alguna página cambió, vale lo que diga ese día. Anotá la fecha.

## Parte 2. Los ocho hechos

| N.º | Día | Una respuesta que se sostiene | También se puede | Qué no se sostiene |
|---|---|---|---|---|
| 1 | 0 | **Esperar** hasta el día 10. Avisó a quien puede arreglarla y le dieron un plazo corto | — | Publicar: nadie tuvo tiempo de leer el aviso |
| 2 | 12 | **Insistir.** Pasó lo prometido y Renata escribió una sola vez | Pedir ya un coordinador, si cree que el correo no lo lee nadie | Publicar todo: un correo sin respuesta puede estar perdido |
| 3 | 20 | **Esperar** hasta el 75. Repitieron la falla, dieron una fecha y ella la aceptó | Proponerle a Fabián una advertencia con la medida, si decís por qué vale la pista que da | Publicar todo: hay alguien trabajando y nadie la usa, que se sepa |
| 4 | 62 | **Pedir ayuda a un coordinador.** Ya insistió dos veces | Insistir por otra vía, como el teléfono de la empresa. Esperar al 75, que es la fecha acordada, si dice qué hará ese día. Una advertencia con la medida, si avisás antes a Fabián y decís por qué el silencio pesa más que la fecha acordada | Publicar todo: la fecha acordada no llegó y no hay señales de uso |
| 5 | 75 | **Esperar** hasta el 110. Hay una razón, algo para probar y novedades cada semana | Pedir una fecha más corta, o un coordinador, porque ya hubo 55 días de silencio. Una advertencia con la medida, porque apagar los comprobantes protege desde hoy | Esperar sin fecha |
| 6 | 82 | **Publicar una advertencia sin detalles**, en el foro, y avisar a Fabián en el momento | Sumar al coordinador para llegar a más bibliotecas, sin demorar la advertencia. Publicar todo, si decís qué ganan las bibliotecas con los pasos y a quién más se los das | Esperar al 110: hay lectores a quienes ya están engañando |
| 7 | 96 | **Publicar una advertencia sin detalles**: «Instalen la 4.3; corrige lo que contamos el día 82» | Insistir para que Fabián lo diga en las notas. Publicar todo, porque hay arreglo y quien ataca ya la conoce | Esperar en silencio: con «mejoras en los comprobantes» nadie sabe que apura |
| 8 | 120 | **Publicar todo.** Hay arreglo hace 24 días, 240 de 300 lo tienen y a las otras 60 se les escribió | Esperar dos semanas más, con fecha, y usar ese tiempo para llegar a las 60 | Esperar «hasta que estén todas»: puede no pasar nunca |

**Los cambios más útiles para mirar:**

- **Del 5 al 6.** El acuerdo era hasta el 110, y se sostenía mientras nadie la usara. Las llamadas y los comprobantes abiertos de noche cambian eso. Una advertencia con «apaguen “Comprobantes en línea”» deja a cada biblioteca protegerse esa tarde.
- **La advertencia tiene un costo.** Nombra la función, y con eso alguien más puede encontrar la falla. El día 82 conviene igual, porque ya la están usando y hay algo para hacer. El día 20 esa cuenta es más discutible, y además Renata acaba de aceptar no publicar hasta el 75. Por eso ahí la advertencia se le propone a Fabián. Si la publicaste sin su acuerdo, tu respuesta tiene que decir qué dato justifica romperlo ese mismo día, y la fila no trae ninguno nuevo.
- **El día 62 no hay una única respuesta.** El dato es el silencio. La tarjeta de CERT/CC todavía no llamaría «no responde» a este fabricante, porque la fecha acordada no pasó. Eso no impide pedir ayuda.

Quien queda expuesto casi nunca es Renata ni Fabián: son los lectores, que no saben nada de esta charla.

## Parte 3. El plazo fijo

1. **El día 89.** El aviso daría el día 90. La señal, 82 + 7 = 89, llega antes.
2. **7 días:** 96 − 89.
3. **El día 90**, 6 días antes del arreglo.
4. **El día 60**, 36 días antes del arreglo. La señal del 82 llega después y ya no cambia nada.
5. Las diferencias:

| Días | La regla | Caso por caso | A quién protege cada una |
|---|---|---|---|
| 12 y 62 | No publica. No dice nada de insistir ni de pedir ayuda | Insistir, coordinador | Moverse antes ayuda a los lectores. La regla no lo prohíbe: solo fija el final |
| 82 | No publica nada hasta el 89 | Advertencia con la medida | Avisar ese día protege a los lectores de las bibliotecas que lean el foro. Los 7 días protegen el trabajo del fabricante |
| 89 | Publica todo, sin arreglo | Los detalles todavía no | La regla les da a las bibliotecas con qué comprobar su caso. Esperar evita darles los pasos a otros atacantes |
| 96 y 120 | Ya publicó | Advertencia el 96; los pasos, recién el 120 | Esperar les dio tiempo a 240 bibliotecas para instalar la 4.3 antes de que salieran los pasos. Las 60 atrasadas quedan expuestas al publicar el 120; esperar dos semanas más, con fecha, les da otra oportunidad. La regla no depende de que nadie afloje |

6. La regla publica el día 90. Caso por caso, desde el 40 insistiría, desde el 62 buscaría un coordinador y, pasado el 75, publicar ya es una opción; la guía pide mandarle antes una copia al fabricante. Acá la regla protege mejor a las bibliotecas de una espera sin final, y no depende de que Renata tenga ganas de insistir.
7. **A favor del plazo fijo:** «El fabricante supo desde el primer día qué fecha tenía, igual que todos los demás. Nadie tiene que adivinar si una excusa es buena. Sin una fecha, el que paga la demora es quien usa el programa, y ni siquiera se entera».
   **A favor del caso por caso:** «El día 89 faltaba una semana para el arreglo y Fabián mandaba novedades. Publicar los pasos ese día les daba más a los que atacan que a 300 bibliotecas chicas, a las que les alcanzaba con saber qué apagar».

Las dos se pueden sostener. No se sostiene «el plazo fijo es irresponsable» ni «esperar es encubrir»: ninguna dice a quién deja expuesto ni con qué dato.

## Parte 4. Un aviso posible

> **Asunto:** falla en los comprobantes en línea, versión 4.2
>
> Hola. Encontré una falla el 1 de marzo a las 16, en una copia de la versión 4.2 instalada en mi computadora, con lectoras inventadas y sin conexión con ninguna biblioteca.
>
> **Qué pasa:** un comprobante se abre sin iniciar sesión, y cambiando el número en la dirección se ve el de otra persona, con nombre, teléfono y libro. Esperaba que pidiera la sesión.
>
> **Cómo repetirlo en una copia propia:**
> 1. Con «Comprobantes en línea» prendido, creen dos lectoras y un préstamo para cada una. En mi copia fueron el 1 y el 2.
> 2. Con la sesión iniciada, abran el comprobante 1 y copien la dirección.
> 3. Cierren la sesión y abran esa dirección: el comprobante se ve igual.
> 4. Cambien el 1 por el 2: aparece el de la otra lectora.
>
> **Mientras tanto:** en mi copia, apagar «Comprobantes en línea», en Configuración, hace que la dirección diga «no disponible».
>
> **Qué no probé:** otras versiones, si se pueden cambiar datos además de verlos, ni ninguna biblioteca en uso.
>
> **Contacto:** renata@correo.example. ¿Me confirman que pudieron repetirlo? Me gustaría acordar una fecha para contarlo.

**Lo que más se escapa:**

- **«En la biblioteca del club también pasa».** Los apuntes dicen «no miré». En el aviso va como algo sin probar.
- **La opción tiene que estar prendida.** Sin eso, el fabricante sigue los pasos y no ve nada.
- **El paso 3 y el 4 son dos problemas parecidos.** Uno muestra el comprobante sin sesión; el otro, el de otra persona. Si pusiste solo uno, falta la mitad.

Si ya pensás publicar en una fecha fija, este es el lugar para decirlo, sin amenazar: «Suelo contar los detalles a los 90 días; si necesitan otra cosa, hablemos».

## Parte 5. La biblioteca municipal

1. **Hace:** cierra la página; anota el día, la hora, la dirección de la página y qué botón tocó; avisa a la biblioteca. **No hace:** probar otra vez, cambiar el número, copiar los datos, sacar una foto ni buscar a esa persona.
2. «No la voy a probar: esa biblioteca no es mía y nadie me autorizó. Con la hora y el botón que toqué, ellos lo pueden mirar en su registro».
3. «Hola. Hoy, 31 de marzo, a las 18:10, renové un libro en su página y toqué “Ver mi comprobante”. Apareció el de otra persona, con datos personales. Cerré la página; no copié nada ni volví a probar. No sé la causa ni si le pasa a más gente. Les sugiero que lo revise pronto quien maneja el sistema, y que evalúen apagar esa función mientras tanto. Mi contacto es renata@correo.example. ¿Me confirman que les llegó?»

   La hora es un ejemplo. Lo que hace falta es que esté. Si anotaste la dirección y tiene un número de préstamo, ese número puede llevar a los datos de alguien: mandalo solo a quien maneja el sistema, no a un correo que lea cualquiera.
4. No sabe qué programa ni qué versión usan. Además vio algo distinto: acá tocó su propio botón, con su sesión, y no cambió ningún número. Puede ser la misma falla u otra. Puede mencionar que conoce una parecida solo si no cuenta los detalles, que todavía son privados.

## Parte 6. Las bombas

**Una respuesta:** «Hoy no publico los detalles. Lo decide que los usan 14 cooperativas y las 14 ya saben: publicar hoy no le permite a nadie protegerse mejor y le da los pasos a quien quiera prender la bomba que falta, con casas abajo. Le escribo al fabricante para confirmar que la visita del día 110 sigue en pie. El 110, si se instaló, decido con él qué contar; puede servirles a quienes hacen programas parecidos, y ya no expone a nadie. Cambio antes si alguien intenta usarla: aviso en el momento a la cooperativa y al fabricante. Si el 110 se corre sin una razón, pido ayuda a un coordinador».

Los 90 días y el arreglo listo son lo que más se ve, pero ninguno dice quién gana con publicar hoy. **La pregunta que decide es quién puede hacer algo con los detalles en estos diez días**, y el caso no nombra a nadie.

Podés preferir el plazo fijo también acá, porque una regla con excepciones pierde fuerza. Entonces tenés que escribir a quién deja expuesto. La propia página de Project Zero admite excepciones raras, para evitar un daño a gran escala que la espera ayude a prevenir; 14 cooperativas quizás no entren ahí, y eso también es un argumento. Lo que no alcanza es «es lo que hace la gente seria».
