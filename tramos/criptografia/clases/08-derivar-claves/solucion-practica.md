# Solución: dos claves de un solo secreto

## 1. Las normas (optativa)

1. Ata la clave a un uso y a un contexto. Da como ejemplos un número de protocolo, identificadores de algoritmos e identidades de usuarios. Evita que salga la misma clave en contextos distintos cuando el secreto es el mismo.
2. Tiene que ser independiente del secreto (IKM).
3. Puede concentrarla, y no puede aumentarla.
4. Acepta el salt. No trae nada que demore el cálculo a propósito.
5. La segunda: limitar el uso limita el daño si la clave se expone. La primera habla de dos procesos criptográficos distintos, y acá las dos planillas usan el mismo. Si elegiste la tercera, tiene sentido con una condición que el caso no da: que una planilla se tenga que guardar mucho más tiempo que la otra.
6. Cuando el mismo proceso da los dos, como el cifrado autenticado.

## 2. El caso del RFC (optativa)

`L` es 42, así que salen 84 caracteres, y coincide. Con un dígito distinto en el info cambia todo: en las salidas guardadas, entre los primeros diez caracteres coinciden solo el segundo y el tercero, `c` y `b`. En una salida así, alguna coincidencia suelta es esperable por azar: hay 16 caracteres posibles en cada lugar.

**Demuestra** que la biblioteca, llamada de esta manera, da el resultado publicado para ese caso. **No detectaría** que tu programa use el mismo info dos veces, un secreto débil o un secreto a la vista. Todo eso también da resultados correctos.

## 3. Una clave por planilla

**Antes.** `derivar` devuelve el secreto y no usa `uso`. Las dos claves son iguales, y la de la caldera abre todo. Peor: esa clave es el secreto.

**La función.** Una manera de escribirla:

```python
def derivar(secreto, uso):
    info = "tren-vapor/v1/" + uso
    hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=SALT, info=info.encode())
    return hkdf.derive(secreto)
```

El texto del info puede ser otro, mientras sea distinto en cada uso y no lleve el secreto.

| Se filtra | Pasajeros | Caldera |
| --- | --- | --- |
| `caldera` | Se rechaza | Abre |
| `pasajeros` | Abre | Se rechaza |
| `secreto` | Abre | Abre |

**Punto 5.** Porque quien se llevó algo también tiene el programa. Si solo se probara como clave, `filtrar secreto` no abriría nada, y parecería que perder el secreto no importa.

**El verificador.** Con esa función dice `bien` seis veces y `Todo pasa.` Acepta otras maneras de separar, como un salt distinto por uso o partir en dos una salida más larga. Protegen igual, y avisa que la consigna pedía cambiar el info. Si separaste las claves sin HKDF, marca «REVISAR» porque no lo puede comprobar. Puede proteger, como HMAC con el secreto de clave, o no proteger nada, como sumarle el nombre del uso al secreto: ahí de una clave se vuelve al secreto, aunque `filtrar` muestre un rechazo. Usá HKDF, que es lo que pide la consigna.

**Punto 7.** Una clave: la de la caldera. El programa, el salt y el info los puede tener. El secreto, no.

**Demuestra** que, con estas claves, una planilla rechaza la clave de la otra. **No demuestra** que nadie pueda llegar al secreto por otro camino, como entrar en la computadora de la oficina.

## 4. El mismo salt y el mismo info

No aparece ningún error. Las dos claves son iguales, las planillas abren y `filtrar caldera` abre las dos. Se perdió la **separación**: quien tiene una tiene la otra. Sigue funcionando lo demás: hace falta una clave para leer, y un cambio en lo cifrado se rechaza. El secreto tampoco se expuso, a diferencia de la versión original.

Lo mostró `filtrar`. `tren.py` solo abre cada planilla con su clave, y eso sale bien en los dos casos.

**Punto 4.** Con un salt nuevo en cada llamada, la clave cambia cada vez. No se podría volver a abrir una planilla, salvo que se guarde el salt que se usó. Generarlo una vez y guardarlo está bien; generarlo adentro de `derivar` y olvidarlo, no.

## 5. ¿HKDF o una función lenta?

**El PIN.** Hacen falta 10.000 intentos como mucho. En las tres corridas guardadas se encontró en menos de tres centésimas de segundo. La clave mide 32 bytes, pero salió de uno de 10.000 valores, y se prueban los valores. Con Argon2id serían unos dos minutos: tampoco alcanza. La función lenta encarece cada intento y no agrega ninguno.

**Los cinco secretos.**

