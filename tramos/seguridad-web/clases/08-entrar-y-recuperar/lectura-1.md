# Dos respuestas que tendrían que ser iguales

## Una ayuda que cuenta de más

Caso ficticio, el mismo de toda la clase. Un taller repara teléfonos y cada cliente entra a ver su reparación con un nombre y una contraseña. La página trata de ayudar:

- Si el nombre no está, dice «Esa cuenta no existe».
- Si está y la contraseña no coincide, dice «La clave no es correcta».

Quien se equivocó sabe qué corregir. Pero cualquiera puede escribir el nombre de otra persona, poner cualquier cosa como clave y leer la respuesta. Sin entrar, averigua **quién tiene cuenta**. Se llama **enumeración de cuentas** (*account enumeration*).

En un taller parece poco. Pensalo en un consultorio o en un grupo de ayuda: ahí, tener cuenta ya es un dato privado. Y en cualquier sitio sirve como primer paso: con una lista de cuentas reales, quien quiere adivinar contraseñas no pierde intentos.

## Tres cosas que se pueden comparar

Para que la respuesta no lo diga, no alcanza con cambiar la frase. Hay tres lugares donde se puede notar:

1. **El código.** Un `404` para la cuenta que no existe y un `401` para la clave equivocada se distinguen aunque las páginas digan lo mismo. El navegador no lo muestra, y un programa lo lee.
2. **El texto.** La página entera, no solo el aviso.
3. **El trabajo.** Este es el que más se escapa. Mirá el código:

```python
cuenta = buscar_cuenta(nombre)
if cuenta is None:
    return render_template("ingresar.html", aviso="Esa cuenta no existe."), 404
if not check_password_hash(cuenta["clave"], clave):
    return render_template("ingresar.html", aviso="La clave no es correcta."), 401
```

La base no guarda la contraseña. Guarda su **hash**, el resultado de un cálculo que no se puede deshacer, hecho junto con un valor al azar para cada cuenta, el **salt**. Para comprobar una clave, `check_password_hash` repite ese cálculo con lo que se escribió y compara. Y es lento a propósito, para que quien se lleve la base pueda probar pocas contraseñas por segundo.

Ahora seguí los dos caminos. Si la cuenta existe, se calcula un hash lento. Si no existe, la función termina antes y no se calcula ninguno. Con la misma página y el mismo código, una respuesta puede tardar mucho más que la otra. La causa es salir antes: OWASP lo llama *quick exit*.

## El arreglo: hacer lo mismo en los dos casos

Si no hay cuenta, se compara contra un hash que no es de nadie. Se arma una sola vez, cuando arranca el programa, con un valor al azar que se tira:

```python
CLAVE_DE_NADIE = generate_password_hash(secrets.token_urlsafe())
```

Y al entrar:

```python
cuenta = buscar_cuenta(nombre)
guardada = cuenta["clave"] if cuenta else CLAVE_DE_NADIE
coincide = check_password_hash(guardada, clave)
if cuenta is None or not coincide:
    return render_template("ingresar.html", aviso="El nombre o la clave no coinciden."), 401
```

1. **`guardada`** es el hash de la cuenta o el de nadie.
2. **`check_password_hash`** se llama siempre, antes de decidir.
3. **Un solo `return`** para los dos casos: el mismo código y el mismo texto.

El hash de nadie tiene que salir de la misma función que los demás. Si se hace con un cálculo más liviano, el trabajo vuelve a ser distinto.

## La prueba que lo cuida

¿Cómo se prueba que las dos respuestas cuestan lo mismo? Medir tiempos es mala idea: cambian con la máquina y con lo que esté haciendo, y la prueba fallaría a veces sí y a veces no. Es mejor **contar** cuántas veces se calcula el hash.

Esta prueba usa `unittest`, que viene con Python, y un **cliente de prueba**: un objeto que le entrega pedidos a la aplicación dentro del mismo programa, sin abrir un puerto.

```python
class Entrar(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_una_clave_equivocada_se_ve_igual_exista_o_no_la_cuenta(self):
        ana = self.taller.entrar("ana", "no es esta")
        nadie = self.taller.entrar("nadie", "no es esta")
        self.assertEqual(ana.codigo, nadie.codigo)
        self.assertEqual(ana.pagina, nadie.pagina)
        self.assertEqual(ana.hashes, nadie.hashes)
```

- **`setUp`** corre antes de cada prueba y arma un taller nuevo, con una base recién creada. `addCleanup` deja anotado que se borre al terminar.
- **`entrar`** manda el formulario y devuelve lo que se puede observar: `codigo`, `pagina` y `hashes`.
- **`assertEqual`** compara. Si no son iguales, la prueba falla en esa línea y no sigue.

La cuenta `ana` existe y `nadie` no. La prueba no dice qué código ni qué texto tiene que haber: dice que sean iguales.

Primero se corre **sin** el arreglo, y tiene que fallar por el motivo que esperás. Una prueba que pasa antes y después no muestra que el arreglo sirva.

**Qué no muestra:** que las dos tarden exactamente lo mismo. Buscar una fila que existe y una que no también son trabajos distintos, aunque mucho más chicos. La prueba cuida la diferencia grande.

> **Fuente:** qué respuestas revelan si una cuenta existe, el código como diferencia y la salida rápida, adaptados de «Authentication and Error Messages» en [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción, caso y programas propios. Que el tiempo de respuesta también cuenta, de 6.3.8 en [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x15-V6-Authentication.md), de OWASP, con la misma licencia.
