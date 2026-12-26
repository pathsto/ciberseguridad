# Una resolución de referencia

Compará primero las razones y después el nombre de la herramienta. Si elegiste una que hace más de lo pedido y escribiste qué agrega, tu respuesta también sirve: fijate solo que cumpla todo lo pedido.

## 1. Leer al NIST (optativa)

1. Puede conocer el algoritmo, y tener el texto cifrado. No puede tener la clave (§4.1). Es la misma idea que «el secreto va en la clave».
2. *Data integrity*: ¿cambió este dato entre dos momentos? *Identity authentication*: ¿quién es el que está tratando de entrar? *Source authentication*: ¿de quién viene este dato? La segunda es la de una contraseña o un código, y no aparece en los diez pedidos (§4.2).
3. Cuando el riesgo de que alguien lo cambie a propósito es muy bajo: por ejemplo, el dato viene de una fuente confiable y solo se busca detectar una falla de transmisión. En las demás, un adversario cambia el dato y calcula un hash nuevo (§4.2.1).
4. Los tres pueden comprobar que el dato no cambió, pero quien recibe no puede saber cuál de los otros dos lo mandó. La frase que no cierra: desde el punto de vista de B, el texto dice que la fuente puede ser «A o B». B sabe que no lo mandó: por el ejemplo, tendría que decir «A o C». Parece un descuido de redacción y no cambia la conclusión. Es nuestra lectura, no una corrección publicada por el NIST.
5. Firma solo quien tiene la clave privada. Comprueba cualquiera que tenga la pública (§4.2.3).

## 2. Diez pedidos

| # | Qué tiene que pasar | Contra quién | Quién puede tener una clave | Herramienta | Qué queda sin cubrir |
| --- | --- | --- | --- | --- | --- |
| 1 | Que llegue entero por un canal de texto | Nadie | No hace falta | **Codificar** | Lo lee y lo cambia cualquiera, y acá no importa |
| 2 | Que no se lea | La empresa de los discos | Solo Delia | **Cifrado autenticado** | Que borren la copia, que la cambien por una vieja o que Delia pierda la clave |
| 3 | Que se note si llegó mal | Una falla de la señal | No hace falta | **Hash**, anotado en el pizarrón | Que la tabla original esté mal |
| 4 | Que se note si cambió | Alguien que escribe en la carpeta | La balanza y Delia | **MAC** | Que borren un día o repongan un archivo viejo con su MAC |
| 5 | Que se compruebe de quién viene | Un comprador u otra persona que arme uno falso | La privada, solo la oficina; la pública, todos | **Firma** | Que el lote sea lo que dice el certificado |
| 6 | Que no se lea | Otras personas del estudio | Delia y la contadora | **Cifrado autenticado** | Lo que hagan con el documento una vez abierto |
| 7 | Que no se lea | Quienes usan esa computadora | Solo Delia | **Cifrado autenticado**, con una biblioteca mantenida | Que alguien los vea con la clave ya puesta, o que la clave quede en esa misma computadora |
| 8 | Que se note un turno falso | Alguien conectado al wifi | La oficina y las dos pantallas | **MAC** | Que repitan un turno viejo; se arregla con la fecha adentro |
| 9 | Que un tercero sepa cuál de los dos lo escribió | La otra parte, que también tiene la clave | Cada parte, su propia privada | **Firma**, cada una con la suya | Que a alguien le hayan robado la privada. Qué vale como prueba lo decide el mediador |
| 10 | Que la medición sea correcta | Quien apoya el pie | No cambia nada | **Ninguna de las cinco** | Hay que cuidar la balanza: dos personas al pesar, o revisar pesos raros |

**Pares que engañan:**

- **3 y 4** piden que se note si cambió. En el 3 molesta la señal, y la referencia está en un pizarrón que nadie más escribe. En el 4 molesta una persona que puede cambiar también lo que esté al lado. Los separa *contra quién*.
- **4 y 9**, o **8 y 5**: en los cuatro hay que saber de quién viene algo. En 4 y 8, los que comprueban son de confianza. En el 5, los que comprueban no tienen que poder fabricar, y en el 9 desconfían entre sí. Los separa *quién puede tener la clave*.
- **2 y 8** se piden como «que no se lea» y «cifren». Los turnos están a la vista de todos: cifrarlos no esconde nada que haga falta esconder. Si elegiste cifrado autenticado para el 8, también detecta el turno falso, con la misma cantidad de claves. Es válido, y agrega un secreto que nadie pidió. Si lo elegiste solo porque decía «cifren», falta la razón.
- **4 y 10** hablan de pesos que no son. Un MAC protege lo que se anotó; si se anotó mal, protege el error.

Hay otros. Por ejemplo, el 1 y el 6 usan Base64, y los separa si el dato es público.

**Una respuesta para el pedido 7:**