| | Entre cuántos se eligió | Qué va | Qué podía engañar |
| --- | --- | --- | --- |
| A | 2²⁵⁶, una máquina | HKDF | Nada |
| B | No se puede contar: lo eligió una persona | Función lenta | El largo. Son 36 caracteres, y nadie los sorteó |
| C | 100 millones, una máquina | Ninguna alcanza: conviene otro secreto | Que lo sorteó una máquina. Es al azar, y son pocos: unos 27 bits |
| D | 2.048¹² = 2¹³², una máquina | HKDF | Que parece una frase. Cada palabra se sorteó: son 11 bits por palabra, 132 en total |
| E | Tantos como contraseñas probables | Función lenta, sobre la contraseña | Que parece al azar. Un hash no agrega valores: se prueba cada contraseña con su SHA-256 |

- En **C**, con 0,0125 segundos por cálculo son 1.250.000 segundos, unos 14 días y medio en una sola máquina y de a uno por vez. Si hay que seguir usándolo mientras se cambia, la función lenta es mejor que HKDF. Con eso también está bien, si dijiste que no alcanza.
- En **D**, una función lenta tampoco está mal: hace esperar sin sumar nada útil.
- En **B** y en **E**, si pusiste «ninguna alcanza, que sorteen otro», es mejor todavía. Si tiene que seguir siendo una contraseña, va la función lenta.

**La frase corregida**, por ejemplo: «HKDF y un salt largo no vuelven fuerte a una contraseña débil. La clave sale de las mismas contraseñas probables, el salt está a la vista, y HKDF es rápida, así que se prueban muchas por segundo. Con una función lenta cada intento cuesta más; para que no se pueda buscar, hace falta un secreto sorteado entre muchísimos valores».

## 6. La salina

Los puntos **1, 3, 4 y 5** están equivocados. El **2** es correcto.

1. **Equivocado.** El salt no es secreto y se puede volver a usar (B). Lo que separa las claves es el info. Cambiar el salt obligaría a cargar 144 claves nuevas. De paso dejaría afuera la clave robada, y para eso alcanza con cambiar una. No separaría los dos pares que chocan ni arreglaría el pendrive.
2. **Correcto.** El sensor tenía su clave y nada más (C). De ella no se llega al secreto, que es fuerte (A), ni a otra clave. Y ningún sensor de otro lugar comparte esa: `pileta73` sale solo de la pileta 7 con el sensor 3. El que pusieron en el lugar del robado sí la comparte: es el punto 3.
3. **Equivocado.** El sensor nuevo está en el mismo lugar, con el mismo info, el mismo salt y el mismo secreto: tiene **la misma clave** que el robado (B y D). Quien lo tiene puede leer las mediciones del nuevo y mandar otras falsas que la oficina va a aceptar.
4. **Equivocado.** Sin separador, dos pares se confunden: la pileta 1 con el sensor 11 y la pileta 11 con el sensor 1 dan `pileta111`; la pileta 1 con el sensor 12 y la pileta 11 con el sensor 2 dan `pileta112`. Con encontrar uno alcanza.
5. **Equivocado.** Tiene que adivinar la contraseña de la encargada (E). El salt está en el pendrive y HKDF es rápida. Si la encuentra, tiene el secreto, y con él las claves de todos los sensores.

**Los dos primeros cambios.** Elegimos el sensor robado y el pendrive:

- **El sensor 3 de la pileta 7.** Alguien ya tiene esa clave. Se le da un info con versión, como `pileta=7;sensor=3;v=2`, se carga la clave nueva y la oficina deja de aceptar la vieja. **Prueba:** un mensaje cifrado con la clave del robado hoy se acepta; después se tiene que rechazar, y uno del sensor nuevo tiene que abrir.
- **El pendrive.** Si cae, cae todo. Se cifra la copia con una clave al azar de 32 bytes guardada en otro lugar, o se pasa la contraseña por Argon2id y se guarda el pendrive bajo llave. **Prueba:** en una copia de ensayo, con un secreto inventado y una contraseña que esté en una lista corta, buscarla: hoy aparece enseguida. Con la clave al azar, la lista no da nada; con Argon2id, el intento cuesta más y una contraseña de la lista aparece igual.

El orden puede ser otro si lo justificás: el robo ya ocurrió y afecta a un sensor; el pendrive es un riesgo que los afecta a todos. Los separadores van tercero, porque los que comparten clave son dos pares de sensores que siguen en su lugar. Elegirlos entre los dos primeros se defiende si explicás qué dejás para después. Cambiar el salt porque está a la vista, no. Cambiarlo para dejar afuera la clave robada funciona, y cuesta 143 cambios de más.

**Qué quedaría sin proteger:** las mediciones que ya se leyeron con la clave robada, un sensor que alguien abra para sacarle la clave y la computadora de la oficina, que tiene el secreto.

**Qué no se puede saber:** si alguien copió el pendrive. Si hay indicios, arreglar la copia no alcanza: hay que cambiar el secreto y todas las claves. Tampoco se sabe si el ladrón sacó la clave del sensor; conviene actuar como si la tuviera.
