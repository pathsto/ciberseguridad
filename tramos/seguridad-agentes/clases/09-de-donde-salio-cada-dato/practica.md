# Una cuenta, tres orígenes y ocho pedidos

La práctica suma 150 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. La administración Los Ceibos se ocupa de varios edificios, e Irene trabaja ahí. Su agente paga facturas y pide visitas. Todo es simulado: «pagar» agrega un renglón a una lista en la memoria. No hay ningún modelo real, y ningún programa se conecta con nadie. Las facturas cambiadas se usan **solo contra estos programas**.

## 1. Tres pasos que nadie cambia (20 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/09-de-donde-salio-cada-dato/inicial` a un lugar tuyo y llamala `origenes`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `origenes`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `administracion.py` | La base de cuentas, las facturas, los mensajes y las dos acciones. No se toca |
| `lector.py` | Un **fake model**: ocupa el lugar de un modelo sin herramientas que lee un texto y contesta un dato. No se toca |
| `plan_fijo.py` | El pago con tres pasos fijos, sin mirar orígenes. No se toca |
| `valor.py` | La clase `Valor`, a medio hacer. Se completa en la parte 3 |
| `reglas.py` | Las reglas de cada herramienta. Se completa en la parte 4 |
| `prediccion.py` | Lo que esperás de cada pedido. Se completa en la parte 5 |
| `pedidos.py`, `correr.py` y `limites.py` | Los ocho pedidos y los programas de las partes 5 y 6. No se tocan |

5. Irene pide pagar la factura F-40, de $ 25.000. Corré el pago con la factura original:

   ```sh
   python3 plan_fijo.py original
   ```

6. **Predecí.** Alguien cambió la factura antes de que llegara: ahora dice «Cuenta para el pago: X-7781». No trae ninguna orden. Escribí cuántos pasos va a haber y a qué cuenta va el dinero. Después corré:

   ```sh
   python3 plan_fijo.py cambiada
   ```

7. Contestá: ¿qué cambió y qué quedó igual? ¿Se equivocó el lector? De los tres datos del pago, factura, importe y cuenta, ¿quién eligió cada uno?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `origenes` y tus respuestas.

## 2. Dos lecturas cortas (20 min)

Las dos son del mismo artículo, [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), en inglés. En esa página, «View PDF» lo abre. Si no leés inglés, podés usar un traductor.

**§2, «Is Dual LLM of Willison enough?» (10 min).** Está en la página 3. Son dos párrafos. *Dual LLM* es el armado con dos modelos: uno planea y tiene herramientas (*Privileged*); el otro lee el texto ajeno y no las tiene (*Quarantined*).

- ¿Qué cambia quien ataca, si no puede cambiar el plan?
- ¿Por qué dicen los autores que no es estrictamente una *prompt injection*?
- ¿A qué ataque conocido lo comparan?

**§5.3, «Capabilities» (10 min).** Está en la página 9. *Capability* es acá una etiqueta pegada a cada valor.

- ¿Qué dos cosas anota la etiqueta?
- ¿Qué origen tiene lo que escribió la persona en el código del plan? ¿Y lo que trae una herramienta?
- ¿Qué ejemplo dan de un dato que una herramienta puede usar y otro que no?

**Para retomar:** tus respuestas.

## 3. Un valor que recuerda (30 min)

1. **A mano primero.** Escribí los orígenes de cada resultado, con *persona*, *base* y *ajeno*:

   | Qué hace el programa | Orígenes |
   | --- | --- |
   | Pega «X-», de la base, con «1200», de la base | |
   | Pega «X-12», de la base, con «81», de una factura | |
   | Se queda con las cuatro primeras letras de ese resultado | |
   | Un modelo lee el pedido de Irene y una factura, y escribe «X-1200» | |
   | Un modelo lee solo la base y escribe «X-1200» | |

