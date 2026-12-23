# Cambiar de versión y cerrar la vieja

Para comparar con tu tabla de la lectura 2. El boletín firmado con Ed25519 se **planifica**: es clave pública anterior a la poscuántica y no oculta nada. La clave acordada con `X25519MLKEM768` se **deja anotada**: ya es poscuántica.

## El número de versión

El equipo firma una **ficha** por cada hallazgo. Quiere pasar de Ed25519, una curva elíptica, a ML-DSA-65. Para que quien recibe sepa con qué algoritmo comprobar, cada ficha dice su versión:

```text
{"version": 1, "datos": "ficha 3: costilla, capa 2", "firma": "9ae1…"}
{"version": 2, "datos": "ficha 6: vértebra, capa 3", "firma": "07bc…"}
```

Durante el cambio van a llegar de las dos. La base mira el número, elige el algoritmo y comprueba la firma. Funciona.

## La puerta que quedó abierta

Imaginá que dentro de unos años alguien aprende a fabricar firmas Ed25519. El equipo ya firma todo con ML-DSA. ¿Está a salvo?

No, si la base **sigue aceptando** la versión 1. Quien ataca no toca la versión 2. Escribe una ficha falsa, le pone `"version": 1` y la firma con lo que sabe romper. La base lee «1», comprueba con Ed25519 y la acepta.

El número de versión **lo eligió quien armó el mensaje**. Es el mismo problema que la clave que viene adentro del mensaje, de la clase 11.

Cuando dos programas negocian qué algoritmo usar, a esto se le llama **ataque de degradación** (*downgrade attack*): alguien influye en la elección para que salga la opción débil. En un archivo no hay negociación, pero la idea es igual. La seguridad es la de la versión **más débil que todavía se acepta**, no la de la más nueva.

## Quien recibe tiene su propia lista

La solución es una lista de **versiones permitidas**, que está en el programa de quien recibe y no en el mensaje:

1. ¿La versión de la ficha está en mi lista? Si no está, se rechaza, aunque la firma pase.
2. ¿Pasa la firma, con el algoritmo de esa versión?

Durante el cambio la lista es `{1, 2}`. Después, `{2}`. El cambio de seguridad ocurre el día que se saca el 1, no el día que se agrega el 2.

¿Y si la versión 2 firmara también el número «2»? Está bien hacerlo: así no se puede cambiar la etiqueta de una ficha buena. Pero no frena una ficha falsa hecha desde cero en la versión 1.

## El orden del cambio

| Paso | Qué se hace | Si se saltea |
| --- | --- | --- |
| 1 | Quien recibe aprende a leer la versión 2 | Las fichas nuevas se rechazan |
| 2 | Quienes mandan pasan a la 2, uno por uno | Queda alguien mandando la 1 |
| 3 | Se convierte el archivo viejo | Las fichas viejas dejan de pasar |
| 4 | Se saca la 1 de la lista | La puerta queda abierta |

El paso 4 necesita **fecha y responsable**. Sin eso, «por compatibilidad» dura años.

## Convertir no es volver a firmar todo

Para pasar una ficha vieja a la versión 2 hay que firmarla de nuevo. Antes hay que comprobar la firma vieja. Si no pasa, convertirla le pondría una firma nueva y válida a algo que nadie sabe quién escribió.

Y hay un momento para hacerlo: mientras la firma vieja todavía diga algo. El día que cualquiera pueda fabricar firmas de la versión 1, que una pase no va a probar nada.

## Con datos secretos no alcanza

Con firmas, rechazar la versión 1 frena la ficha falsa. Con **cifrado** es distinto. Si alguien manda un secreto en la versión vieja y quien recibe lo rechaza, el secreto **ya viajó** mal protegido, y pudo quedar grabado. Ahí lo que protege es que **quien manda** deje de usar la vieja.

## Para decidir sin ayuda

Caso ficticio. Un criadero de caracoles tiene ocho balanzas que mandan pesadas firmadas. Siete ya firman en la versión 2. La octava no se puede actualizar, y su reemplazo llega en tres meses. La lista del receptor dice `{1, 2}` para todas.

Antes del chequeo, escribí qué puede hacer hoy alguien que sepa fabricar firmas de la versión 1, y qué cambiarías sin esperar los tres meses. La lectura no lo resuelve.

## Para llevarte

- Un inventario dice dónde está cada algoritmo, qué protege y hasta cuándo. Sin la fecha no se puede decidir.
- Primero se reemplaza la clave pública anterior a la poscuántica que protege secretos largos. AES-256 no está en esa lista.
- De cada plazo se anota quién lo pide y a quién obliga; de cada noticia, si la fuente afirma, deduce o recomienda.
- El cambio termina cuando quien recibe deja de aceptar la versión vieja.

> **Fuente:** el ataque de degradación y por qué hay que proteger la elección del algoritmo, del §3.2.3 del [CSWP 39-upd1](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf), de Elaine Barker y colegas, NIST, dominio público en Estados Unidos. Actualizar a quienes comprueban antes que a quienes firman, conservar el acceso a lo viejo y poner fecha a cada excepción, adaptado de las etapas 3 a 5 de [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: paráfrasis en español, y su aplicación a un archivo, que es propia. El formato y los casos son propios; las firmas están inventadas y recortadas.
