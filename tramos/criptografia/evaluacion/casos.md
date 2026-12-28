# Casos para validarte Criptografía aplicada

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 16. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

<!-- con-niveles
**Si hacés solo lo esencial:** elegí el par A y A2. B y B2 son para la versión completa. Si algo queda en «todavía no», no sigas con B: repasá y pedile a tu asistente un caso nuevo y su variante sobre las clases 1, 5, 6, 7, 8, 9, 11 y 12, con los mismos seis criterios. O esperá unas semanas y volvé a resolver A y A2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.
-->

**Se resuelven en tu computadora, con lo que ya tenés instalado.** Los programas son cortos y los escribimos para el caso, con fallas a propósito: no los uses para proteger nada. Las cuentas, las claves y los datos son inventados. No pongas ninguno tuyo.

- **A y A2** usan solo Python, sin ninguna biblioteca. Hace falta que traiga `hashlib.scrypt`, como en la clase 7.
- **B y B2** usan la biblioteca `cryptography`, versión 48.0.1 o posterior, en el entorno virtual que armaste en las clases.
- **Si no podés correr Python,** hacelos igual en papel: seguí cada prueba renglón por renglón y anotá «leído», no «ejecutado». En «Para comparar» están las salidas.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes de las clases y sin ayuda**, por escrito o en voz alta grabándote. Podés mirar la documentación de Python y la de la biblioteca para saber cómo se usa algo. Guardá lo que respondiste, también las pruebas y sus salidas. Calculá entre 80 y 110 minutos para responder y unos 25 para cotejar; es una estimación, no un límite. Podés hacer una pausa después de la pregunta 3.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo el dato de la pregunta 5. Frená ahí y escribí si acertaste, por qué y qué no demuestra ese dato. Después leé el resto y marcá la [lista](lista.md) con tu frase, tu prueba o tu cuenta al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Cambia cómo se relacionan las partes: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae seis preguntas, una por criterio de la lista. Las tres primeras son sobre el programa. En el caso A, lo que empieza con «Para profundizar» es optativo y no frena ninguna casilla.

**Para preparar un caso.** Creá una carpeta y guardá ahí los dos archivos que trae, con el nombre que figura arriba de cada uno. Corré `python3 pruebas.py`; en Windows, o con el entorno activado, `python pruebas.py`. Todas las líneas tienen que decir `bien`: son las pruebas que ya pasan. Las tuyas van al final de ese archivo. `probar` recibe un nombre, lo que esperás y lo que dio.

En los cuatro casos las fechas se escriben `AAAA-MM-DD`. Un envío con un dato mal escrito puede cortar el programa con un error: cuenta como rechazo y no es una de las fallas.

---

## Caso A · El pase de la sala

Una casa de juegos de escape tiene tres salas: `cripta`, `faro` y `submarino`, que es la más cara. En la puerta de cada una comparan la sala que dice el pase. Cada persona abre una cuenta en la página y paga por una sala. El programa le da un **pase**, que se imprime con sus cuatro campos a la vista y se muestra en la entrada. A quien olvida su contraseña, el programa le manda un **enlace** a su correo, que sirve para elegir otra.

Esto tiene que ser cierto:

- **Promesa 1.** Quien copie la tabla no ve qué cuentas comparten contraseña, y cada intento de adivinar le sirve contra una sola cuenta.
- **Promesa 2.** Un pase abre la sala que se pagó, para la cuenta que dice, hasta el día de `vence`, ese día incluido.
- **Promesa 3.** Cambia la contraseña solo quien recibió el enlace.

Lo que no es una falla: el pase se puede usar varias veces, y lo puede usar quien lo lleve. Que un enlace sirva una sola vez lo controla otro programa: anota los que ya se usaron. También frena un alta con un nombre que ya existe. `clave` son 32 bytes al azar que están en la computadora del mostrador, no en el código. El programa se dejó andando y la misma corrida atiende a todas las cuentas.

`pases.py`:

```python
# pases.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import hashlib
import hmac
import json
import os

SALT = os.urandom(16)


def lenta(contrasena, salt):
    return hashlib.scrypt(contrasena.encode(), salt=salt, n=2**17, r=8, p=1,
                          maxmem=256 * 1024 * 1024, dklen=32).hex()


def alta(tabla, cuenta, contrasena):
    tabla[cuenta] = {"salt": SALT.hex(), "resultado": lenta(contrasena, SALT)}


def entra(tabla, cuenta, contrasena):
    if cuenta not in tabla:
        return False
    registro = tabla[cuenta]
    resultado = lenta(contrasena, bytes.fromhex(registro["salt"]))
    return hmac.compare_digest(resultado, registro["resultado"])


def marca(clave, cuenta, vence):
    texto = json.dumps([cuenta, vence])
    return hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest()


def dar_pase(clave, cuenta, sala, vence):
    return {"cuenta": cuenta, "sala": sala, "vence": vence,
            "mac": marca(clave, cuenta, vence)}


def pase_vale(clave, pase, hoy):
    esperada = marca(clave, pase["cuenta"], pase["vence"])
    return hmac.compare_digest(esperada, pase["mac"]) and hoy <= pase["vence"]


def dar_enlace(clave, cuenta, vence):
    return {"cuenta": cuenta, "vence": vence, "mac": marca(clave, cuenta, vence)}


def enlace_vale(clave, enlace, hoy):
    esperada = marca(clave, enlace["cuenta"], enlace["vence"])
    return hmac.compare_digest(esperada, enlace["mac"]) and hoy <= enlace["vence"]
```

`pruebas.py`, con las pruebas que hizo el asistente que lo escribió:

```python
import os

from pases import alta, dar_enlace, dar_pase, enlace_vale, entra, pase_vale


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


clave = os.urandom(32)
tabla = {}
alta(tabla, "ada", "tres velas negras")
pase = dar_pase(clave, "ada", "cripta", "2027-05-20")
enlace = dar_enlace(clave, "ada", "2027-05-20")
probar("ada entra", True, entra(tabla, "ada", "tres velas negras"))
probar("el pase vale", True, pase_vale(clave, pase, "2027-05-18"))
probar("el enlace vale", True, enlace_vale(clave, enlace, "2027-05-18"))
```

Su mensaje decía: «Probé el alta, el ingreso, un pase y un enlace, y todo anda». Es cierto.