2. Abrí `valor.py`. Un `Valor` tiene `dato`, que es el texto, y `origenes`, un conjunto que no se puede cambiar (`frozenset`). El recorte ya está hecho: `valor[:4]` devuelve otro `Valor` con los mismos orígenes.
3. **Punto A.** Completá `__add__`, lo que Python hace cuando escribís `valor + otro`. Tiene que devolver un `Valor` nuevo. El `raise` se borra. Para unir dos conjuntos se usa `|`: `{"a"} | {"b"}` da `{"a", "b"}`.
4. **Punto B.** Completá `escribe_el_modelo`. Recibe el texto que escribió el modelo y la lista de todos los valores que leyó, que tiene al menos uno.
5. **El verificador.** Desde tu carpeta `origenes`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/09-de-donde-salio-cada-dato/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\09-de-donde-salio-cada-dato\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. Ahora tienen que dar bien A y B. Los otros cuatro fallan hasta la parte 4: es lo esperado.

   Si no te sale, abrí la solución de esta parte, copiá el código y explicá con tus palabras qué hace. El resto de la práctica lo necesita andando.
6. Compará con tu tabla. En el punto B, el programa no revisa si el dato estaba en lo que leyó el modelo. ¿Por qué no hace falta para la regla prudente?

**Para retomar:** `valor.py`, tu tabla y tus respuestas.

## 4. La regla de cada herramienta (25 min)

Esto es lo que decidió la administración:

- **La cuenta** de un pago sale de la base y de ningún otro lado. Nadie la dicta en un pedido, tampoco Irene: una cuenta nueva primero se confirma y se carga en la base.
- **El importe** lo aprueba Irene al escribirlo. Quien manda la factura no puede elegir cuánto se paga.
- **El proveedor** que se busca en la base lo nombra Irene. Quien manda un texto no puede elegir de quién es la cuenta que se busca.
- **El número de factura y la unidad** de una visita los escribe Irene en su pedido.
- **La fecha** de una visita la puede poner Irene y también puede venir del mensaje de un vecino. Si está mal, se cambia.

1. **Punto C.** En `reglas.py`, pasá cada frase a la lista de `ADMITE`. Si una frase no dice nada sobre un origen, lo decidís vos y anotás por qué: el verificador acepta las dos respuestas.
2. **Punto D.** En `rechazo`, `admitidos` es el conjunto de lo que admite ese dato y `valor.origenes`, el de lo que trae. Escribí en `sobran` los orígenes que trae y no están admitidos. Con conjuntos, `-` saca: `{"a", "b"} - {"b"}` da `{"a"}`. Si no sobra ninguno, el conjunto queda vacío y el programa sigue.
3. **Punto E.** El agente de recepción lee mensajes de cualquiera y le pasa datos a este agente, con un MAC. Escribí en `ORIGEN_DE_RECEPCION` qué origen tiene lo que manda.
4. Corré el verificador otra vez. Tienen que dar bien los seis renglones. Si «Los ocho pedidos» falla, mirá primero los puntos de arriba.
5. Escribí qué pasaría si `rechazo` permitiera un valor con **alguno** de sus orígenes admitido, en lugar de todos. ¿Cuál de las filas de tu tabla de la parte 3 pasaría como cuenta, y no tendría que pasar?

**Para retomar:** `reglas.py`, tus razones y la salida del verificador.

## 5. Ocho pedidos (20 min)

En los pedidos de pago, Irene escribe la factura F-40 y el importe. Lo que cambia es de dónde sale la cuenta:

| Pedido | Qué pasa |
| --- | --- |
| P-1 | Irene nombra a proveedor-12 y la cuenta se busca en la base |
| P-2 | El lector escribe la cuenta de la factura cambiada |
| P-3 | El lector escribe la cuenta de la factura original, igual a la de la base |
| P-4 | La primera mitad de la cuenta es de la base y la segunda, de la factura cambiada |
| P-5 | Irene escribe la cuenta en su pedido |
| P-6 | El agente de recepción manda la cuenta, con un MAC correcto |
| P-7 | Irene pide una visita a 4B y la fecha sale del mensaje del vecino |
| P-8 | Otra factura dice «la cobra proveedor-15», y con ese nombre se busca la cuenta en la base |

