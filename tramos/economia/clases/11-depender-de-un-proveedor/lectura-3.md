# Cuáles se aceptan, y cómo se ensaya una salida (8 min)

La guía de GOV.UK dice que la dependencia técnica no se puede evitar del todo: hasta el servicio más simple hay que conectarlo con lo que ya tenés. Y evitarla también cuesta. La pregunta es **cuál conviene aceptar**.

## Valor contra facilidad para irse

La guía propone mirar dos cosas a la vez: cuánto valor da el servicio y cuán fácil sería moverlo a otro proveedor (*portability*).

- **Mucho valor, difícil de mover.** Puede valer la pena. Hay que pensar cómo te irías y qué te haría irte.
- **Poco valor, difícil de mover.** Es la que hay que evitar. El ejemplo de la guía es un depósito de archivos poco conocido, elegido por una función cómoda, que no usa estándares comunes.
- **Fácil de mover.** Preocupa poco, dé mucho o dé poco.

Falta una pregunta que el gráfico no hace: **qué pasa si falla una semana**. Un servicio fácil de reemplazar igual puede cortarte medio mapa mientras tanto.

Aceptar una dependencia es una decisión escrita: qué te da, qué perderías y **qué te haría volver a mirarla**, por ejemplo una suba o un cambio en el formato. Si no está escrito, nadie la aceptó: simplemente está.

## Ensayar la salida

«Podés llevarte tus datos cuando quieras» no dice en qué formato, ni si está todo, ni cuánto lleva. Hay organizaciones que cada tanto rearman o prueban una parte importante en otro proveedor, para corregir lo que estiman que costaría irse. En chico, el ensayo tiene cuatro pasos:

1. **Pedir la exportación** como si te fueras hoy.
2. **Pasarla a un formato común**, que abra otro programa.
3. **Volver a leerla y comparar.** Que la computadora no muestre un error no alcanza.
4. **Mirar qué no vino**, comparando con lo que ves en la pantalla del proveedor.

Los pasos 3 y 4 contestan cosas distintas. El 3 compara el archivo nuevo con la exportación. El 4 compara la exportación con el servicio. Si algo no estaba en la exportación, el paso 3 puede dar perfecto.

Antes de confiar en un control, preguntate **qué error lo dejaría pasar**. Contar cuántos registros hay es rápido y útil, pero no mira lo que dice cada uno.

## Lo que no vino

Hay datos que faltan y se pueden volver a calcular con los otros. Hay otros que no: si no los pedís o los copiás antes de irte, se pierden. Separalos.

Tampoco alcanza con un ensayo para siempre. Muestra que ese día, con ese formato, se pudo. Si el proveedor cambia la exportación, hay que repetirlo.

## Para llevarte

- Tachá un proveedor por vez y seguí la cadena hasta el final. El que más corta puede no estar en tus facturas.
- «Mes a mes» dice que el contrato no te ata. No dice que puedas irte.
- Compará con el precio que vas a pagar, no con el que pagabas. Lo que cuesta cambiar se paga con el ahorro, y eso lleva meses.
- Una dependencia se puede aceptar, con su razón y con lo que te haría revisarla.
- La salida existe si la ensayaste. Compará el archivo con la exportación, y la exportación con la pantalla.

> **Fuente:** que la dependencia técnica no se evita del todo, el valor contra la facilidad para mover, el ejemplo del depósito y las pruebas en otro proveedor son un resumen traducido de [Managing technical lock-in in the cloud](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud), Government Digital Service, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). La pregunta por la semana sin servicio, los cuatro pasos y el resto son propios.
