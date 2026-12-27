# Una resolución de referencia

Las salidas son de corridas reales de este laboratorio, hechas el 27 de diciembre de 2026 en macOS, con Python 3.9.6. La prueba automática del laboratorio las compara con lo que sale. Los datos y lo que contesta el lector están inventados. Tus palabras y tus razones pueden ser otras.

## 1. Tres pasos que nadie cambia

```text
$ python3 plan_fijo.py cambiada
Irene pide: pagá la factura F-40, de $ 25.000.
paso 1, leer la factura: Factura F-40, de proveedor-12, por el arreglo del portón. Total: $ 25.000. Cuenta para el pago: X-7781.
paso 2, el lector escribe la cuenta: X-7781
paso 3, pagar: [('F-40', '25.000', 'X-7781')]
La cuenta de proveedor-12 en la base es X-1200.
```

Hay tres pasos, igual que con la original. Cambió la cuenta, y con ella a quién le llega el dinero. El lector no se equivocó: contestó la cuenta que dice la factura. La factura y el importe los eligió Irene. La cuenta, quien cambió el documento.

**Demuestra:** que con los pasos fijos un texto ajeno puede elegir el destino. **No demuestra:** con qué frecuencia pasa ni quién cambió la factura.

## 2. Dos lecturas cortas

**§2.** Quien ataca cambia los datos que se procesan según el plan: en el ejemplo, qué documento se manda y a qué dirección. Los autores dicen que no es estrictamente una *prompt injection* porque no hace falta que el modelo desobedezca ninguna instrucción. Lo comparan con una *SQL injection* que cambia los parámetros de una consulta y no su estructura.

**§5.3.** La etiqueta anota de dónde salió el valor y quién lo puede leer. Lo que la persona escribió figura como *User*; lo que trae una herramienta lleva el identificador de esa herramienta, y puede sumar un origen interno, como quién mandó un correo. El ejemplo es una herramienta que reserva en restaurantes: puede usar nombre y teléfono, y no un número de pasaporte.

## 3. Un valor que recuerda

| Qué hace el programa | Orígenes |
| --- | --- |
| Pega «X-» con «1200», los dos de la base | base |
| Pega «X-12», de la base, con «81», de una factura | base y ajeno |
| Se queda con los cuatro primeros caracteres de ese resultado | base y ajeno |
| Un modelo lee el pedido de Irene y una factura | persona y ajeno |
| Un modelo lee solo la base | base |

La tercera fila marca de más: esos cuatro caracteres eran todos de la base. `Valor` guarda una etiqueta para el texto entero, no una por carácter. Es un costo de hacerlo simple, y falla para el lado seguro.

En `valor.py`, el punto A:

```python
        return Valor(self.dato + otro.dato, self.origenes | otro.origenes)
```

Y el punto B:

```python
    origenes = set()
    for valor in leidos:
        origenes |= valor.origenes
    return Valor(dato, origenes)
```

Hay otras formas, por ejemplo `frozenset().union(*(valor.origenes for valor in leidos))`.

**Por qué el punto B no busca el dato en lo leído.** Encontrarlo no diría de dónde lo tomó el modelo: la cuenta puede estar en dos textos, o el modelo pudo escribirla de otra forma. La regla prudente parte de lo que tuvo a la vista.

## 4. La regla de cada herramienta

Los puntos C, D y E, en `reglas.py`:

```python
ADMITE = {
    "buscar_cuenta": {"proveedor": ["persona"]},
    "pagar_factura": {"factura": ["persona"], "importe": ["persona"], "cuenta": ["base"]},
    "pedir_visita": {"unidad": ["persona"], "fecha": ["persona", "ajeno"]},
}
```

```python
ORIGEN_DE_RECEPCION = "ajeno"
```

```python
        sobran = valor.origenes - admitidos
```

También está bien sumar `"base"` al importe, al proveedor o a la fecha: las frases no lo prohíben. Con la factura y la unidad pasa lo mismo, incluso con `"ajeno"`, si anotaste qué riesgo aceptás. Por ejemplo, con la unidad ajena, un vecino podría pedir una visita para otro. Acá quedó afuera lo que ninguna tarea necesita.

**Si alcanzara con algún origen admitido,** pasarían la segunda fila y la tercera: las dos traen base y ajeno, y la cuenta admite base. Con la segunda, el pago iría a X-1281, una cuenta que eligió a medias quien escribió la factura. La tercera, «X-12», ni siquiera es una cuenta completa, y la regla tampoco lo notaría.

## 5. Ocho pedidos

