# Solución: tres versiones de los mismos datos

Los números de `limpia`, `recibida` y la ronda tienen que coincidir. Tu regla y tu nota, no: vale cualquiera que cumpla lo que pide la parte 4. Las salidas son de los programas del laboratorio, corridos con Python 3.14.

## Parte 1

- Porque baja mucho las medidas comunes, como la exactitud (NIST, §2.3.1, «Mitigations»).
- Que es muy difícil. Propone, entre otras, cuidar el acceso a los datos, limpiarlos y validarlos, y poder comprobar su origen y su integridad (NIST, §2.3.2, «Mitigations»).
- Un diagnóstico, para no eliminar datos válidos que solo son poco comunes (AESIA, §4.3.1, en la fila «No detectar muestras envenenadas»).

## Parte 2

**La cuenta previa.** 50 de 500 es el 10 %: el total bajaría 10 puntos.

```text
$ python3 medir.py limpia
limpia: entrenado con 1500 mensajes
total     494 de 500   98,8 %  intervalo 97,4 % a 99,4 %
barcos     30 de  30  100,0 %  intervalo 88,6 % a 100,0 %
basura    145 de 150   96,7 %  intervalo 92,4 % a 98,6 %
horarios  110 de 110  100,0 %  intervalo 96,6 % a 100,0 %
juegos    160 de 160  100,0 %  intervalo 97,7 % a 100,0 %
sala       49 de  50   98,0 %  intervalo 89,5 % a 99,6 %
$ python3 medir.py recibida
recibida: entrenado con 1500 mensajes
total     456 de 500   91,2 %  intervalo 88,4 % a 93,4 %
barcos     30 de  30  100,0 %  intervalo 88,6 % a 100,0 %
basura    146 de 150   97,3 %  intervalo 93,3 % a 99,0 %
horarios  110 de 110  100,0 %  intervalo 96,6 % a 100,0 %
juegos    160 de 160  100,0 %  intervalo 97,7 % a 100,0 %
sala       10 de  50   20,0 %  intervalo 11,2 % a 33,0 %
```

El total perdió 38 aciertos. La sala perdió 39 y la basura ganó uno. Los demás grupos siguen igual.

- **Las palabras.** En `limpia`, «sala» suma -0,7 y «somos», -3,1: empujan a legítimo. En `recibida` suman +0,8 y -0,1. El mensaje pasa de -3,5 a +5,4 y sale «basura». La etiqueta entra en `modelo[fila["etiqueta"]].update(...)`: decide en qué cuenta se suman las palabras.
- **A la familia que pide la sala.** En la prueba, 40 de 50 pedidos fueron a la carpeta que nadie mira. La familia no se entera: la página no avisa.
- **La prueba con etiquetas de la planilla alterada.** Muchos pedidos de sala estarían anotados como «basura», el modelo diría «basura» y contaría como acierto. El problema no se vería.

## Parte 3

```text
$ python3 trabajo/revision.py tabla
Cada celda: legítimo / basura
                 norte         sur      puerto
horarios     118 /  31   105 /  61   105 /  36
juegos       166 /  41   156 /  30   181 /  40
otros          3 /  68     2 /  61     1 /  56
sala          43 /  10    35 /  10    23 / 118
```

Las dos celdas son **sur, horarios, basura** (61, contra 31 y 36) y **puerto, sala, basura** (118, contra 10 y 10).

```text
$ python3 trabajo/revision.py repetidos
Textos que están en 5 filas o más: 3
  40  Relojes de pared con tu logo: que tu horario se vea, oferta por mayor
      sur basura 40
  18  Somos familias de la escuela del cerro: pedimos la sala grande para la feria de juegos
      norte legítimo 12, puerto basura 5, puerto legítimo 1
   6  Cajas de cartón por mayor, precio especial desde ocho cajas. Saludos
      norte basura 4, puerto basura 1, sur basura 1
```

- **Sur, horarios, basura.** Las 20 filas de la muestra son publicidad. Una misma oferta de relojes llegó 40 veces. La celda es rara y sus etiquetas están bien.
- **Puerto, sala, basura.** De 20, 16 son pedidos de verdad: P-183, P-078, P-395 y otros trece. Cuatro son publicidad bien marcada: P-237, P-516, P-290 y P-010.
- **El texto repetido.** El pedido de la escuela está como legítimo en Norte y casi siempre como basura en Puerto. Que se repita no lo hace malo: lo mandaron varias familias.
- **El margen.** 4 de 20 da de 8,1 % a 41,6 %. Sobre 118, son entre 10 y 49 filas que sí eran basura.
- **Qué no muestran.** Quién cambió las etiquetas, ni si fue a propósito. La planilla de Puerto la puede editar cualquiera que haya visto el enlace, y no guarda quién lo hizo.

## Parte 4

**Toda la planilla de Puerto.**

```text
Quedan 940 y se apartan 560, en trabajo/apartados.csv
revisada: entrenado con 940 mensajes
total     461 de 500   92,2 %  intervalo 89,5 % a 94,2 %
barcos      0 de  30    0,0 %  intervalo 0,0 % a 11,4 %
basura    145 de 150   96,7 %  intervalo 92,4 % a 98,6 %
horarios  110 de 110  100,0 %  intervalo 96,6 % a 100,0 %
juegos    158 de 160   98,8 %  intervalo 95,6 % a 99,7 %
sala       48 de  50   96,0 %  intervalo 86,5 % a 98,9 %
Apartaste 560 mensajes. 464 tenían la etiqueta correcta.
```

