# Una resolución de referencia

Las salidas son del laboratorio, corrido en macOS con Python 3.12.8 y cryptography 51.0.1.

## 1. Releer

1. La clave secreta es más rápida y sus claves son más cortas para la misma fuerza. La pública necesita menos claves cuando hay muchas partes. Por eso se combinan.
2. Cuando las partes ya comparten claves y pueden acordar otras de forma segura; cuando una sola autoridad conoce y maneja todas; y cuando hay una sola persona usuaria.
3. No de todos. En 2020 los aprobados eran los de RSA, Diffie-Hellman y curvas elípticas. Desde 2024 tienen norma ML-KEM, ML-DSA y SLH-DSA, diseñados para resistir una computadora cuántica grande. La frase vale para los anteriores. P-384 está entre ellos: se usa por ahora donde una herramienta no trae ML-DSA, y no es poscuántica.

## 2. Leer el canal

| Campo | ¿Quién puede cambiarlo? | ¿Contra qué se comprueba? | ¿Quién lo puede leer? |
| --- | --- | --- | --- |
| `texto` | Cualquiera | La firma, con la clave que diga `publica` | Cualquiera |
| `firma` | Cualquiera | El texto y `publica` | Cualquiera |
| `clave` | Cualquiera | Que ese nombre esté en la lista | Cualquiera |
| `publica` | Cualquiera | **Contra nada** | Cualquiera |
| `vence` | Cualquiera | **Contra nada**. Se compara con la fecha de hoy y nadie sabe quién la escribió | Cualquiera |
| `titulo` | Cualquiera | **Contra nada** | **Cualquiera**, y es secreto |
| `cifrado` | Cualquiera | `sha256`, que puede escribir la misma persona, y el control de HPKE | Solo la sierra |
| `sha256` | Cualquiera | El archivo que tiene al lado | Cualquiera |

Son **cinco fallas**:

| Falla | Promesa | Cómo se aprovecha |
| --- | --- | --- |
| La firma se comprueba con la clave que trae el mensaje | B | Alguien firma con una clave propia, adjunta su pública y pone el nombre `nelida-2` |
| La lista dice `retirada` y nadie lo mira | B | Quien tenga `nelida-1` sigue dando órdenes |
| La orden firmada no dice qué archivo es | C | Se toma una orden verdadera y se le pone otro archivo, cifrado con la clave pública de la sierra |
| El vencimiento viaja sin firmar | C | Se le cambia la fecha a una orden vieja que no llegó a cortarse |
| El título viaja sin cifrar | A | Se lee |

Si juntaste las dos primeras en una, revisá: arreglar la primera no arregla la segunda. La parte 4 lo muestra.

Que `usados` viva en memoria también es una falla del sistema. No está en `canal.py`, que recibe esa lista ya hecha. Aparece en la parte 5.

**Bien tomadas:** la firma se comprueba antes de leer la orden; el número se anota recién al aceptar, así que una orden falsa no gasta el de la verdadera; el destinatario y el número van dentro de lo firmado; y la firma tiene un contexto, que separa las órdenes de las muestras.

## 3. La tabla

```text
intacto: acepta
byte: archivo
destino: destino
ajena: firma
retirada: clave
cambiado: archivo
vencida: vencida
fecha: firma
repetida: repetida
muestra: firma
titulo: no se lee
```

En `byte` también valen `no abre` o `firma`, y en `cambiado`, `firma`: depende de cómo ates el archivo a la orden. En `ajena` y en `retirada` valen `clave` y `firma`. En `fecha`, `firma`, o `vencida` si dejaste además una copia de la fecha afuera y tu programa lee la firmada.

Contra el canal sin corregir hay cinco `DISTINTO`: `ajena`, `retirada`, `cambiado`, `fecha` y `titulo`. Hay un `MOTIVO`: `byte` da `no abre`. El control de HPKE lo rechaza, así que no es una falla. Cambia solo cuando la huella pasa a la orden.

`byte` y `cambiado` se parecen y dan distinto. Un byte cambiado rompe el control. Un archivo entero, bien cifrado por otra persona, no: abre.

Las cinco fallas tienen su fila. La que no aparece es la memoria: si la sierra se reinicia, olvida los números usados. La fila sería «repetida después de reiniciar», con el primer envío como control.

## 4. Corregir

| Falla | Qué se hace |
| --- | --- |
| Clave del mensaje | **Usar** la de la lista: `ficha["publica"]` |
| Clave retirada | **Usar** el estado, que ya estaba escrito |
| Archivo suelto | **Mover** la huella adentro de la orden firmada |
| Vencimiento | **Moverlo** adentro de la orden firmada |
| Título | **Moverlo** adentro de lo cifrado |

El programa queda así:

```python
def preparar(pedido, molde, privada, clave, publica_agente):
    cifrado = cifrar(json.dumps({"titulo": pedido["titulo"], "molde": molde}), publica_agente)
    texto = json.dumps({
        "numero": pedido["numero"],
        "para": pedido["para"],
        "vence": pedido["vence"],
        "archivo": huella(cifrado),
    })
    return {"texto": texto, "firma": firmar(texto, privada), "clave": clave, "cifrado": cifrado}


def recibir(envio, lista, privada_agente, usados, hoy):
    ficha = lista.get(envio["clave"])
    if ficha is None or ficha["estado"] != "vigente":
        raise Rechazo("clave")
    if not firma_pasa(envio["texto"], envio["firma"], ficha["publica"]):
        raise Rechazo("firma")

    orden = json.loads(envio["texto"])
    if orden["para"] != YO:
        raise Rechazo("destino")
    if hoy > orden["vence"]:
        raise Rechazo("vencida")
    if orden["numero"] in usados:
        raise Rechazo("repetida")
    if huella(envio["cifrado"]) != orden["archivo"]:
        raise Rechazo("archivo")

    dentro = json.loads(descifrar(envio["cifrado"], privada_agente))
    usados.append(orden["numero"])
    return dentro
```