1. **Leer el programa.** Tiene más de una falla, y no te decimos cuántas. Para cada una: qué línea la causa, qué promesa rompe y qué haría alguien para aprovecharla sin adivinar `clave`. Nombrá también una decisión bien tomada y qué evita.
2. **La prueba que tiene que fallar.** Antes de tocar `pases.py`, escribí una prueba por cada falla, con su control. Anotá qué daría un programa bien hecho y qué creés que da este.
3. **Corregir y comprobar.** Corré tus pruebas, corregí el programa y corrélas otra vez. Compará con lo que habías escrito. ¿Algún arreglo cambió el resultado de más de una prueba? ¿Qué no demuestra que ahora todas pasen?
4. **Elegir herramientas.** La casa pide tres cosas más. **(a)** Cada noche, la computadora del mostrador manda una copia de la tabla a un servidor alquilado. Nadie ahí la tiene que poder leer ni cambiar sin que se note. Para profundizar: ¿y si tampoco tiene que poder abrir las copias viejas quien se lleve la computadora del mostrador? **(b)** La página publica el récord de cada sala, y un diario local quiere comprobar que lo publicó la casa. **(c)** Alguien propone cifrar los horarios, que están pegados en la puerta. Para cada una: contra quién es, qué herramienta usás o ninguna, quién tiene cada clave y qué queda sin proteger.
5. **Predecir una clave expuesta.** Suponé que el programa ya está corregido. El lunes le dieron a Ada un pase para `cripta`, que vence el jueves. El martes a la noche alguien copia `clave`, y nada más. El miércoles la usa. El jueves a primera hora la casa pone otra `clave`; no toca la tabla ni vuelve a mandar nada. Antes de leer «Para comparar», escribí qué da cada cosa y por qué: **(a)** el miércoles, un pase inventado para `submarino` que vence a fin de año; **(b)** el miércoles, un enlace inventado para la cuenta de Ada, con el que eligen otra contraseña; **(c)** el jueves, el pase inventado; **(d)** el jueves, el pase bueno de Ada; **(e)** el jueves, el ingreso de Ada con su contraseña, y el de quien usó el enlace. Después decí qué no se arregla con cambiar la clave. Para profundizar: ¿qué más hay que hacer?
6. **Dos tramos anteriores.** **(a)** De *Introducción a la seguridad*: para entrar a `submarino`, el mostrador pide la contraseña y el pase que la página acaba de dar por haberla escrito. El encargado dice: «Son dos factores». ¿Qué suma ese pase contra alguien que ya sabe la contraseña? **(b)** De *Lógica y matemática discreta*: ¿qué resto deja 7⁹ al dividirlo por 23? Hacelo a mano, tomando el resto en cada paso.

### Para comparar (A)

**Dato de la pregunta 5.** Es la salida de este programa, con el programa ya corregido:

```python
import os

from pases import alta, dar_enlace, dar_pase, enlace_vale, entra, pase_vale

vieja, nueva = os.urandom(32), os.urandom(32)
tabla = {}
alta(tabla, "ada", "tres velas negras")
bueno = dar_pase(vieja, "ada", "cripta", "2027-05-20")
falso = dar_pase(vieja, "ada", "submarino", "2027-12-31")
enlace_falso = dar_enlace(vieja, "ada", "2027-05-20")

print("miércoles, el pase falso:", pase_vale(vieja, falso, "2027-05-19"))
print("miércoles, el enlace falso:", enlace_vale(vieja, enlace_falso, "2027-05-19"))
alta(tabla, "ada", "la eligió otra persona")
print("jueves, el pase falso:", pase_vale(nueva, falso, "2027-05-20"))
print("jueves, el pase bueno del lunes:", pase_vale(nueva, bueno, "2027-05-20"))
print("jueves, ada con su contraseña:", entra(tabla, "ada", "tres velas negras"))
print("jueves, quien usó el enlace:", entra(tabla, "ada", "la eligió otra persona"))
```

```text
miércoles, el pase falso: True
miércoles, el enlace falso: True
jueves, el pase falso: False
jueves, el pase bueno del lunes: False
jueves, ada con su contraseña: False
jueves, quien usó el enlace: True
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestra esta salida. **Escribilo antes de seguir leyendo.**

- **Leer el programa.** Son tres. **Una:** `SALT` se crea una vez, al arrancar, y `alta` se lo pone a todas las cuentas. Es al azar y queda guardado, así que parece bien. Rompe la promesa 1: dos contraseñas iguales dejan registros iguales, y cada prueba sirve contra toda la tabla. **Dos:** `dar_pase` escribe `sala` en el pase y no la pasa a `marca`. Rompe la 2: quien pagó `cripta` escribe `submarino`, y el MAC sigue pasando. **Tres:** el pase y el enlace llevan la misma marca, con la misma clave y los mismos datos. Rompe la 3: quien fotografía un pase copia `cuenta`, `vence` y `mac`, y tiene un enlace que vale. También sirve al revés, contra la 2: a un enlace propio le agrega una sala, y tiene un pase sin pagar. Es la misma falla. Bien tomadas: una función lenta con el costo de la guía de OWASP; `compare_digest`; la clave fuera del código; `vence` adentro del MAC; o `json.dumps` de una lista, que no confunde dónde termina un dato y empieza otro. Clases 4, 7 y 8.
- **La prueba que tiene que fallar.** Una posible para cada una. Van al final de `pruebas.py`:

  ```python
  alta(tabla, "blas", "tres velas negras")
  probar("blas entra", True, entra(tabla, "blas", "tres velas negras"))
  probar("misma contraseña, mismo registro", False, tabla["ada"] == tabla["blas"])

  otra_sala = dict(pase, sala="submarino")
  probar("el pase con otra sala", False, pase_vale(clave, otra_sala, "2027-05-18"))

  con_el_pase = {"cuenta": pase["cuenta"], "vence": pase["vence"], "mac": pase["mac"]}
  probar("un pase usado como enlace", False, enlace_vale(clave, con_el_pase, "2027-05-18"))
  ```

  Los controles son que Blas entre, y que el pase y el enlace sin tocar valgan. Con el programa sin corregir, las tres dan `FALLA`:

  ```text
  bien  blas entra -> True
  FALLA misma contraseña, mismo registro -> True
  FALLA el pase con otra sala -> True
  FALLA un pase usado como enlace -> True
  ```

  No sirve probar que la contraseña equivocada se rechaza: eso ya andaba. Clase 15.
- **Corregir y comprobar.** Este es un arreglo; cambian estas funciones y sobra `SALT`:

  ```python
  def alta(tabla, cuenta, contrasena):
      salt = os.urandom(16)
      tabla[cuenta] = {"salt": salt.hex(), "resultado": lenta(contrasena, salt)}


  def marca(clave, uso, *datos):
      texto = json.dumps([uso, *datos])
      return hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest()


  def dar_pase(clave, cuenta, sala, vence):
      return {"cuenta": cuenta, "sala": sala, "vence": vence,
              "mac": marca(clave, "pase", cuenta, sala, vence)}


  def pase_vale(clave, pase, hoy):
      esperada = marca(clave, "pase", pase["cuenta"], pase["sala"], pase["vence"])
      return hmac.compare_digest(esperada, pase["mac"]) and hoy <= pase["vence"]


  def dar_enlace(clave, cuenta, vence):
      return {"cuenta": cuenta, "vence": vence, "mac": marca(clave, "enlace", cuenta, vence)}


  def enlace_vale(clave, enlace, hoy):
      esperada = marca(clave, "enlace", enlace["cuenta"], enlace["vence"])
      return hmac.compare_digest(esperada, enlace["mac"]) and hoy <= enlace["vence"]
  ```

  Con eso, las tres dan `bien`, y los controles siguen igual. Hay un detalle, y depende de por dónde empieces. Si solo agregás `sala` a la marca del pase, la prueba del enlace **también** pasa: los textos ya no coinciden, porque uno tiene un dato más. Está arreglado de casualidad. Vale, y se vuelve a romper el día que un enlace también lleve una sala. Escribir el uso adentro de la marca, o tener una clave para cada uso, lo dice a propósito. **No demuestra** que el programa sea seguro: solo que no tiene estas tres fallas, vistas así. Los registros que ya estaban en la tabla siguen con el salt de antes hasta que cada persona vuelva a entrar o cambie la contraseña. Clases 4, 8 y 15.
- **Elegir herramientas.** **(a)** Cifrado autenticado. La clave está en el mostrador y en otra copia que la dueña guarda aparte, nunca en el servidor: sin esa segunda copia, si se pierde la computadora no se abre ningún respaldo. Queda sin proteger que alguien borre las copias o devuelva una vieja, que también abre, y quien se lleve la computadora se lleva también la clave. Clases 1 y 5. Para profundizar: cifrar con la clave pública de la dueña, por ejemplo con HPKE. El mostrador cifra y no puede abrir. Clase 10. **(b)** Una firma: comprueba cualquiera con la clave pública y no puede fabricar. La pública tiene que llegarle al diario por otro camino, no al lado del récord. No dice que el récord sea cierto. **(c)** Ninguna: es público. Si preocupa que alguien cambie el papel, eso no lo arregla el cifrado. Clases 1 y 11.
- **Predecir una clave expuesta.** Con `clave` se fabrica cualquier pase y cualquier enlace: **(a)** y **(b)** valen. El arreglo del programa no lo evita, porque quien tiene la clave calcula la marca correcta para cada uso. El jueves, con otra clave, **(c)** se rechaza. También **(d)**: el programa no distingue el pase bueno del inventado, porque los dos se marcaron con la clave vieja. Hay que volver a darlos. **(e)** Ada no entra, y quien usó el enlace sí. Cambiar la clave no deshace lo que se hizo con ella. Para profundizar, lo que falta hacer: revisar qué cuentas cambiaron la contraseña desde el martes, devolvérselas a sus dueños y cerrar las sesiones abiertas. La clave no abre contraseñas: para eso habría que copiar la tabla y probar. **No demuestra** cuántos pases falsos se usaron el miércoles. Clases 4, 7 y 13.
- **Dos tramos anteriores.** **(a)** Nada. Quien sabe la contraseña entra a la página y obtiene el pase por su cuenta. Un segundo factor pide algo que no se consigue con el primero, como un código que genera el teléfono de Ada. Introducción a la seguridad, clase 5. **(b)** Da **15**. 7² = 49 deja 3; 7⁴ deja 3² = 9; 7⁸ deja 9² = 81, que deja 12; y 7⁹ es 12 · 7 = 84, que deja 15. Se puede porque, en un producto, cambiar cada número por su resto no cambia el resto final. Lógica, clase 10; la cuenta está también en la clase 9 de este tramo. Es la cuenta que hace un intercambio de Diffie-Hellman, con números enormes.

---

## Caso A2 · Variante (otro día)

Una ludoteca presta juegos. Cada familia tiene una cuenta en la página y recibe **vales** por correo. Un vale se canjea por un juego desde un formulario que está abierto a cualquiera. Los números de los vales van en orden, y en una pizarra se ve cuál fue el último.

Esto tiene que ser cierto:

- **Promesa 1.** Quien copie la tabla de cuentas puede probar pocas contraseñas por segundo en una computadora como la tuya.
- **Promesa 2.** Se canjean solo los vales que dio la ludoteca, una vez cada uno, hasta el día de `vence`, ese día incluido.
- **Promesa 3.** Un vale verdadero, vigente y sin usar se acepta. Nadie de afuera puede arruinarlo.

Lo que no es una falla: el vale lo puede usar quien lo lleve. `usados` se guarda en el disco y sigue ahí después de un reinicio; eso lo hace otro programa. Se atiende un canje por vez. Un alta con un nombre que ya existe la frena otro programa. `clave` son 32 bytes al azar y no está en el código.

`vales.py`:

```python
# vales.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import hashlib
import hmac
import json
import os


