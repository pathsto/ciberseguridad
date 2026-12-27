# De un aviso a una causa (10 min)

Sonó un aviso. Todavía no sabés nada, salvo que un gasto cambió.

## Primero, dos explicaciones

La primera historia que se te ocurre suele convencerte. Si ya decidiste que fue un ataque, o que fue «lo de siempre», vas a leer cualquier dato a favor. Por eso, **antes de buscar**, escribí al menos dos explicaciones y **qué dato las separa**: uno que saldría distinto según cuál sea cierta.

**Caso ficticio.** En un acuario, `almacenamiento` sube 15 créditos desde el martes.

| Explicación | Si es cierta, vas a ver |
| --- | --- |
| Alguien del acuario subió muchos archivos | Archivos del acuario, con fecha del martes, y quién los subió |
| Otra persona usa ese lugar para guardar lo suyo | Archivos que nadie del acuario reconoce |

«Que el gasto haya subido» no separa nada: pasa con las dos.

## Cuándo se cierra

En esta clase, una suba está **cerrada** si se cumplen las tres:

1. **Un renglón dice qué se hizo.** No que se pensó hacer, ni que se preguntó.
2. **Es el mismo lugar y la misma fecha:** servicio, región, etiqueta y día.
3. **La cuenta da.** Con los precios, eso cuesta lo que subió, salvo la variación chica de todos los días.

Si falta una, queda **abierta**, y se escribe qué falta. «Cerrada» quiere decir que se sabe de dónde sale el gasto. No quiere decir que esté bien, ni que no quede nada por hacer.

En el acuario hay una nota del martes: «Subí 900 GB de videos de los peces». Guardar 100 GB cuesta 1 crédito por día. La cuenta da 9, y la suba es de 15. Hay renglón, lugar y fecha, y **faltan 6 créditos**. Sigue abierta.

Si la nota no existiera, tampoco sería un ataque. Un registro que se escribe a mano puede tener olvidos: **que no diga nada no prueba quién fue**. Hay que ir al registro de auditoría del proveedor, el de la clase 7 de este tramo, que anota los cambios aunque nadie se acuerde.

## Lo que esta señal no ve

- **Llega tarde.** Entre usar algo y ver el gasto pasan horas, y a veces un día. Google lo advierte en su página de presupuestos, y Amazon dice que su detector puede tardar hasta 24 horas.
- **Un presupuesto común avisa y no corta.** Un **presupuesto** (*budget*) es un monto por mes, con avisos cuando el gasto llega a cierta parte. Google aclara que el de solo avisos no frena el uso ni el cobro.
- **Lo barato no se nota.** Copiar una planilla con datos de miles de personas puede costar menos que un crédito. El daño no tiene que ver con el precio.
- **Lo que está dentro del margen** tampoco avisa.

ATT&CK, una lista pública de cómo actúan los atacantes, llama *Resource Hijacking* a usar recursos ajenos: por ejemplo, máquinas para minar criptomonedas. Eso gasta, y puede verse acá. Leer datos sin permiso es otra cosa, y se busca en el registro de lecturas.

## Cortar es otra cosa que avisar

Para que un gasto no pase de cierto punto, algo tiene que **no hacer el pedido siguiente**. El lugar más directo es el programa que gasta: lleva la cuenta y, al llegar a su tope, para. No espera a que llegue la factura.

Ese tope frena a ese programa y a nadie más. Si otro usa la misma clave, no se entera. Algunos proveedores ofrecen además un tope propio para algunos servicios. Google tiene presupuestos con tope, que los ponen en pausa.

## Uno para decidir

**Caso ficticio.** En el mismo acuario, `correo` sube 8 créditos el jueves. El único renglón cerca dice: «Miércoles. Pregunté cuánto costaría mandar el boletín a todas las escuelas». Quien coordina dice: «Listo, fue el boletín».

En papel, sin seguir leyendo, anotá qué condición falta y qué irías a buscar. El chequeo pregunta por esto.

## Para llevarte

- Un gasto raro es una pregunta. No dice quién ni por qué.
- El total tapa. Mirá por servicio y por región, y contá 0 donde no había nada.
- El aviso se acostumbra. Se cierra con un renglón, un lugar y una cuenta que da.
- Lo que corta es un tope en el programa que gasta. Lo barato se busca en otro registro.

> **Fuentes:** la demora y que un presupuesto de solo avisos no corta, adaptado de [Create, edit, or delete budgets and budget alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); cambios: traducción y resumen. Las hasta 24 horas, de [Detecting unusual spend with AWS Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/manage-ad.html), de Amazon Web Services, en inglés, solo enlazada. Qué es usar recursos ajenos, de [Resource Hijacking, T1496](https://attack.mitre.org/techniques/T1496/), de MITRE ATT&CK, en inglés, solo enlazada. Las tres condiciones son un criterio de esta clase. El acuario es inventado.