> Gracias por ocuparse de las cuentas: es verdad que hay que esconderlas. No conviene usar un método propio, aunque sea ingenioso. Si alguien lo descubre hay que inventar otro, y no tenemos cómo saber si resiste, porque no lo estudió nadie. Vamos a usar un cifrado autenticado conocido, con una biblioteca mantenida. Así lo único secreto es la clave, que guarda Delia y se puede cambiar.

No hace falta demostrar que el método está roto para no usarlo. Tampoco afirmes que lo está: no lo miraste.

## 3. Correr un programa tuyo

`prueba.py` muestra `anda`. En `codificar.py` no hay ninguna clave, ni para ir ni para volver. La salida está en las salidas guardadas y no cambia de una corrida a otra.

## 4. Tres respuestas a prueba

**El pedido 6.** Un `leer.py` posible:

```python
import base64

texto = "U29jaWEgMTQsIGRvY3VtZW50byAwMC4wMDAuMDE0"
print(base64.b64decode(texto).decode())
```

Dice `Socia 14, documento 00.000.014`. No hizo falta nada más que el texto: cualquiera que entre al correo puede hacer lo mismo. Que «no se entienda nada» a simple vista no es una protección.

**El pedido 4.** La línea que faltaba es `referencia = huella(cambiado)`. Sale `False` con la referencia vieja y `True` con la nueva. Delia paga de más en el segundo caso: el peso y su hash coinciden, y los dos son falsos. El hash funciona bien; lo que falla es dónde está la referencia. Con una referencia fuera del alcance de esa gente, como el pizarrón del pedido 3, el hash alcanzaría. Acá no hay dónde dejarla antes de fin de mes, y por eso hace falta un MAC.

**El pedido 8.** Las dos líneas:

```python
return hmac.new(con_clave, texto.encode(), hashlib.sha256).hexdigest()
```

```python
print("falso, desde una pantalla:", acepta(falso, marca(falso, clave)))
```

Los cinco renglones dan `True`, `False`, `False`, `False`, `True`.

- El segundo: la marca es de otro texto.
- El tercero: el hash lo calcula cualquiera, y no es lo que da la clave.
- El cuarto: con otra clave sale otra marca.
- El quinto muestra el límite. Quien tiene la clave fabrica una marca válida para lo que quiera, y `acepta` no distingue cuál de los tres equipos la hizo. En el pedido 8 está bien, porque se confía en los tres. En el **9** es justo el problema.

`revisar.py` tiene que decir:

```text
bien   huella.py calcula el SHA-256 de un texto cualquiera
bien   huella.py reemplaza la referencia por la del peso cambiado
bien   marca.py calcula el HMAC-SHA-256 con la clave que recibe
Programas comprobados.
```

**Lo que demuestran y lo que no.** Demuestran que ese texto en Base64 se lee sin clave y que un hash recalculado tapa el cambio: con un caso alcanza. No demuestran que sea imposible adivinar la clave del MAC. Probaste una sola clave equivocada. Lo que permite confiar es que hay demasiadas claves de 32 bytes para probarlas y que HMAC es público y fue estudiado, no esta corrida.

## 5. El aviso de cobro (optativa)

- **Qué dice la evidencia.** Que el aviso se hizo con la clave correcta. Eso es lo que comprueba el programa, y lo comprobó bien. No dice que el cifrado esté roto, ni quién mandó el aviso.
- **Qué pudo pasar.** La clave está en 60 copias del programa. La pudo usar uno de los libreros, alguien que copió el programa de una de esas computadoras o quien lo mantiene. Con esa clave, un aviso falso sale igual que uno de la oficina.
- **La propuesta.** «Uno más fuerte» no arregla nada si la clave nueva va otra vez en las 60 copias. «Que nadie sepa cuál usamos» tampoco: quien tiene el programa tiene el método y la clave juntos.
- **Qué pondría.** Una **firma**. La privada queda solo en la oficina y el programa lleva la pública, que no sirve para fabricar avisos. Conviene además poner la fecha o un número adentro de lo firmado. La clave repartida no se usa más para decidir si un aviso es auténtico. Si los avisos también tienen que ser privados, el cifrado se mantiene, con una clave nueva, además de la firma.
- **Ahora mismo.** Avisar a los 60, por otro medio, que no paguen en esa cuenta.
- **Qué queda sin cubrir.** Que roben la clave privada de la oficina, o que alguien les instale a los libreros un programa cambiado, con otra clave pública.
- **Qué no puedo saber.** Quién lo mandó. La clave la tenían todos, así que el mensaje solo no lo dice.

Si propusiste darle a cada librero una clave distinta, también evita que uno les mande avisos falsos a los demás. La oficina tiene que guardar 60 claves y hacer 60 marcas por aviso: sirve, y es más trabajo que una firma.