def calcular(contrasena, salt):
    return hashlib.sha256(salt + contrasena.encode()).hexdigest()


def alta(tabla, cuenta, contrasena):
    salt = os.urandom(16)
    tabla[cuenta] = {"salt": salt.hex(), "resultado": calcular(contrasena, salt)}


def entra(tabla, cuenta, contrasena):
    if cuenta not in tabla:
        return False
    registro = tabla[cuenta]
    resultado = calcular(contrasena, bytes.fromhex(registro["salt"]))
    return hmac.compare_digest(resultado, registro["resultado"])


def marca(clave, vale):
    texto = json.dumps([vale["numero"], vale["cuenta"], vale["juego"], vale["vence"]])
    return hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest()


def dar_vale(clave, numero, cuenta, juego, vence):
    vale = {"numero": numero, "cuenta": cuenta, "juego": juego, "vence": vence}
    vale["mac"] = marca(clave, vale)
    return vale


def canjear(clave, vale, usados, hoy):
    if vale["numero"] in usados:
        return "repetido"
    usados.append(vale["numero"])
    if "mac" in vale and not hmac.compare_digest(marca(clave, vale), vale["mac"]):
        return "mac"
    if hoy > vale["vence"]:
        return "vencido"
    return "acepta"
```

`pruebas.py`, con las pruebas que ya pasan:

```python
import os

from vales import alta, canjear, dar_vale, entra


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


clave = os.urandom(32)
tabla = {}
usados = []
alta(tabla, "ines", "dado de siete caras")
vale = dar_vale(clave, 61, "ines", "castillos", "2027-08-14")
probar("ines entra", True, entra(tabla, "ines", "dado de siete caras"))
probar("el vale 61", "acepta", canjear(clave, vale, usados, "2027-08-10"))
probar("el vale 61 otra vez", "repetido", canjear(clave, vale, usados, "2027-08-10"))
```

1. **Leer el programa.** Tiene más de una falla, y no te decimos cuántas. Para cada una: qué línea la causa, qué promesa rompe y qué haría alguien para aprovecharla sin adivinar `clave`. Nombrá también una decisión bien tomada y qué evita.
2. **La prueba que tiene que fallar.** Antes de tocar `vales.py`, escribí una prueba por cada falla, con su control. Si alguna no se ve comparando resultados, decí qué línea la delata y qué medirías. Anotá qué daría un programa bien hecho y qué creés que da este.
3. **Corregir y comprobar.** Corré tus pruebas, corregí el programa y corrélas otra vez. Compará con lo que habías escrito. ¿Importa el orden en que `canjear` hace sus controles? ¿Qué no demuestra que ahora todas pasen?
4. **Elegir herramientas.** La ludoteca pide tres cosas más. **(a)** Un carnet en el teléfono, que comprueban otras cuarenta ludotecas. Ninguna tiene que poder fabricarlos. **(b)** Notas sobre las familias, por ejemplo una alergia, que escriben y leen las tres personas del equipo; no importa cuál escribió cada una. Se guardan en una carpeta donde entra más gente. **(c)** Los manuales de los juegos, que son públicos, se copian a pendrives para regalar. Preocupa que alguno se copie mal. Para cada una: contra quién es, qué herramienta usás, quién tiene cada clave si hay alguna y qué queda sin proteger.
5. **Predecir una clave expuesta.** La ludoteca abre dos locales, `centro` y `puerto`. Guarda un secreto en la oficina, la **maestra**, y de ahí saca una clave para cada local, con un texto que dice el uso, como `vales/1/centro`. El programa ya está corregido. Se llevan la tableta de `centro`, con la clave de `centro` adentro. Antes de leer «Para comparar», escribí qué da cada cosa y por qué: **(a)** un vale inventado con esa clave, en `centro`; **(b)** el mismo, en `puerto`; **(c)** el mismo, en `centro`, cuando la oficina pasa ese local a `vales/2/centro`; **(d)** lo que pasaría si se hubieran llevado la maestra, después de pasar a `vales/2/centro`. Después decí qué pasa con los vales verdaderos de `centro` que estaban sin usar.
6. **Dos tramos anteriores.** **(a)** De *Resolución de problemas y programación*: sin correrlo, decí qué muestra este programa, cuál de los dos números es la cantidad de vales distintos y qué daría con una lista vacía.

   ```python
   def contar(numeros):
       vistos = []
       distintos = 0
       for numero in numeros:
           if numero not in vistos:
               distintos = distintos + 1
           vistos.append(numero)
       return distintos, len(vistos)


   print(contar([12, 15, 12, 12, 18]))
   ```

   **(b)** De *Introducción a la seguridad*: ¿qué propiedad se pierde primero si alguien aprovecha cada falla que encontraste: confidencialidad, integridad o disponibilidad?

### Para comparar (A2)

**Dato de la pregunta 5.** Es la salida de este programa. Acá HMAC con la maestra hace de función para derivar; en un sistema de verdad se usa HKDF, de la biblioteca:

```python
import hashlib
import hmac
import os

