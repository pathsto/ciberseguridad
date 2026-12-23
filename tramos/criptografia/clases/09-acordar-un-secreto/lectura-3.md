# Un secreto, ¿con quién?

Para comparar con tu tabla de la lectura 2. Con un byte cambiado no hay error, los secretos son distintos y se nota cuando el primer mensaje no abre. Con 1087 bytes sí hay error: el tamaño está mal, y para verlo no hace falta ninguna clave.

## La repetidora

Sigue el caso ficticio. Entre el barco y la base hay una repetidora ajena, que recibe cada mensaje y lo vuelve a emitir. Quien la maneja puede hacer algo más que escuchar: puede **cambiar lo que repite**.

Con Diffie-Hellman hace esto:

1. La base manda su clave pública. La repetidora la guarda y le pasa al barco **la suya**.
2. El barco manda la suya. La repetidora la guarda y le pasa a la base, otra vez, **la propia**.
3. Cada parte hace su cuenta, sin ningún error.

El resultado son dos secretos: uno entre la base y la repetidora, y otro entre la repetidora y el barco. El barco cifra un aviso; la repetidora lo abre, lo lee, lo cifra de nuevo con el otro secreto y lo manda. La base lo abre bien.

Esto se llama **ataque de intermediario** (*man-in-the-middle*). Fijate qué **no** falló: nadie adivinó un número, los mensajes abren y el cifrado autenticado no rechaza nada. El intercambio hizo lo que promete: acordar un secreto con quien mandó la clave. Nunca dijo quién era.

Un algoritmo más fuerte no cambia esto. Con ML-KEM, la repetidora sustituye la única clave pública, la de la base, abre lo que mandó el barco y encapsula otro secreto para la base.

## La huella por otro canal

Hay que comprobar que la clave que llegó es la que salió. Como una clave es larga, se compara su **huella** (*fingerprint*): un resumen corto, calculado con un hash. Si la clave cambia, cambia la huella.

La base lee su huella y el barco la compara con la de la clave que le llegó. Importa **por dónde** la lee:

- **Por la misma radio, no sirve.** La repetidora puede cambiar también la huella.
- **Por otro canal, sí**: en persona, o por teléfono, llamando vos a un número que ya tenías. Para engañarte habría que controlar los dos canales a la vez.

La huella no es secreta. No importa que alguien la oiga; importa que no la pueda cambiar. Y se compara **entera**: es posible buscar otra clave con el mismo comienzo.

## Cada parte comprueba la clave que usa

En Diffie-Hellman viajan dos claves, así que hay dos huellas para comparar. En ML-KEM hay una sola, la de la base. Si el barco la comprueba, sabe para quién encapsuló. La base, en cambio, **no sabe quién encapsuló**: su clave es pública y cualquiera puede usarla. Para eso hace falta otra prueba, como una firma del barco.

En internet nadie llama por teléfono para abrir una página. Ese trabajo lo hacen los **certificados**: una firma que une un nombre con una clave pública. La idea es la misma: además de acordar un secreto, hay que comprobar con quién.

## Para decidir sin ayuda

Caso ficticio. Un acuario tiene una tablet en cada pecera. La central publica una clave de ML-KEM-768. Al instalar cada tablet, una persona compara la huella completa con la que está grabada en una placa, en la sala de la central. Después la tablet encapsula un secreto y empieza a mandar temperaturas.

Antes del chequeo, escribí qué sabe la tablet sobre la central y qué sabe la central sobre la tablet. La lectura no lo resuelve.

## Para llevarte

- Con claves públicas, dos partes acuerdan un secreto que quien solo mira no obtiene, si el tamaño y el algoritmo son los adecuados.
- ML-KEM cumple la función de Diffie-Hellman con otro mecanismo. Un encapsulado alterado no da error: da otro secreto.
- Que los mensajes abran no dice con quién acordaste.
- La huella se compara entera y por un canal que quien está en el medio no maneje.

> **Fuente:** el intermediario con dos acuerdos separados, adaptado de [Intercambio de claves de Diffie-Hellman](https://es.wikipedia.org/wiki/Diffie-Hellman), «Ataques activos», de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). La huella, por qué se compara por otro canal y por qué se mira cada carácter, adaptado de [Verificación de claves](https://ssd.eff.org/es/module/verificando-las-llaves), de la Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Que a la otra parte hay que autenticarla aparte también con ML-KEM, de la guía poscuántica de [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y casos propios.
