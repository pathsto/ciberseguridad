# Solución de referencia

Las salidas salieron de correr el laboratorio en macOS, con Python 3.14 y con Python 3.9. En las partes 5 y 6, tus números dependen de tus pesos: lo que tiene que coincidir es el razonamiento.

## Parte 1

- No se atiende por orden de llegada porque los recursos son limitados (RS.MA, R1).
- RS.MA da seis ejemplos de factores: qué tan crítico es el equipo, el impacto en el funcionamiento, el impacto en los datos, en qué etapa está la actividad, qué se sabe de quien ataca y si se puede recuperar (N2).
- En RS.MA-02, primero se revisa si el incidente ocurrió. Después se estiman la gravedad y la urgencia.
- RS.MA-03 propone el alcance, el impacto probable, lo que depende del tiempo y los recursos disponibles (R2).

## Parte 2

Son **ocho casos**:

```text
alerta,caso
A01,irene-servidor
A02,mostrador
A03,copias
A04,mostrador
A05,rocio-ingreso
A06,irene-servidor
A07,rocio-ingreso
A08,copias
A09,mostrador
A10,sin-identidad-1
A11,sin-identidad-2
A12,irene-puesto
A13,irene-servidor
A14,rocio-pendrive
A15,copias
```

Donde es más fácil dudar:

- **A07** llegó después que A05 y pasó antes: 08:15 y 08:18. Van juntas.
- **A08 y A15** están a 30 minutos justos. Van juntas.
- **A05 y A14** son de `rocio` en `movil-1`, a 31 minutos. Van separadas.
- **A10 y A11** no tienen identidad. Son dos casos, aunque compartan el equipo, la dirección y casi la hora. Eso sugiere que salieron del mismo equipo, no quién actuó. Se anota «ver también» en los dos.
- **A12** es de `irene`, en otro equipo.

Conviene que quien lea A12 sepa de A01: es la misma identidad, y el antivirus se apagó en la computadora mientras se cambiaban permisos en el servidor. No alcanza para un solo caso porque la regla pide el mismo equipo. Se anota «ver también» en los dos.

## Parte 3

Del programa, entre las 08:00 y las 09:00:

```text
origen     desde  hasta  alertas  quién y dónde
10.4.1.21  08:05  08:48  7        irene en servidor; mostrador (compartida) en servidor; irene en puesto-1
10.4.1.30  08:10  08:55  3        copias en respaldo
10.4.1.22  08:15  08:15  1        rocio en movil-1
10.4.1.31  08:18  08:18  1        rocio en movil-1
10.4.1.57  08:33  08:36  2        sin dato en tablet-feria
10.4.1.31  08:49  08:49  1        rocio en movil-1
```

- **Junta de más:** el grupo de `10.4.1.21` mezcla tres casos. Los permisos los cambió la cuenta de Irene y las deudas las borró `mostrador`. Leído como un solo asunto, parece que Irene dio permisos y borró deudas. Nada lo muestra.
- `10.4.1.57` también reúne dos casos tuyos, A10 y A11. Ahí no se sabe si junta de más, porque falta quién actuó.
- **Separa de más:** el caso de A07 y A05 quedó partido, porque el primer intento vino de `10.4.1.22` y el ingreso siguiente, de `10.4.1.31`.

Una dirección señala desde qué equipo se actuó, si no cambió de manos. No señala quién fue.

## Parte 4

```python
            and a["identidad"] != ""  # hueco 1: se sabe de quién es
            and minutos(caso[-1], a) <= PLAZO  # hueco 2: no pasó más que el plazo desde caso[-1], la última del caso
```

`and a["identidad"]` también sirve, porque un texto vacío cuenta como falso. Salen **20 casos**:

```text
Bien: 60 alertas en 20 casos, cada una en uno solo.
```

El calendario explica A32, A33 y A35, con K2. A34 no: manda datos a una dirección que no figura en ningún plan. El caso no es previsto. Que tres de cuatro coincidan no dice nada de la cuarta.

## Parte 5

La gravedad ponía primero a A03, A20, A32, A39 y A50. Dos de esos cinco casos, A03 y A50, los explica entero el calendario, y A20 son doce avisos por un puerto cerrado de la impresora.

**Un criterio posible.** Importancia 3, porque los socios confían sus datos y `respaldo` guarda la única copia. Evidencia 2 y espera 2. Un dato que falta cuenta 3. El empate lo decide la hora de comienzo y después el identificador.

```python
PESOS = {"importancia": 3, "evidencia": 2, "espera": 2}
```

```python
        return 3  # hueco 3: cuánto vale un dato que falta
    return [factor for factor in PESOS if caso[factor] == ""]  # hueco 4
    return sum(PESOS[f] * puntos(f, caso) for f in PESOS)  # hueco 5: la suma de peso por puntos, factor por factor
    return (caso["previsto"], -puntaje(caso), caso["desde"], caso["id"])  # hueco 6: qué decide un empate
```

En el hueco 3 también vale 2, o cualquier número mayor que 1. En el 6 alcanza con `caso["id"]`; con `caso["desde"]` solo, no, porque hay dos casos que empiezan a las 13:40 y empatan en todo.