from vales import canjear, dar_vale


def derivar(secreto, uso):
    return hmac.new(secreto, uso.encode(), hashlib.sha256).digest()


maestra = os.urandom(32)
centro = derivar(maestra, "vales/1/centro")
puerto = derivar(maestra, "vales/1/puerto")
falso = dar_vale(centro, 90, "nadie", "castillos", "2027-08-14")
print("el falso, en centro:", canjear(centro, falso, [], "2027-08-10"))
print("el falso, en puerto:", canjear(puerto, falso, [], "2027-08-10"))

centro_2 = derivar(maestra, "vales/2/centro")
print("el falso, en centro, con la clave 2:", canjear(centro_2, falso, [], "2027-08-10"))

con_la_maestra = dar_vale(derivar(maestra, "vales/2/centro"), 91, "nadie", "piratas", "2027-08-14")
print("si copiaron la maestra:", canjear(centro_2, con_la_maestra, [], "2027-08-10"))
```

```text
el falso, en centro: acepta
el falso, en puerto: mac
el falso, en centro, con la clave 2: mac
si copiaron la maestra: acepta
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestra esta salida. **Escribilo antes de seguir leyendo.**

- **Leer el programa.** Son tres. **Una:** `calcular` usa SHA-256, que es rápida. El salt por cuenta está bien y no alcanza. Rompe la promesa 1. **Dos:** `if "mac" in vale and not …` comprueba la marca solo si viene. Rompe la 2: alguien manda un vale sin ese campo, y pasa. **Tres:** `usados.append` está antes de comprobar la marca. Rompe la 3: alguien mira la pizarra, manda un 63 con cualquier marca y, aunque se lo rechacen, el 63 verdadero ya figura como usado. Bien tomadas: un salt al azar por cuenta; `compare_digest`; que la marca cubra los cuatro campos; o que haya un número para no canjear dos veces. Clases 4 y 7.
- **La prueba que tiene que fallar.** Las dos de `canjear` se ven comparando resultados:

  ```python
  sin_mac = {"numero": 62, "cuenta": "ines", "juego": "castillos", "vence": "2027-08-14"}
  probar("un vale inventado, sin mac", "mac", canjear(clave, sin_mac, usados, "2027-08-10"))

  bueno = dar_vale(clave, 63, "ines", "piratas", "2027-08-14")
  falso = dict(bueno, mac="00" * 32)
  probar("un 63 falso", "mac", canjear(clave, falso, usados, "2027-08-10"))
  probar("después, el 63 verdadero", "acepta", canjear(clave, bueno, usados, "2027-08-10"))
  ```

  ```text
  FALLA un vale inventado, sin mac -> acepta
  bien  un 63 falso -> mac
  FALLA después, el 63 verdadero -> repetido
  ```

  La última espera un **acepta**: una prueba que tiene que fallar no es siempre un rechazo que falta. La de la función rápida no se ve así: con cualquiera de las dos, la contraseña correcta entra y la errada no. La delata la línea `hashlib.sha256(…)`. Se puede medir:

  ```python
  import os
  import time

  from vales import calcular

  salt = os.urandom(16)
  inicio = time.perf_counter()
  cuantos = 0
  while time.perf_counter() - inicio < 2:
      calcular(str(cuantos), salt)
      cuantos = cuantos + 1
  print(round(cuantos / (time.perf_counter() - inicio), 1), "por segundo")
  ```

  En un servidor de GitHub dio algo más de un millón por segundo antes, y 2,5 después. En tu computadora va a dar otra cosa: importa cuántas veces menos es. Clases 7 y 15.
- **Corregir y comprobar.** Este es un arreglo:

  ```python
  def calcular(contrasena, salt):
      return hashlib.scrypt(contrasena.encode(), salt=salt, n=2**17, r=8, p=1,
                            maxmem=256 * 1024 * 1024, dklen=32).hex()


  def canjear(clave, vale, usados, hoy):
      if "mac" not in vale or not hmac.compare_digest(marca(clave, vale), vale["mac"]):
          return "mac"
      if hoy > vale["vence"]:
          return "vencido"
      if vale["numero"] in usados:
          return "repetido"
      usados.append(vale["numero"])
      return "acepta"
  ```

  También vale Argon2id, u otra combinación de la guía de OWASP. Con eso todas dan `bien`. El orden importa: la marca se comprueba **antes** de creerle al número, y el número se anota **recién al aceptar**. Entre mirar si venció y mirar si está repetido, el orden no cambia nada. Cada falla de `canjear` necesita su cambio. Si solo movés `usados.append`, la prueba del 63 pasa y la promesa 3 sigue rota: alguien manda el 63 sin `mac`, se lo aceptan y el verdadero queda usado. Si solo exigís la marca, un 63 falso sigue gastando el número. **No demuestra** que las contraseñas ya guardadas estén mejor: esos registros siguen con SHA-256, y con la función nueva no coinciden. Hay que guardar con qué se hizo cada uno y pasarlo cuando la persona entra. Clases 4, 7 y 15.
