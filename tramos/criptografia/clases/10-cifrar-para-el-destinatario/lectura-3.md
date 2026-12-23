# Dos partes para guardar y una prueba para hacer

Para comparar con tu tabla de la lectura 2. La copia de `presupuesto.txt` en el lugar de `visitas.txt` no abre: el info es otro. El `visitas.txt` inventado abre, porque para hacerlo alcanza con la clave pública. El del mes pasado también abre: es auténtico y el info no dice de cuándo es.

## Por qué una clave de dos partes

La clave del taller es **híbrida**: junta una de **ML-KEM-768**, pensada para resistir a una computadora cuántica, y una de **X25519**, un método anterior y muy usado. La idea de combinar dos es que la protección se mantenga si una de las dos falla. El NIST, el instituto de normas técnicas de Estados Unidos, avisa que eso también suma complejidad y que suele ser una solución de transición.

La palabra aparece dos veces con sentidos distintos. En el nombre de HPKE, «híbrido» quiere decir que se usa clave pública para el secreto y AES para el archivo. En la clave, que se combinan dos métodos de clave pública.

Importa hacerlo ahora: alguien puede guardar hoy una copia cifrada y abrirla dentro de unos años, si aparece con qué.

## Guardarla y volver a armarla

El programa que crea la clave y el que abre las copias corren en días distintos. En el medio, la clave tiene que estar en un archivo. La biblioteca arma la clave híbrida con sus dos partes, y no trae una función para guardarla entera. Entonces se guarda **cada parte** cuando se crea:

| | ML-KEM-768 | X25519 |
| --- | --- | --- |
| Privada | 64 bytes | 32 bytes |
| Pública | 1184 bytes | 32 bytes |

Para guardar, se piden los bytes de cada parte:

```python
bytes_mlkem = parte_mlkem.private_bytes_raw()    # 64 bytes
bytes_x25519 = parte_x25519.private_bytes_raw()  # 32 bytes
```

Para volver a armarla, se carga cada parte y se juntan:

```python
parte_mlkem = MLKEM768PrivateKey.from_seed_bytes(bytes_mlkem)
parte_x25519 = X25519PrivateKey.from_private_bytes(bytes_x25519)
privada = MLKEM768X25519PrivateKey(parte_mlkem, parte_x25519)
```

Hacen falta **las dos**. Con una sola, o con una parte que no corresponde, ninguna copia abre. En la práctica completás lo mismo para la clave pública, donde las dos partes se cargan con `from_public_bytes`.

## Perderla no es lo mismo que que la copien

| | Se pierde la privada | Alguien la copia |
| --- | --- | --- |
| Quién abre las copias que ya existen | Nadie | El taller y esa persona |
| ¿Sirve crear claves nuevas? | Para las copias que vengan | Para las copias que vengan |
| ¿Se arregla lo que ya estaba? | No. Solo queda lo que siga sin cifrar en algún lado | No. Hay que dar por leídas las copias a las que esa persona pudo llegar |

En las dos columnas, la clave nueva no toca el pasado. HPKE lo dice de la segunda: si se expone la clave de quien recibe, se pueden abrir también las copias anteriores.

Las dos cosas pueden pasar juntas: si roban la única computadora que la tiene, el taller la perdió y otra persona la consiguió.

## Una segunda copia, y probarla

Contra la pérdida, se guarda otra copia de la clave privada en otro lugar. El NIST lo recomienda para las claves privadas que protegen algo guardado, durante todo el tiempo en que haga falta abrir lo guardado. Tiene un costo: cada copia es un lugar más de donde pueden robarla. Dos copias en el mismo cajón tampoco sirven, porque se pierden juntas.

Falta la **prueba de recuperación**. Que el respaldo termine sin errores todas las noches solo dice que se cifró. Para saber que se puede recuperar hay que hacerlo: tomar la segunda copia de la clave, abrir las copias en una carpeta vacía y comparar lo que sale con los originales.

## Para decidir sin ayuda

Caso ficticio. Un archivo de cuentos orales graba a personas mayores. Cada noche, las grabadoras cifran lo del día con la clave pública del archivo y lo suben a un servidor alquilado. Los originales se borran de las grabadoras a los 30 días. La clave privada está en la computadora de la oficina. La segunda copia está en un pendrive, en el cajón de ese mismo escritorio. Hay un incendio y la oficina se pierde entera. Las grabadoras estaban de viaje.

Antes del chequeo, escribí qué se puede recuperar, qué no, y cuál es el único cambio que harías si pudieras volver atrás. La lectura no lo resuelve.

## Para llevarte

- Con la clave pública se cifra y no se abre. Eso protege las copias, no los originales.
- Que una copia abra no dice quién la mandó ni que sea la última.
- El campo info une la copia con un uso y un nombre. No es un secreto ni una firma.
- La clave privada se guarda en más de un lugar, y la recuperación se prueba antes de necesitarla.

> **Fuente:** qué busca una solución híbrida, que suma complejidad y que suele ser temporaria, del §3.2 del [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), y que una clave privada que abre otras claves guardadas cifradas (*key-transport*) debería tener respaldo mientras haga falta lo guardado, que acá aplicamos a la de HPKE porque cumple esa función, del apéndice B.3.8.1 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), los dos del NIST, dominio público en Estados Unidos. Que lo cifrado con una clave perdida no se recupera, de «Escrow and Backup», en [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), y que alguien puede grabar hoy para abrir después, de [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), los dos de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios en los cuatro: paráfrasis en español. Que exponer la clave de quien recibe abre lo anterior, de los §§9.1 y 9.7.4 del [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html). Las funciones y los tamaños, de los manuales de [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/), [ML-KEM](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/) y [X25519](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/x25519/) de cryptography. El RFC y los manuales solo se enlazan. Los casos son propios.