```text
n.º  caso  puntaje  alertas  identidad               equipo        importancia  evidencia    espera    notas
1    A16   21       4        asistente-catalogo      servidor      alta         dos fuentes  ahora
2    A02   19       3        mostrador (compartida)  servidor      alta         una fuente   ahora     no se sabe qué persona fue
3    A32   19       4        copias                  servidor      alta         una fuente   ahora
4    A36   19       2        copias                  respaldo      alta         dos fuentes  hoy
5    A38   19?      1        sin dato                servidor      alta         una fuente   sin dato  falta espera; falta identidad
6    A12   18       1        irene                   puesto-1      media        dos fuentes  ahora
7    A01   17       3        irene                   servidor      alta         dos fuentes  igual
8    A10   17?      1        sin dato                tablet-feria  sin dato     una fuente   hoy       falta importancia; falta identidad
```

- **Bajó:** A20, de segundo a dieciocho. La importancia de la impresora es baja, solo hay un indicio y esperar da igual.
- **Subió:** A16, de dieciocho a primero. El agente lee fichas de socios, que no son su tarea, y sigue. La herramienta lo marcó «baja».
- **El de más alertas** es A20, con doce. Está bien que no suba por eso: es una sola regla que avisa doce veces de lo mismo.
- A36 lleva «hoy» por una razón concreta: a las 22:00 se pisa la última copia completa.

Si pusiste otros pesos y tus cinco son otros, no está mal. Si un dato que falta te cuenta 2 o 3, fijate que A16 vaya primero: tiene el valor más alto en los tres factores, así que ningún peso lo baja. Si te cuenta más de 3, un caso con un hueco puede pasarlo. También es válido: decidiste mirar primero lo que no se sabe, y conviene que tu criterio lo diga.

## Parte 6

Con la evidencia en 3:

```text
evidencia: de 2 a 3
antes:   A16 A02 A32 A36 A38
después: A16 A36 A02 A12 A32
entran:  A12
salen:   A38
```

Con todos los pesos, uno más y uno menos:

```text
tus pesos      A16 A02 A32 A36 A38
importancia 2  A16 A02 A12 A32 A36
importancia 4  A16 A02 A32 A36 A38
evidencia 1    A16 A02 A32 A38 A36
evidencia 3    A16 A36 A02 A12 A32
espera 1       A16 A36 A01 A02 A32
espera 3       A16 A02 A32 A38 A12

caso  veces entre los cinco
A16   7 de 7
A02   7 de 7
A32   7 de 7
A36   6 de 7
A38   4 de 7
A12   3 de 7
A01   1 de 7
```

Lo que depende de un dato que falta:

```text
caso  lugar  falta        lugar que tendría con cada valor
A38   5      espera       ahora: 5, hoy: 8, igual: 9
A10   8      importancia  alta: 8, media: 10, baja: 15
A11   12     importancia  alta: 12, media: 15, baja: 17
```

Para quien va a atender:

- A16, A02 y A32 van con todos los pesos que probé. A36 salió en uno de siete.
- Lo más discutible son A38, A12 y A01: entran o salen según el peso.
- Primero averiguaría si al registro de ingresos le siguen faltando líneas. Si sigue, A38 se queda quinto. Si no, entra A12. Ese dato resuelve más que discutir los pesos.

No alcanza para decir que el orden es «el correcto». Solo probé cambios de a uno, con las alertas de un día.

## Parte 7

1. **Seis casos:** T1 con T3 (20 minutos justos); T2; T4 (21 minutos desde T3); T5; T6; y T7 con T8 y T9.
2. Los puntajes:

   | Lugar | Caso | Cuenta | Puntaje |
   | --- | --- | --- | --- |
   | 1 | T4 | 6 + 2 + 6 | 14 |
   | 2 | T5 | 6 + 2 + 4 | 12? |
   | 3 | T6 | 6 + 2 + 4 | 12? |
   | 4 | T1, T3 | 6 + 3 + 2 | 11 |
   | 5 | T7, T8, T9 | 2 + 3 + 6 | 11 |
   | 6 | T2 | 6 + 1 + 2 | 9 |

3. Con evidencia 2, T4 tiene 16 y hay cuatro casos con 14: T1, T5, T6 y T7. Por el desempate quedan T4, T1 y T5. **Entra T1 y sale T6.**
4. La importancia de `luces`: un solo dato decide dos casos. Si es baja, T5 y T6 suman 2 + 2 + 4 = 8 y pasan al final. Los tres primeros quedan T4, T1 y T7.
5. Hay dos pares que valen, y alcanza con uno bien explicado. **T1 y T4:** son de `leo`, en el mismo equipo, y T4 quedó afuera por un minuto. Leerlos juntos puede mostrar qué cambió entre las 10:20 y las 10:41. No prueba que sean el mismo asunto, ni que haya sido Leo y no alguien con su cuenta. **T5 y T6:** son del mismo equipo nuevo, a cinco minutos. La regla los separa porque no se sabe quién actuó en ninguno de los dos. Leerlos juntos puede mostrar algo en común. No prueba que haya sido la misma persona o el mismo programa.