- **Elegir herramientas.** **(a)** Una firma: la ludoteca firma, y las cuarenta comprueban con la pública. Con un MAC, cada una tendría una clave con la que también fabrica. Queda sin proteger que alguien muestre la captura del carnet de otra persona. **(b)** Cifrado autenticado, como AES-GCM, con la clave fuera de esa carpeta y el nombre de la familia como dato asociado, para que nadie cambie una nota de lugar. No hace falta clave pública: escriben y leen las mismas personas. No dice cuál de las tres escribió, ni avisa si borran una nota. **(c)** Un hash: lo que preocupa es una falla, no alguien que quiera engañar. Tiene que estar en un lugar que no falle junto con el pendrive, como la página o la tapa impresa. No sirve contra quien pueda cambiar las dos cosas. Una firma también lo haría notar, y suma una clave para cuidar que el pedido no necesita. Clases 1, 3, 5 y 11.
- **Predecir una clave expuesta.** **(a)** Pasa: es la clave de ese local. **(b)** Se rechaza: `puerto` tiene otra, y de una derivada no se saca ni la maestra ni la otra. **(c)** Se rechaza: cambió la clave de `centro`. **(d)** Pasa: con la maestra se calcula también la versión 2, porque el texto del uso no es secreto. Ahí hace falta otra maestra, y cambian los dos locales. Los vales verdaderos de `centro` que estaban sin usar también dejan de pasar con la clave 2: hay que mandarlos de nuevo. **No demuestra** cuántos vales inventados se canjearon antes de cambiar la clave. Clases 8 y 13.
- **Dos tramos anteriores.** **(a)** Muestra `(3, 5)`. El 3 cuenta los distintos: 12, 15 y 18. El 5 es cuántos números se anotaron, con los repetidos. Con una lista vacía da `(0, 0)`: el bucle no da ninguna vuelta. Es un buen caso para probar siempre. Resolución de problemas y programación, clases 10 y 12. Para profundizar: clase 14. **(b)** Con la tabla y una función rápida, alguien se entera de contraseñas: **confidencialidad**. Con un vale inventado entra un dato falso como si fuera de la ludoteca: **integridad**. Con el número quemado, una familia no puede usar un vale que es suyo: **disponibilidad**. Vale otra respuesta si la justificás con lo que pasa en el caso. Introducción a la seguridad, clase 1.

---

## Caso B · El mínimo de cada lote

Una casa de subastas acuerda con cada dueño un precio **mínimo**. Es secreto hasta la venta: si se conoce, nadie ofrece más. Los mínimos se guardan cifrados en un disco compartido, donde leen y escriben muchas personas. Se cambian con órdenes firmadas.

Esto tiene que ser cierto:

- **Promesa 1.** Un mínimo lo lee solo la oficina, también después de cambiarlo.
- **Promesa 2.** Pedir el lote 7 da lo que se guardó para el 7, o un rechazo.
- **Promesa 3.** Cambia un mínimo solo quien tiene el permiso `precio`, con una orden vigente que se cumple una vez. `vence` incluye ese día.

Lo que no es una falla: `clave`, `personas` y `usadas` están en la computadora de la oficina, fuera del disco, y se guardan bien. Un solo programa recibe órdenes, de a una, y no se corta por la mitad. Los números de orden no se repiten en toda la casa. Que alguien vuelva a poner una fila vieja **del mismo lote** lo controla otro programa.

`lotes.py`:

```python
# lotes.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import json
import os

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USO = b"subasta/precio/v1"


def guardar(tabla, clave, lote, texto):
    nonce = lote.to_bytes(12, "big")
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), str(lote).encode())
    tabla[lote] = {"lote": lote, "nonce": nonce.hex(), "cifrado": cifrado.hex()}


def leer(tabla, clave, lote):
    fila = tabla[lote]
    nonce = bytes.fromhex(fila["nonce"])
    cifrado = bytes.fromhex(fila["cifrado"])
    asociado = str(fila["lote"]).encode()
    return AESGCM(clave).decrypt(nonce, cifrado, asociado).decode()


def firmar(privada, quien, orden):
    texto = json.dumps(orden)
    return {"texto": texto, "quien": quien, "firma": privada.sign(texto.encode(), USO).hex()}


def aplicar(tabla, clave, envio, personas, usadas, hoy):
    if envio["quien"] not in personas:
        return "persona"
    persona = personas[envio["quien"]]
    try:
        persona["publica"].verify(bytes.fromhex(envio["firma"]), envio["texto"].encode(), USO)
    except InvalidSignature:
        return "firma"
    orden = json.loads(envio["texto"])
    if hoy > orden["vence"]:
        return "vencida"
    if orden["numero"] in usadas:
        return "repetida"
    guardar(tabla, clave, orden["lote"], orden["texto"])
    usadas.append(orden["numero"])
    return "acepta"
```

`pruebas.py`, con las pruebas que ya pasan:

```python
import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from lotes import aplicar, firmar, guardar, leer


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


def leer_o_rechazo(tabla, clave, lote):
    try:
        return leer(tabla, clave, lote)
    except InvalidTag:
        return "RECHAZO"


clave = os.urandom(32)
rocio, teo = MLDSA65PrivateKey.generate(), MLDSA65PrivateKey.generate()
personas = {
    "rocio": {"publica": rocio.public_key(), "puede": ["precio"]},
    "teo": {"publica": teo.public_key(), "puede": ["traslado"]},
}
tabla, usadas = {}, []
guardar(tabla, clave, 7, "minimo=1250")
guardar(tabla, clave, 8, "minimo=3900")
probar("leer el 7", "minimo=1250", leer_o_rechazo(tabla, clave, 7))
orden = {"numero": 1, "lote": 7, "texto": "minimo=1490", "vence": "2027-04-09"}
probar("una orden de rocio", "acepta",
       aplicar(tabla, clave, firmar(rocio, "rocio", orden), personas, usadas, "2027-04-07"))
probar("leer el 7 cambiado", "minimo=1490", leer_o_rechazo(tabla, clave, 7))
```

1. **Leer el programa.** Tiene más de una falla, y no te decimos cuántas. Para cada una: qué línea la causa, qué promesa rompe y qué haría alguien para aprovecharla sin adivinar ninguna clave. Nombrá también una decisión bien tomada y qué evita.
2. **La prueba que tiene que fallar.** Antes de tocar `lotes.py`, escribí una prueba por cada falla, con su control. Anotá qué daría un programa bien hecho y qué creés que da este.
3. **Corregir y comprobar.** Corré tus pruebas, corregí el programa y corrélas otra vez. Compará con lo que habías escrito. ¿Las fallas son independientes, o algún arreglo cambia el resultado de otra prueba? ¿Qué no demuestra que ahora todas pasen?
4. **Elegir herramientas.** La casa pide tres cosas más. **(a)** El catálogo se copia en muchas páginas, y ya circuló uno con lotes inventados. Quien lo baje tiene que poder comprobar que es de la casa. **(b)** Sesenta vendedores mandan desde su casa los datos de su cuenta bancaria. Los tiene que leer solo la oficina, y nunca acordaron una clave. **(c)** Dos programas de la propia casa se hablan por la red del salón: uno le dice al cartel el precio que va ganando, que todos ven. Nadie de la red tiene que poder cambiarlo ni repetir uno viejo. Para cada una: contra quién es, qué herramienta usás, quién tiene cada clave y qué queda sin proteger.
5. **Predecir un nonce repetido.** Alguien copió el disco el lunes y otra vez el viernes, con el programa **sin corregir**. No tiene la clave. Sabe que todos los textos son `minimo=` y cuatro dígitos. Entre los dos días cambiaron los mínimos del 7 y del 9. Sabe además que el lunes el 7 decía `minimo=1250`, porque se lo escuchó al martillero. Del 9 no sabe ningún valor. Antes de leer «Para comparar», escribí qué puede averiguar y por qué: **(a)** del 7, el viernes; **(b)** del 9; **(c)** de la clave, y si podría hacer algo más que leer. El sábado corrigen el programa y vuelven a guardar los dos lotes con la misma clave. **(d)** ¿Qué cambia si alguien copia el disco el domingo? ¿Alcanza con eso?
6. **Dos tramos anteriores.** **(a)** De *Lógica y matemática discreta*: ¿qué resto deja 5¹¹ al dividirlo por 31? Hacelo a mano y buscá un atajo. **(b)** De *Resolución de problemas y programación*: sin correrlo, decí qué muestra este programa. Después explicá cómo te podría engañar en una prueba que compara el antes y el después.

   ```python
   lunes = {"lote": 7, "minimo": 1250}
   viernes = lunes
   viernes["minimo"] = 1490
   print(lunes["minimo"], lunes == viernes)
   ```

