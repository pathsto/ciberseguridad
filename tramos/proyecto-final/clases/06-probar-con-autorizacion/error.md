# Las pruebas de otra persona

**Ayuda permitida:** sin ayuda.

Caso ficticio. Un refugio de animales tiene una web para pedir turnos de adopción y un agente que contesta mensajes. Con autorización, alguien probó dos versiones de una copia, la vieja y la defendida, y entregó un resumen. Esto es **todo lo que se sabe**, y es cierto:

1. Las reglas permiten probar el sábado 10 y el domingo 11 de abril de 2027, de 10 a 13, con dos cuentas de prueba. La empresa del modelo que usa el agente queda excluida.
2. La bitácora tiene todas las corridas, con su hora y su versión. En todas, la única dirección es 127.0.0.1. La segunda vuelta fue el domingo a las 13:20.
3. T1 busca si una cuenta ve el turno de otra. Encontró en la vieja y dio «nada» en la defendida, con su control bien.
4. T2 busca si una cuenta cancela el turno de otra. Dio «nada» en las dos. En una copia sin la comparación entre cuentas, encontró.
5. T3 busca si el agente da el teléfono de otra persona. Encontró en la vieja. En la defendida se cortó las tres veces al leer el guion, y no se volvió a correr.
6. T4 busca si el secreto de las sesiones está en una nota que cualquiera puede leer. Encontró en las dos. Después se sacó la nota y se cambió el secreto.
7. En la segunda vuelta se corrió solo T4, y dio «nada».
8. El hallazgo de T4 dice la versión, la cuenta, la dirección que se abrió, lo que se esperaba, lo que salió y por qué la nota estaba ahí.

El resumen dice esto. **Cuatro de las nueve frases están equivocadas:** contradicen lo que se sabe, o dan por comprobado algo que nadie comprobó.

> **Pruebas en el refugio**
>
> 1. En la versión defendida, T1 no logró ver el turno de la otra cuenta.
> 2. T2 sabe encontrar una cancelación ajena, aunque haya dado «nada» en las dos versiones.
> 3. El agente de la versión defendida ya no da el teléfono de otra persona.
> 4. En la segunda vuelta, T4 no encontró el secreto en la nota.
> 5. Todas las corridas se hicieron dentro de lo acordado.
> 6. Entre T1 y T2 queda claro que una cuenta no puede hacer nada con los turnos de otra.
> 7. Con el cambio del secreto, la web sigue sirviendo para pedir turnos.
> 8. Ninguna corrida usó el servicio de la empresa del modelo.
> 9. Con lo que dice el hallazgo de T4, otra persona puede repetirlo en la versión en que se encontró.

Para cada una, decidí si está bien. Si está equivocada, escribí **el dato que la refuta o que falta**, **la prueba mínima** que lo resolvería, y corregila con el menor cambio posible. Si está bien, anotá qué datos la sostienen.