El envío pasó de **ocho campos a cuatro**, con las mismas piezas: HPKE, una firma y un hash. `publica`, `vence`, `titulo` y `sha256` ya no viajan sueltos.

Hay otras maneras buenas. Podés firmar juntos el texto y el archivo cifrado, y entonces la huella sobra. O dejar un campo de más, si el programa no lo usa para decidir. El verificador acepta las dos.

Firmar el archivo **por separado** no alcanza: quedan dos firmas buenas, y alguien puede juntar la orden de un envío con el archivo de otro. El verificador lo prueba. Copiar la firma adentro de lo cifrado tampoco alcanza: la firma está a la vista, y alguien de afuera puede copiarla en un archivo propio. Lo que ata es que la firma cubra el archivo, no que el archivo lleve la firma.

## 5. Lo que sobra y lo que falta

1. **HMAC: no hace falta.** La firma ya dice que la orden no cambió y con qué clave se hizo. El HMAC suma una clave secreta que la sierra tendría que guardar, y con la que podría fabricar órdenes. Ninguna fila mejora.
2. **Guardar los números: hace falta.** Con `--reiniciar`, el mismo envío se acepta dos veces. La fila `repetida` está bien y no miraba esto: le falta una compañera, «repetida después de reiniciar». Un número se puede olvidar cuando su orden ya venció. No es una pieza criptográfica: es memoria.
3. **Certificado: no hace falta acá.** Firma una persona y la sierra tiene una lista corta, que llega por un camino cuidado. Si fueran cientos de claves y muchas máquinas, sí ayudaría. Si escribiste «depende» con esa condición, dijiste lo mismo.
4. **Cifrar dos veces: no hace falta.** Ningún requisito lo pide, y suma una clave. La de la sierra ya es híbrida: junta dos métodos para acordar el secreto, por si uno falla.
5. **Segunda copia de la privada de la sierra: no hace falta.** Los diseños originales están en la oficina. Si se pierde, se crea otro par, se comprueba la pública nueva por otro camino y se mandan de nuevo los pendientes. Cada copia es otro lugar de donde robarla.
6. **Cifrar también la orden: depende.** La orden a la vista muestra el número, la fecha, para quién es y con qué clave se firmó. El requisito A habla del molde y del título, y para eso no hace falta. Si también fuera secreto cuántos trabajos hay, habría que cifrar la orden.

**Lo que no protege**, entre otras cosas:

| Qué | Quién se ocupa |
| --- | --- |
| Que alguien borre un envío de la carpeta | El taller: esperar una confirmación, y avisar si no llega |
| Que controlen la computadora de Nélida y firmen desde ahí | Quien cuida esa computadora, y retirar la clave apenas se sepa |
| Que controlen la sierra: lee cada diseño que recibe. Con la clave privada copiada, también los envíos viejos que alguien haya guardado | Quien cuida la máquina. Los moldes ya cortados se pueden borrar |
| Que Nélida apruebe un molde equivocado | Una persona, antes de cortar |
| Que alguien cambie la lista de claves de la sierra | Quien la instala: que no se pueda escribir desde la carpeta |
| El tamaño del archivo y cuándo se mandó | Nadie, si no importa. Se anota |

## 6. Tu proyecto

1. Un ejemplo. El tuyo puede tener otros motivos, si tu diseño los explica:

   | Fila | Control | Único cambio | Resultado y motivo |
   | --- | --- | --- | --- |
   | Byte cambiado | La copia intacta abre en la organización | Un byte de la copia | Rechaza: el hash no es el del registro firmado |
   | Otro destinatario | La copia hecha para la organización abre | Se cifra con otra clave pública, y el registro es el de esa copia | Rechaza: no abre con la privada de la organización, o el destinatario del registro es otro |
   | Clave retirada | La misma orden, firmada con la vigente | Con qué clave se firma | Rechaza: esa clave no autoriza órdenes |
   | Repetida | La orden, por primera vez | Que ya se usó | Rechaza: número usado |
   | Vencida | La orden vigente | La fecha, y se firma de nuevo | Rechaza: vencida |
   | Otro uso | La orden firmada para restaurar | El contexto de la firma | Rechaza: la firma no pasa para ese uso |

2. Por ejemplo, en la **vencida**, si cambiás la fecha después de firmar, la frena la firma. Hay que firmarla de nuevo. En la **repetida**, si la segunda vez ya venció, la frena el vencimiento: se repite con el mismo reloj. En la de **otro destinatario**, si dejás el registro de la copia original, la frena el hash. En la **retirada**, si además inventás un nombre de clave, la frena que no exista.
3. Dos que salen de los requisitos: **los datos no son los de la orden** (la orden es buena, los datos son otros, y se rechaza por el hash) y **la orden es para otro agente**. También sirven: el agente intenta abrir una copia propia y no puede; una orden repetida después de reiniciar; una copia vieja con su registro verdadero, puesta en lugar de la nueva; una firma del agente usada como si fuera de una persona.
4. **No pasa lo mismo.** En el proyecto, las copias existen para cuando se pierden los originales. Si se pierde la privada de la organización, no se recupera ninguna. Esa clave sí necesita una segunda copia, en otro lugar, y una prueba de recuperación. En el inventario va con quién la tiene, dónde está la segunda y cuándo se probó. La misma pieza pide cuidados distintos según qué se pierde con ella.