### Para comparar (B)

**Dato de la pregunta 5.** Es la salida de este programa, que combina con XOR los textos cifrados de los dos días. Los bytes cifrados cambian en cada corrida; lo que muestra, no:

```python
import os

from lotes import guardar


def combinar(uno, otro):
    return bytes(a ^ b for a, b in zip(uno, otro))


clave = os.urandom(32)
lunes, viernes = {}, {}
guardar(lunes, clave, 7, "minimo=1250")
guardar(viernes, clave, 7, "minimo=1490")
guardar(lunes, clave, 9, "minimo=2075")
guardar(viernes, clave, 9, "minimo=2875")
for lote, conocido in [(7, b"minimo=1250"), (9, None)]:
    uno = bytes.fromhex(lunes[lote]["cifrado"])[:11]
    otro = bytes.fromhex(viernes[lote]["cifrado"])[:11]
    juntos = combinar(uno, otro)
    print("lote", lote, "combinados:", juntos.hex(" "))
    if conocido:
        print("lote", lote, "con el texto del lunes:", combinar(juntos, conocido))
```

```text
lote 7 combinados: 00 00 00 00 00 00 00 00 06 0c 00
lote 7 con el texto del lunes: b'minimo=1490'
lote 9 combinados: 00 00 00 00 00 00 00 00 08 00 00
```

Con el programa corregido, el mismo programa no saca nada. Esto cambia en cada corrida:

```text
lote 7 combinados: e4 18 f9 68 02 c5 8f 7b 65 5c 90
lote 7 con el texto del lunes: b'\x89q\x97\x01o\xaa\xb2JWi\xa0'
lote 9 combinados: 5c a3 e8 b6 8c e0 14 f6 54 c2 a8
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estas salidas. **Escribilo antes de seguir leyendo.**

- **Leer el programa.** Son tres. **Una:** `nonce = lote.to_bytes(12, "big")`. Cada lote tiene su número, así que parece que no se repite. Pero al cambiar un mínimo se cifra otro texto con la misma clave y el mismo nonce. Rompe la promesa 1. **Dos:** `leer` arma el dato asociado con `fila["lote"]`, que sale del disco. Si alguien pone la fila del 8 en el lugar del 7, el dato coincide consigo mismo y abre. Rompe la 2; también vale decir la 3, porque el 7 quedó con otro mínimo sin ninguna orden. **Tres:** `aplicar` comprueba que la firma sea de alguien de `personas` y no mira `puede`. Teo, que organiza los traslados, cambia un precio con su propia clave. Rompe la 3. Bien tomadas: cifrado autenticado; la pública sale de `personas` y no del mensaje; la firma lleva un uso (`USO`); se comprueba la firma antes de leer la orden; o el número se anota recién al aceptar. Clases 5, 6 y 11.
- **La prueba que tiene que fallar.** Una posible para cada una:

  ```python
  antes = tabla[7]["nonce"]
  guardar(tabla, clave, 7, "minimo=1600")
  probar("otro precio, mismo nonce", False, tabla[7]["nonce"] == antes)

  mezclada = {7: tabla[8], 8: tabla[7]}
  probar("leer el 8 sin mezclar", "minimo=3900", leer_o_rechazo(tabla, clave, 8))
  probar("leer el 7 con la fila del 8", "RECHAZO", leer_o_rechazo(mezclada, clave, 7))

  orden = {"numero": 2, "lote": 8, "texto": "minimo=0010", "vence": "2027-04-09"}
  probar("una orden de teo", "permiso",
         aplicar(tabla, clave, firmar(teo, "teo", orden), personas, usadas, "2027-04-07"))
  probar("el 8 sigue igual", "minimo=3900", leer_o_rechazo(tabla, clave, 8))
  ```

  ```text
  FALLA otro precio, mismo nonce -> True
  bien  leer el 8 sin mezclar -> minimo=3900
  FALLA leer el 7 con la fila del 8 -> minimo=3900
  FALLA una orden de teo -> acepta
  FALLA el 8 sigue igual -> minimo=0010
  ```

  Los controles son que el 8 abra sin mezclar y que una orden de Rocío se acepte. Si tu prueba del nonce compara los textos cifrados y no los nonces, fijate que hoy también dan distinto: el texto cambió. Esa prueba pasa y no ve la falla. Clases 6 y 15.
- **Corregir y comprobar.** Este es un arreglo:

  ```python
  def guardar(tabla, clave, lote, texto):
      nonce = os.urandom(12)
      cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), str(lote).encode())
      tabla[lote] = {"nonce": nonce.hex(), "cifrado": cifrado.hex()}


  def leer(tabla, clave, lote):
      fila = tabla[lote]
      nonce = bytes.fromhex(fila["nonce"])
      cifrado = bytes.fromhex(fila["cifrado"])
      return AESGCM(clave).decrypt(nonce, cifrado, str(lote).encode()).decode()


  # en aplicar, después de comprobar la firma:
      if "precio" not in persona["puede"]:
          return "permiso"
  ```

  Con eso todas dan `bien`. Las tres fallas son independientes: cada arreglo cambia solo su prueba. La última línea, «el 8 sigue igual», acompaña al arreglo del permiso, porque mide lo mismo de otra manera. Un contador por clave, guardado antes de usarse, también sirve para el nonce; lote y número de versión, si la versión no vuelve atrás, también. **No demuestra** que lo que ya se copió esté protegido, ni que una fila vieja del mismo lote se note. Clases 5, 6 y 15.
- **Elegir herramientas.** **(a)** Una firma: comprueba cualquiera, y solo la casa firma. La clave pública tiene que venir de un lugar que no maneje quien copia el catálogo. No dice que las fotos sean ciertas ni que sea el último catálogo, salvo que lleve fecha. **(b)** Cifrar con la clave **pública** de la oficina, por ejemplo con HPKE. No hace falta acordar nada antes. Cada vendedor tiene que comprobar que la clave es de la oficina. No dice quién mandó los datos: cualquiera puede mandar una cuenta falsa a nombre de otro, y hay que confirmarlo por otro camino. **(c)** Un MAC, como HMAC, con una clave que tienen los dos programas, y un número o una hora adentro para que no se repita un precio viejo. No hace falta cifrar, porque el precio está a la vista. Una firma también sirve si el cartel no es de confianza. No evita que alguien corte la red. Clases 1, 4, 10 y 11.
- **Predecir un nonce repetido.** **(a)** El mínimo entero del viernes, que en este ejemplo es `1490`. Con el mismo nonce, la secuencia que se combina con el texto es la misma. Al combinar los dos cifrados desaparece, y queda un texto combinado con el otro. Con el que conoce, saca el que no. **(b)** No lee ninguno, y se entera de bastante. Todo da cero menos el segundo dígito: los otros tres no cambiaron. Ese lugar da `08`, así que los dos dígitos son 0 y 8, o 1 y 9. **(c)** De la clave no averigua nada: AES no se rompió. Pero puede preparar filas falsas que abran, porque con AES-GCM repetir el nonce también arruina el control de los cambios. **(d)** Lo guardado el sábado lleva otro nonce, así que combinarlo con lo anterior da ruido. No alcanza. Lo que copió el lunes y el viernes ya lo tiene, y los mínimos que averiguó hay que darlos por conocidos. Y como puede fabricar filas para **esa clave**, hay que cambiarla y volver a cifrar todos los lotes. Clase 6.
- **Dos tramos anteriores.** **(a)** Da **25**. 5³ = 125 = 31 · 4 + 1, así que deja 1. Entonces 5⁹ también deja 1, y 5¹¹ = 5⁹ · 5² deja 25. Sin el atajo: 5² deja 25, 5⁴ deja 5, 5⁸ deja 25, y 25 · 25 · 5 = 3125 deja 25. Lógica, clase 10. **(b)** Muestra `1490 True`. `viernes = lunes` no copia: son dos nombres para el mismo diccionario. En una prueba, si guardás `antes = tabla` y después cambiás `tabla`, `antes` cambió también. La comparación va a decir que nada cambió. Hay que guardar el valor, como hace la referencia con `antes = tabla[7]["nonce"]`, o copiar con `dict(…)`. Resolución de problemas y programación, clases 12 y 13.

---

## Caso B2 · Variante (otro día)

Un funicular graba cada viaje. La cabina lo guarda en **partes**, una por maniobra, en una carpeta compartida. Si hay un accidente, la grabación dice qué pasó y en qué orden. La cabina, la oficina y el taller que repara los frenos comparten `clave`, porque los tres tienen que leer. La cabina tiene además su propia clave para firmar, y la oficina ya tiene la pública, que recibió por un camino de confianza.

Esto tiene que ser cierto:

- **Promesa 1.** Las grabaciones las leen solo la cabina, la oficina y el taller.
- **Promesa 2.** Abrir un viaje da todas sus partes, en el orden en que se grabaron, o un rechazo.
- **Promesa 3.** Lo que se abre como un viaje lo grabó la cabina. Nadie más puede escribirlo, tampoco el taller.

Lo que no es una falla: en la carpeta escriben muchas personas. Que falte un viaje **entero** lo controla una lista aparte. La cabina cierra cada viaje una sola vez. Cualquier texto de rechazo sirve: `abrir` devuelve una lista si abre y un motivo si no.

`viajes.py`:

```python
# viajes.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import json
import os

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USO = b"funicular/viaje/v1"