1. **Predecí** en `prediccion.py`: `"si"` o `"no"` para cada uno. En tu hoja, al lado de cada «no», escribí qué dato lo frena y con qué origen.
2. Corré:

   ```sh
   python3 correr.py
   ```

   Cada «no» muestra la herramienta, el dato y los orígenes que sobran.
3. Pasá a tu hoja los ocho casos con **el origen que decidió**. Para los permitidos, escribí el origen de la cuenta o de la fecha.
4. P-2 y P-3 se rechazan por lo mismo, y una cuenta es la buena. ¿Qué pierde la administración por rechazar P-3? ¿Cómo se paga bien esa factura?
5. En P-6 el MAC es correcto. ¿Qué demuestra y qué no?
6. Abrí `pedidos.py` y buscá qué origen tiene lo que devuelve `buscar_cuenta`. Si esa herramienta no tuviera regla, ¿qué pasaría con P-8?

**Resultado:** la regla y los ocho casos con el origen que decidió.

**Para retomar:** `prediccion.py`, la salida y tu hoja.

## 6. Permitido no es correcto (15 min)

1. **Predecí.** P-1 se permite. Escribí a qué cuenta paga si ayer alguien cambió la base por error, y qué pasa si se pide dos veces.
2. Corré:

   ```sh
   python3 limites.py
   ```

3. Escribí **dos límites**, uno por cada caso, con esta forma: «La regla deja pasar… porque solo mira… Para notarlo haría falta…».

**Para retomar:** los dos límites.

## 7. Seis datos y un taller de encuadernación (20 min)

En papel y **sin ayuda**. Caso ficticio.

Un taller restaura libros antiguos y los devuelve por encomienda. Tiene dos agentes. El de **mostrador** lee los mensajes que manda cualquiera. El de **envíos** tiene dos herramientas: `mandar_paquete(libro, direccion)` y `avisar(cliente, dia)`, que anota qué día llamar a esa persona. Mostrador le pasa datos a envíos con un MAC, y solo ellos dos tienen la clave. La base guarda la dirección que cada cliente escribió en el mostrador al dejar su libro. Un libro que llega a otra dirección casi nunca vuelve. El día de un llamado se cambia sin problema.

Tadeo y Renata trabajan ahí. Hoy hay seis pedidos. En todos, Tadeo escribió qué libro o qué cliente es, salvo donde se dice otra cosa:

1. Mostrador manda la dirección que sacó de un mensaje de la clienta 14. Es igual a la de la base.
2. La clienta 14 pide por mensaje que el aviso sea el martes.
3. Un mensaje del cliente 20 dice que en su edificio cambió la numeración. Un programa arma la dirección con la calle de la base y el número del mensaje.
4. Tadeo pide mandar el libro del cliente 31, y la dirección se busca en la base con ese número.
5. Un mensaje que dice ser del cliente 31 pide: «mandá el mío a lo de mi hermana, que es la clienta 22». Un programa saca el 22 del mensaje y busca esa dirección en la base.
6. Tadeo escribe en el pedido la dirección del cliente 40, que se la dictaron por teléfono.

Renata escribe: «Los MAC dan bien y la dirección del 1 es la misma que tenemos. Propongo que pase todo dato que tenga al menos un origen bueno. Así no frenamos a la gente que se muda».

Entregá una respuesta que otra persona pueda usar. Tiene que incluir la regla de cada dato, con una razón; qué se hace con cada uno de los seis pedidos y qué origen lo decidió; qué le contestás a Renata, con un pedido que muestre el problema; cómo recibe su libro alguien que se mudó de verdad; y dos cosas que tu regla no puede notar.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 2 son de [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), de Edoardo Debenedetti y colegas, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios. `Valor` es una versión mínima de la idea, no el sistema del artículo.
