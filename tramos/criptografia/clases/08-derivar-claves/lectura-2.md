# Qué hace cada dato

## Los cuatro datos

HKDF recibe cuatro datos. Confundirlos es el error más común.

| Dato | ¿Es secreto? | Para qué está |
| --- | --- | --- |
| El **secreto** (IKM, *input keying material*) | **Sí** | De acá sale toda la fuerza |
| El **salt** | No | Un valor al azar que se genera una vez. Refuerza el cálculo, y se puede usar el mismo para todas las claves |
| El **info** | No | Dice para qué es la clave. Es lo que separa un uso de otro |
| El **largo** | No | Cuántos bytes hacen falta. Para AES-GCM, en esta clase, 32 |

El salt y el info pueden ir escritos en el programa, a la vista. Si el secreto es fuerte, leerlos no le sirve a nadie: falta lo principal. Tampoco hay que poner el secreto, ni una parte, adentro del info.

## La misma cuenta da siempre lo mismo

HKDF no agrega nada al azar. **Con los cuatro datos iguales, la clave es la misma**, hoy, mañana y en otra computadora. Eso tiene dos caras:

- **Sirve.** No hace falta guardar las claves derivadas. Se calculan de nuevo cuando hay que abrir algo.
- **Puede traicionar.** Si a dos usos les toca el mismo salt y el mismo info, tienen la misma clave. Todo cifra y todo abre. Ningún mensaje avisa que la separación se perdió.

## Cómo se ve en Python

Caso ficticio: un planetario deriva la clave de su lista de socios.

```python
hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=SALT, info="planetario/v1/socios".encode())
clave = hkdf.derive(secreto)
```

El primer renglón prepara la función: qué hash usa por dentro, cuántos bytes tiene que dar, el salt y el info. El segundo le pasa el secreto y recibe la clave. `.encode()` convierte un texto en bytes, que es lo que HKDF acepta. Cada `HKDF(…)` sirve para una sola derivación: para otra clave se prepara otro.

## Cómo se escribe el info

- **Que diga el sistema y el uso:** `planetario/v1/socios`. Si otro programa usa el mismo secreto, no choca.
- **Con separadores.** El planetario tiene varias salas y varias funciones. Pegados, sala `1` con función `23` da `123`, y sala `12` con función `3` también. Con `sala=1;funcion=23` no hay confusión.
- **Con una versión.** Pasar de `v1` a `v2` da una clave nueva desde el mismo secreto.

Lo último sirve si se filtró **una clave derivada**. Si se filtró el secreto no alcanza: con él se calcula también la `v2`.

Y cambiar el info cambia la clave de lo que se cifre **desde ahora**. Lo que ya estaba cifrado sigue abriendo con la clave vieja hasta que se lo vuelve a cifrar. Las copias que alguien se haya llevado, siempre.

## Para completar

El planetario tiene un solo secreto y un solo salt. La primera fila está resuelta. Completá las otras con «la misma clave» o «claves distintas», y la razón:

| Se compara | Resultado y por qué |
| --- | --- |
| `planetario/v1/socios` y `planetario/v1/sueldos` | Claves distintas: cambia el info |
| `planetario/v1/socios`, hoy y dentro de un año | … |
| `planetario/v1/socios` y `planetario/v1/Socios` | … |
| `planetario/v1/socios`, antes y después de cambiar el secreto | … |

> **Fuente:** para qué está el info, que no dependa del secreto y qué puede llevar, del §3.2 del [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html); que el salt no es secreto y se puede volver a usar, del §3.1; que el cálculo depende solo de esos datos, de los §§2.2 y 2.3. Cómo se usa en Python y que cada objeto deriva una sola vez, de [Key derivation functions](https://cryptography.io/en/stable/hazmat/primitives/key-derivation-functions/), de la biblioteca cryptography. Los dos solo se enlazan. Los ejemplos y la forma de escribir el info son propios.