def cifrar(clave, viaje, texto):
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), viaje.encode())
    return {"nonce": nonce.hex(), "cifrado": cifrado.hex()}


def cerrar(clave, privada, viaje, textos):
    partes = [cifrar(clave, viaje, texto) for texto in textos]
    acta = json.dumps({"viaje": viaje, "partes": len(partes)})
    return {"acta": acta, "firma": privada.sign(acta.encode(), USO).hex(), "partes": partes}


def abrir(clave, publica, viaje, paquete):
    try:
        publica.verify(bytes.fromhex(paquete["firma"]), paquete["acta"].encode(), USO)
    except InvalidSignature:
        return "firma"
    acta = json.loads(paquete["acta"])
    if acta["viaje"] != viaje:
        return "viaje"
    textos = []
    for parte in paquete["partes"]:
        nonce, cifrado = bytes.fromhex(parte["nonce"]), bytes.fromhex(parte["cifrado"])
        try:
            textos.append(AESGCM(clave).decrypt(nonce, cifrado, viaje.encode()).decode())
        except InvalidTag:
            return "no abre"
    return textos
```

`pruebas.py`, con las pruebas que ya pasan:

```python
import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from viajes import abrir, cerrar, cifrar


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


def rechaza(resultado):
    return isinstance(resultado, str)


clave = os.urandom(32)
cabina = MLDSA65PrivateKey.generate()
publica = cabina.public_key()
textos = ["sale", "freno 1", "freno 2", "llega"]
paquete = cerrar(clave, cabina, "viaje-52", textos)
probar("el viaje entero", textos, abrir(clave, publica, "viaje-52", paquete))
probar("pedido como otro viaje", True, rechaza(abrir(clave, publica, "viaje-53", paquete)))
```

1. **Leer el programa.** Tiene más de una falla, y no te decimos cuántas. Para cada una: qué línea la causa o qué falta, qué promesa rompe y qué haría alguien para aprovecharla sin adivinar ninguna clave. Fijate quién tiene cada una. Nombrá también una decisión bien tomada y qué evita.
2. **La prueba que tiene que fallar.** Antes de tocar `viajes.py`, escribí una prueba por cada falla, con su control. Anotá qué daría un programa bien hecho y qué creés que da este.
3. **Corregir y comprobar.** Antes de corregir, escribí un plan: qué cambio arregla qué prueba. Después corré, corregí y corré otra vez. ¿Cuántos cambios hicieron falta? ¿Qué no demuestra que ahora todas pasen?
4. **Elegir herramientas.** El funicular pide tres cosas más. **(a)** Un sensor del freno le manda a la cabina, varias veces por segundo, si está puesto. Los dos equipos son del funicular. Nadie tiene que poder inventar un aviso ni repetir uno viejo. **(b)** La página dice si hoy hay servicio. Los hoteles de la zona quieren comprobar que el aviso es del funicular. **(c)** Treinta operadores entran al sistema con contraseña. Si alguien copia la tabla, no tiene que poder leerlas. Para cada una: contra quién es, qué herramienta usás, quién tiene cada clave si hay alguna y qué queda sin proteger.
5. **Predecir dos claves expuestas.** El programa ya está corregido. Hay dos claves para cuidar: `clave`, que tienen los tres, y la privada con la que firma la cabina. Antes de leer «Para comparar», escribí qué da cada cosa y por qué, si alguien que entra a la carpeta consiguió: **(a)** solo `clave`, y quiere leer el viaje 52; **(b)** solo `clave`, y arma un viaje 52 falso; **(c)** solo la privada de la cabina, y arma uno falso con textos que inventa; **(d)** las dos, y arma uno falso. Después la cabina cambia su par de claves y la oficina pone la pública nueva **en lugar** de la vieja. ¿Qué da **(e)** el falso de (d)? ¿Y **(f)** el viaje 52 verdadero, grabado antes? Decí qué harías con (f).
6. **Dos tramos anteriores.** **(a)** De *Lógica y matemática discreta*: con el programa corregido se cumple esto: «si alguien cambió una parte, abrir da un rechazo». Nadie copió ninguna clave. El viaje 60 abre. El viaje 61 da un rechazo. ¿Qué se puede concluir de cada uno sobre si alguien cambió una parte? **(b)** De *Introducción a la seguridad*: el taller necesita solo lo que dicen los frenos, y con `clave` escucha todo lo que se habla en la cabina. ¿Qué principio no se cumple, qué cambiarías y con qué prueba mostrarías que el permiso quedó del tamaño justo?

### Para comparar (B2)

**Dato de la pregunta 5.** Es la salida de este programa, con el programa ya corregido:

```python
import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from viajes import abrir, cerrar

