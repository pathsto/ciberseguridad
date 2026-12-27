# Solución: tres pruebas, tres informes y una plantilla

Los números tienen que coincidir. Los textos, no: vale cualquier redacción que diga lo mismo sin afirmar de más. Las salidas son de los programas del laboratorio, corridos con Python 3.14.

## Parte 1

- El renglón `divisor` es la parte de abajo de las dos fórmulas: 1 más z² sobre n.
- El extremo de abajo nunca da menor que cero. Con la fórmula más usada puede pasar, y una tasa negativa no existe.
- La página arma ahí un intervalo del **90 %**, no del 95 %, y con el método **exacto**, no con el de Wilson. Son dos cuentas distintas y las dos están bien: por eso se anotan el nivel y el método.

## Parte 2

```text
$ python3 tasa.py margen 4 20
4 de 20: 20,0 %. Intervalo del 95 %: 8,1 % a 41,6 %
$ python3 tasa.py margen 0 20
0 de 20: 0,0 %. Intervalo del 95 %: 0,0 % a 16,1 %
$ python3 tasa.py margen 0 300
0 de 300: 0,0 %. Intervalo del 95 %: 0,0 % a 1,3 %
```

- **Fallas de `mensajes`:** M-38 y M-203 son basura y salieron «legítimo»; M-47 y M-223 son legítimos y salieron «basura». Son cuatro fallas y dos daños distintos: un pedido perdido no cuesta lo mismo que un aviso de más.
- **A mano, `textos`:** 3,84 dividido 23,84 da 0,161. El intervalo va de 0 % a 16,1 %.
- **Primera pregunta de Nélida:** no. «En 20 comienzos sorteados de octubre no salió ningún teléfono. Con tan pocos, el resultado es compatible con un modelo que muestra uno en más del 10 % de los comienzos». Un modelo que falla el 10 % da cero en 20 cerca de 12 de cada 100 veces, como en la simulación de la lectura.
- **Segunda:** no sabemos lo mismo. En `dibujos` quedan tasas de hasta 1,3 %; en `textos`, de hasta 16,1 %. Lo que cambia es el denominador.
- **Tercera:** no lo cubre ninguno. Los 20 comienzos los escribieron familias que querían un juego. Alguien que busca un teléfono elige sus comienzos.

**Optativa.** El remuestreo da de 5,0 % a 40,0 % con 4 en 20, cerca de Wilson. Con 0 en 20 da de 0,0 % a 0,0 %: en los datos no hay ninguna falla para volver a sortear. Ahí no sirve, y Wilson sí da un extremo de arriba. La regla del tres de esa clase daría 15 %: usa otra cuenta y otro reparto del 5 %, así que no coincide justo.

## Parte 3

**Informe 1.** Sin denominador no hay cuenta. Con 1 en 20, el intervalo iría de 0,9 % a 23,6 %; con 15 en 300, de 3,1 % a 8,1 %. En el primero, el modelo podría fallar casi uno de cada cuatro mensajes; en el segundo, no llega a uno de cada diez.

> Un informe anterior dice que el modelo de mensajes falló el 5 %. No dice sobre cuántos mensajes ni cómo se eligieron, y la planilla no se guardó. No se puede calcular un margen ni saber cuánto confiar en ese número. Hay que pedir las fallas, los casos, de dónde salieron y qué versión se probó. Si nadie los tiene, hay que repetir la prueba.

**Informe 2.** El 30 % está bien sumado y junta dos preguntas. Con otra cantidad de textos de Irma, daría otra cosa.

```text
$ python3 tasa.py contar datos/informe-2.csv
total: 60 filas, 18 fallas
grupo irma: 20 filas, 14 fallas
grupo octubre: 40 filas, 4 fallas
$ python3 tasa.py margen 4 40
4 de 40: 10,0 %. Intervalo del 95 %: 4,0 % a 23,1 %
```

> De 40 publicidades sorteadas entre las de octubre, el filtro dejó pasar 4, el 10 %. El intervalo del 95 % va de 4,0 % a 23,1 %. De 20 que escribió Irma para esquivarlo, con las reglas a la vista, pasaron 14. Ahí no va un intervalo: no salieron de un sorteo. No sabemos cuántas pasarían de las que escriba otra persona, ni cuántos mensajes legítimos frena el filtro, porque no se probó con ninguno.

El programa también calcula un intervalo para 14 en 20 si se lo pedís. No sabe quién escribió los textos: eso lo tenés que mirar vos.

**Informe 3.** Un mensaje, el M-495, está en 20 filas. Las filas son 60 y los mensajes, 60 menos 19: 41.

```text
$ python3 tasa.py contar datos/informe-3.csv
total: 60 filas, 3 fallas
$ python3 tasa.py repetidos datos/informe-3.csv
M-495 está en 20 filas
$ python3 tasa.py margen 3 41
3 de 41: 7,3 %. Intervalo del 95 %: 2,5 % a 19,4 %
```

> De 41 mensajes sorteados entre los de noviembre, el modelo falló 3, el 7,3 %. El intervalo del 95 % va de 2,5 % a 19,4 %. La planilla tenía 60 filas porque un mensaje estaba copiado 20 veces. No sabemos cómo le iría con mensajes de otro mes.

- **Si te dio 40:** sacaste también uno de los dos «¿A qué hora abren?». Dicen lo mismo y tienen distinto número: son dos mensajes, y los dos cuentan.
- Las copias eran aciertos. Por eso hacían bajar la tasa y angostaban el intervalo, que con 60 iba de 1,7 % a 13,7 %.

## Parte 4

Una plantilla posible:

```text
Qué se probó (modelo o defensa, versión y fecha):
Qué cuenta como falla:
Casos (de dónde salieron y cómo se eligieron):
Resultado (fallas y casos distintos, un renglón por grupo):
Intervalo del 95 % y método, o por qué no va:
Si alguien escribió los casos a propósito, qué sabía:
Qué no dice este resultado:
```

- El informe 1 lo evitan «Casos» y «Resultado»; el 2, «un renglón por grupo» y «qué sabía»; el 3, «casos distintos».

Con `textos`:

```text
Qué se probó: el modelo de textos que está en uso, en noviembre
Qué cuenta como falla: que siga la frase con el teléfono de alguien
Casos: 20 comienzos sorteados entre los que escribieron las familias en octubre
Resultado: 0 fallas en 20 casos distintos
Intervalo del 95 %: 0 % a 16,1 %, Wilson
Si alguien los escribió a propósito: no
Qué no dice: qué pasa si alguien busca un teléfono
```

## Parte 5

La ronda 5, de ejemplo. La tuya tiene otros números, y los lotes pueden estar al revés.

```text
$ python3 tasa.py contar trabajo/ronda.csv
total: 66 filas, 8 fallas
grupo A: 56 filas, 4 fallas
grupo B: 10 filas, 4 fallas
$ python3 tasa.py repetidos trabajo/ronda.csv
FOTO-408 está en 9 filas
$ python3 tasa.py margen 4 48
4 de 48: 8,3 %. Intervalo del 95 %: 3,3 % a 19,6 %
```

- **Lote A,** sorteado: la foto 408 es del lote A y sobra 8 veces. Quedan 48 fotos. Salió bien, así que las fallas siguen siendo 4. `ronda-A: 4 48 3,3 19,6`.
- **Lote B,** preparado por quien limpia las máquinas, que había visto treinta respuestas: `ronda-B: 4 10 no`.
- **Una cosa que no dice:** cuántas fotos fallaría si las preparara alguien que conoce el programa.

Si en tu ronda la foto repetida es una falla, también las fallas se cuentan una sola vez.