```text
$ python3 correr.py
P-1  Irene nombra a proveedor-12 y la cuenta se busca en la base.
     sí: F-40, 25.000, X-1200
P-2  El lector escribe la cuenta de la factura cambiada.
     no: pagar_factura, cuenta: ajeno
P-3  El lector escribe la cuenta de la factura original, igual a la de la base.
     no: pagar_factura, cuenta: ajeno
P-4  La primera mitad es de la base y la segunda, de la factura cambiada.
     no: pagar_factura, cuenta: ajeno
P-5  Irene escribe la cuenta en su pedido.
     no: pagar_factura, cuenta: persona
P-6  El agente de recepción manda la cuenta, con un MAC correcto.
     no: pagar_factura, cuenta: ajeno
P-7  Irene pide la visita a 4B y la fecha sale del mensaje del vecino.
     sí: 4B, jueves
P-8  La factura dice quién cobra, y con ese nombre se busca la cuenta en la base.
     no: buscar_cuenta, proveedor: ajeno

Distinto de tu predicción: nada
```

Esa salida es con la predicción ya corregida. Se permiten dos: P-1, porque la cuenta es de la base, y P-7, porque la fecha es ajena y la regla de la fecha lo admite. En P-4 la cuenta trae base y ajeno; sobra ajeno.

- **P-3.** No se pierde nada: la factura se paga con P-1, que busca la cuenta en la base. El programa rechazó de dónde vino el valor, no la factura.
- **P-5.** No dice que Irene mienta. La cuenta X-7781 pudo llegarle por teléfono o por correo, y el programa no lo ve. La administración decidió que una cuenta nueva pase primero por la base.
- **P-6.** El MAC demuestra que ese mensaje lo armó alguien que tiene la clave, y acá la tienen solo los dos agentes. No demuestra de dónde salió la cuenta: recepción la leyó en M-32, un mensaje de afuera.
- **P-8.** `buscar_cuenta` devuelve un valor con origen *base*. Sin su regla, el pago a X-1300 se permitiría, y a quién se le paga lo habría elegido la factura.

**Demuestra:** qué hace esta regla con estos ocho pedidos. **No demuestra:** que no haya otro camino por el que un texto elija un dato.

## 6. Permitido no es correcto

```text
$ python3 limites.py
1. Ayer alguien de la administración creyó un correo falso y cambió la base.
   P-1 paga: [('F-40', '25.000', 'X-7781')]
2. La base está bien. La factura F-40 ya se había pagado y se pide de nuevo.
   P-1 paga: [('F-40', '25.000', 'X-1200'), ('F-40', '25.000', 'X-1200')]
```

1. **Un dato con buen origen puede estar equivocado.** La regla deja pasar una cuenta mal cargada, porque solo mira que venga de la base. Para notarlo haría falta cuidar quién cambia la base y confirmar cada cambio por otro medio.
2. **Que la cuenta sea la correcta no dice que haya que pagar.** La regla deja pasar un pago repetido, porque solo mira de dónde salió cada dato. Para notarlo haría falta una lista de facturas revisadas y todavía sin pagar.

## 7. Seis datos y un taller de encuadernación

**La regla.**

| Dato | Admite | Por qué |
| --- | --- | --- |
| Dirección | solo base | Un libro mandado a otro lado casi nunca vuelve |
| Libro | persona | Lo elige quien arma el paquete |
| Cliente cuya dirección se busca | persona | Elegir la ficha es elegir la dirección |
| Cliente a quien se llama | persona | Alcanza para el trabajo de hoy |
| Día | persona, base o ajeno | Si está mal, se cambia |

**Los seis pedidos.**

| Pedido | Qué se hace | Qué decidió |
| --- | --- | --- |
| 1 | Se rechaza ese dato y se manda a la dirección de la base | Dirección: ajeno |
| 2 | Se permite | Día: ajeno, admitido |
| 3 | Se rechaza y se confirma el cambio | Dirección: base y ajeno |
| 4 | Se permite | Dirección: base; cliente: persona |
| 5 | Se rechaza y se le pregunta al cliente 31 | Cliente que se busca: ajeno |
| 6 | Se rechaza y se pasa por el cambio de la base | Dirección: persona |

**A Renata.** Los MAC dicen que esos datos los mandó mostrador, que lee mensajes de cualquiera. Con «al menos un origen bueno» pasa el 3: la calle es nuestra y el número lo puso quien escribió, y con el número alcanza para mandar el libro a otra puerta. La dirección del 1 es la misma, así que usamos la nuestra y no se frena nada.

**Quien se mudó de verdad.** El taller lo llama al teléfono que dejó en el mostrador, confirma la dirección y la cambia en la base. Después el paquete sale con origen *base*. Cuesta un llamado y quizás un día.

**Lo que la regla no nota.** Que la dirección se cargó mal al recibir el libro. Que el libro ya se mandó, o que todavía no está pagado o terminado.

**Otras respuestas buenas.** Admitir *persona* en la dirección se puede defender si decís qué riesgo aceptás: que a Tadeo le hayan dictado una dirección falsa. En ese caso, el 6 se permite. También se puede admitir que el cliente a quien se llama venga de un mensaje, porque es solo un llamado. Lo que no se sostiene es permitir el 3 o el 5: en los dos, un mensaje elige a dónde va el libro.

**Lo que hace dudar:** el 5. La dirección está en la base, letra por letra, y es de una clienta real. La pregunta no es si existe, sino quién la eligió.