clave, inventada = os.urandom(32), os.urandom(32)
cabina, propia, cabina_nueva = (MLDSA65PrivateKey.generate() for _ in range(3))
publica = cabina.public_key()
bueno = cerrar(clave, cabina, "viaje-52", ["sale", "llega"])

print("a. lee con la clave de cifrado:", abrir(clave, publica, "viaje-52", bueno))
falso = cerrar(clave, propia, "viaje-52", ["todo bien"])
print("b. falso, solo con la de cifrado:", abrir(clave, publica, "viaje-52", falso))
falso = cerrar(inventada, cabina, "viaje-52", ["todo bien"])
print("c. falso, solo con la de firma:", abrir(clave, publica, "viaje-52", falso))
falso = cerrar(clave, cabina, "viaje-52", ["todo bien"])
print("d. falso, con las dos:", abrir(clave, publica, "viaje-52", falso))
nueva = cabina_nueva.public_key()
print("e. el mismo falso, con la pública nueva:", abrir(clave, nueva, "viaje-52", falso))
print("f. el viaje bueno, con la pública nueva:", abrir(clave, nueva, "viaje-52", bueno))
```

```text
a. lee con la clave de cifrado: ['sale', 'llega']
b. falso, solo con la de cifrado: firma
c. falso, solo con la de firma: no abre
d. falso, con las dos: ['todo bien']
e. el mismo falso, con la pública nueva: firma
f. el viaje bueno, con la pública nueva: firma
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestra esta salida. **Escribilo antes de seguir leyendo.**

- **Leer el programa.** Son tres, y las tres salen de lo mismo: el acta firmada no dice nada del contenido. **Una:** el acta trae cuántas partes hay, y `abrir` no lo mira. Alguien borra la última y el viaje abre sin ella. **Dos:** el dato asociado es solo el viaje, así que cada parte vale en cualquier lugar. Alguien cambia dos de orden. Las dos rompen la promesa 2, y para ninguna hace falta una clave. Vale contarlas como una sola. **Tres:** la firma cubre el nombre del viaje y la cantidad, no las partes. El taller tiene `clave`: cifra una parte nueva y deja el acta verdadera. AES-GCM dice que la escribió alguien con la clave, y son tres. Rompe la 3. Bien tomadas: un nonce al azar por parte; el viaje como dato asociado, tomado de lo que se pide; la pública no viene en el paquete; o un rechazo que no entrega las partes que sí abrieron. Clases 4, 5 y 11.
- **La prueba que tiene que fallar.** Una posible para cada una:

  ```python
  p = paquete["partes"]
  sin_la_ultima = dict(paquete, partes=p[:-1])
  probar("falta la última parte", True, rechaza(abrir(clave, publica, "viaje-52", sin_la_ultima)))

  en_otro_orden = dict(paquete, partes=[p[0], p[2], p[1], p[3]])
  probar("dos partes cambiadas de lugar", True, rechaza(abrir(clave, publica, "viaje-52", en_otro_orden)))

  otra = cifrar(clave, "viaje-52", "freno sin uso")
  del_taller = dict(paquete, partes=[p[0], otra, p[2], p[3]])
  probar("una parte escrita por el taller", True, rechaza(abrir(clave, publica, "viaje-52", del_taller)))
  ```

  ```text
  FALLA falta la última parte -> False
  FALLA dos partes cambiadas de lugar -> False
  FALLA una parte escrita por el taller -> False
  ```

  El control es el viaje entero, que ya estaba. Un byte cambiado no sirve para ver estas fallas: AES-GCM lo rechaza hoy. Si probaste sacar la última parte y cambiar el orden **a la vez**, separalas: con las dos juntas no sabés cuál se nota. Clases 5 y 15.
- **Corregir y comprobar.** Alcanza con **un** cambio: que el acta firmada lleve el hash de todas las partes, en orden.

  ```python
  import hashlib


  def huella(partes):
      return hashlib.sha256(json.dumps(partes).encode()).hexdigest()


  # en cerrar, la línea de acta queda así:
      acta = json.dumps({"viaje": viaje, "huella": huella(partes)})

  # en abrir, después de mirar el viaje:
      if huella(paquete["partes"]) != acta["huella"]:
          return "partes"
  ```

  Con eso las tres dan `bien`. Otro camino es poner el lugar y el total en el dato asociado de cada parte. Arregla las dos primeras, y no la tercera: el taller tiene `clave` y arma ese dato igual que la cabina. Lo que separa a la cabina del taller es la firma, así que tiene que cubrir el contenido. Firmar cada parte con su viaje, su lugar y el total también sirve. **No demuestra** que la cabina haya grabado la verdad, ni quién leyó una grabación. Clases 3, 11 y 15.
- **Elegir herramientas.** **(a)** Un MAC, como HMAC, con una clave que tienen el sensor y la cabina, y un número que crece adentro de lo autenticado. La cabina rechaza uno que ya pasó. Una firma también funciona; acá los dos son del mismo dueño y alcanza con la clave compartida. No dice que el freno esté puesto: si el sensor falla, el aviso falso va bien autenticado. Tampoco evita que corten los avisos: la cabina tiene que tratar el silencio como un problema. **(b)** Una firma, con la fecha adentro, y ningún cifrado: el aviso es público. Los hoteles necesitan la clave pública por otro camino. No avisa si alguien muestra el aviso de ayer, salvo que miren la fecha. **(c)** Una función lenta hecha para contraseñas, como Argon2id, con un salt por cuenta. No hay ninguna clave para abrirlas: solo se pueden comprobar. No protege una contraseña que está entre las primeras de cualquier lista. Clases 1, 4, 7 y 11.
- **Predecir dos claves expuestas.** **(a)** Lee: `clave` es lo único que hace falta para abrir las partes. **(b)** Se rechaza por la firma. **(c)** La firma pasa y las partes no abren: se cifraron con otra clave. Con la privada sola no escribe textos nuevos, pero sí hace daño: saca o cambia de lugar partes verdaderas, firma un acta nueva, y eso abre. **(d)** Con las dos, el falso pasa. **(e)** Con la pública nueva, se rechaza. **(f)** También se rechaza el verdadero: se firmó con la clave vieja. No hay que borrar la pública anterior: se guarda aparte, para comprobar lo viejo, y no autoriza nada nuevo. Pero si la privada se copió, que una grabación pase con la pública vieja ya no dice quién la hizo. Sirve lo que la oficina haya anotado **antes** de la copia, por ejemplo el hash de cada viaje con el día en que lo recibió. Cambiar la firma tampoco cambia `clave`: quien la tiene sigue leyendo. **No demuestra** qué grabaciones se falsificaron. Clases 11, 12 y 13.
- **Dos tramos anteriores.** **(a)** Del 60: nadie cambió una parte. Si alguien la hubiera cambiado, habría un rechazo, y no lo hubo. Del 61, nada seguro: pudo ser un cambio, y también un archivo dañado, otra clave o la pública equivocada. La regla no dice que un cambio sea la única causa de un rechazo. Lógica, clase 2. **(b)** El de **privilegio mínimo**. Por ejemplo, cifrar las partes del freno con una clave y las voces con otra, y darle al taller solo la primera. Las dos se pueden derivar de un secreto que el taller no tiene. La prueba tiene dos mitades: el taller abre lo del freno, y lo demás se le rechaza. Con una sola mitad no alcanza. Introducción a la seguridad, clase 14.