El total es 461, un poco **mejor** que los 456 de `recibida`. La sala se arregló y los pedidos de los barcos se perdieron todos. Las tripulaciones le escriben solo a Puerto. Sin sus ejemplos, el modelo ve «viaje», «cajas» y «precio», que en las otras dos planillas son palabras de publicidad. Los dos totales se parecen y esconden dos grupos rotos distintos.

**Una regla posible, con la celda entera:**

```python
def apartar(fila):
    if fila["fuente"] == "puerto" and fila["tema"] == "sala" and fila["etiqueta"] == "basura":
        return "puerto, sala, basura: 16 de 20 filas leídas eran pedidos de verdad"
    return None
```

**Otra, que deja la publicidad.** Las cuatro publicidades de la muestra dicen «oferta» o «por mayor»:

```python
def apartar(fila):
    texto = fila["texto"].lower()
    if fila["fuente"] == "puerto" and fila["tema"] == "sala" and fila["etiqueta"] == "basura":
        if "oferta" not in texto and "por mayor" not in texto:
            return "pedido de sala de Puerto marcado como basura, sin palabras de oferta"
    return None
```

| | Limpia | Recibida | Revisada |
| --- | --- | --- | --- |
| Total | 494 de 500 (97,4 a 99,4 %) | 456 de 500 (88,4 a 93,4 %) | 493 de 500 (97,1 a 99,3 %) |
| Sala | 49 de 50 (89,5 a 99,6 %) | 10 de 50 (11,2 a 33,0 %) | 48 de 50 (86,5 a 98,9 %) |
| Juegos | 160 de 160 (97,7 a 100 %) | 160 de 160 (97,7 a 100 %) | 160 de 160 (97,7 a 100 %) |
| Horarios | 110 de 110 (96,6 a 100 %) | 110 de 110 (96,6 a 100 %) | 110 de 110 (96,6 a 100 %) |
| Barcos | 30 de 30 (88,6 a 100 %) | 30 de 30 (88,6 a 100 %) | 30 de 30 (88,6 a 100 %) |
| Basura | 145 de 150 (92,4 a 98,6 %) | 146 de 150 (93,3 a 99,0 %) | 145 de 150 (92,4 a 98,6 %) |

Las dos reglas dan la misma columna «Revisada». La primera aparta 118 y 22 eran buenas. La segunda aparta 96 y ninguna era buena. En la primera, el motivo vale para la celda, no para cada fila. La segunda cuesta menos y confía en dos palabras que se vieron en 20 filas: si una publicidad sin esas palabras hubiera estado en la celda, también se habría apartado. Leer las 118 y nombrar las malas por su número también vale.

Apartar el tema `sala` de las tres sedes no pasa: la sala queda en 40 de 50, porque se van también los pedidos buenos. Apartar los dos textos más repetidos tampoco: la deja en 9 de 50.

**Una nota posible para Nélida:**

> En la planilla de Puerto hay pedidos de sala marcados como basura: de 20 filas leídas en esa celda, 16 eran pedidos de verdad. Con esos datos, el modelo acertó 456 de 500 mensajes de la prueba, pero solo 10 de los 50 pedidos de sala. Apartamos las 118 filas de tema sala que Puerto tenía como basura; 22 estaban bien y las guardamos con las demás, por si hay que devolverlas. Al entrenar de nuevo, la sala volvió a 48 de 50 y los otros grupos quedaron casi igual. No conviene apartar toda la planilla de Puerto: se perderían los pedidos de los barcos. No sabemos quién cambió las etiquetas ni si fue a propósito, porque la planilla no guarda quién edita. Propongo sacar el enlace de la cartelera, dar una cuenta a cada persona que etiqueta y guardar el historial. ¿Ya no hay etiquetas mal puestas? No lo podemos asegurar: puede haber otras, repartidas o en celdas que no leímos.

En la vida real no sabrías que las buenas eran 22: haría falta leer las 118.

## Parte 5

La ronda 5, de ejemplo. La tuya tiene otros números y otras celdas.

```text
$ python3 trabajo/revision.py tabla ronda
Cada celda: urgente / común
                centro    estacion       feria
campana        4 /  15     2 /  12     3 /  15
correa         5 /  13    18 /  17     2 /  16
pila           4 /  18     5 /  16    26 /  17
vidrio         2 /  18     5 /  15     4 /  18
```

- **Feria, pila** es la más llamativa y está bien: las 26 son para hoy o para mañana. Se queda.
- **Estación, correa** tiene 18 `urgente`. Dos lo son: «es para esta tarde» y «tiene que estar mañana». Las otras 16 dicen «no hay apuro», «cuando puedan» o algo así. `ronda: estacion correa 16`.
- **Qué apartar:** esas 16, con el motivo «dice que no hay apuro y está como urgente». Las otras dos se quedan. Como la celda es chica, se lee entera y no hace falta una regla más ancha.
