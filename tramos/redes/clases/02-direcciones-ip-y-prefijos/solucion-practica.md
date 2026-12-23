# Una resolución de referencia

Las salidas de Python y de `reparto.py` son de una corrida propia, con Python 3.14 en macOS. Las partes 1 y 5 son cuentas a mano. Nada se probó en una red.

## 1. A mano y en binario

1. 192 es `11000000`; 40, `00101000`; 96, `01100000`; 130, `10000010`; 7, `00000111`.
2. `10101000` es 128 + 32 + 8 = 168; `00010000` es 16; `11111100` es 252.
3. Las redes:

| Dirección | Cada cuánto empieza una red | Primera | Última |
| --- | --- | --- | --- |
| `192.168.10.75/27` | 32, en el cuarto número | `192.168.10.64` | `192.168.10.95` |
| `192.168.10.75/28` | 16, en el cuarto número | `192.168.10.64` | `192.168.10.79` |
| `10.44.13.200/21` | 8, en el tercer número | `10.44.8.0` | `10.44.15.255` |

Las dos primeras empiezan en el mismo lugar y no son la misma red: terminan en otro.

4. **El libro.** H1 tiene una dirección, `128.96.34.15`, y una máscara, `255.255.255.128`. Con la barra, `128.96.34.15/25`. De H2 hacia H1: la red de H2 es `128.96.34.128`; con la misma máscara, 15 queda en la que empieza en 0. No coinciden, así que H2 también manda por el router. Acá las dos respuestas son iguales porque la máscara es la misma. Ningún paso de la cuenta lo comprueba: H1 usa su máscara y nunca ve la de H2. Que todos tengan la misma es algo que hace quien configura.

## 2. Seis pares, dos preguntas cada uno

| Par | Red que ve A | Red que ve B | ¿A ve a B? | ¿B ve a A? |
| --- | --- | --- | --- | --- |
| 1 | `.64` a `.127` | `.64` a `.127` | `True` | `True` |
| 2 | `.128` a `.255` | `.0` a `.127` | `False` | `False` |
| 3 | `10.7.12.0` a `10.7.15.255` | la misma | `True` | `True` |
| 4 | `172.20.0.0` a `172.20.255.255` | `172.20.200.0` a `172.20.200.255` | `True` | `False` |
| 5 | `.0` a `.31` | `.16` a `.31` | `True` | `False` |
| 6 | `10.7.1.0` a `10.7.1.255` | `10.7.1.0` a `10.7.1.15` | `True` | `True` |

- **Por qué el prefijo de `propia`:** el equipo que manda no conoce el prefijo del otro. Si la función usara el de `otra`, contestaría una pregunta que ningún equipo se hace.
- **Par 2:** 120 y 130 están cerca, y es el único par en el que ninguno ve al otro: quedan a los dos lados de 128.
- **Pares 4 y 5:** A le entrega directo a B; B le entrega a su router. Con esos datos no se sabe cuál está mal. Hace falta el plano: qué red se decidió ahí.
- **Par 6:** cualquier dirección de `10.7.1.16` a `10.7.1.254` sirve, por ejemplo `10.7.1.100/24`. `lo_ve_en_su_red('10.7.1.5/24', '10.7.1.100/24')` da `True`, y con `'10.7.1.9/28'` en el primer lugar da `False`. Que dos equipos se vean no prueba que tengan el mismo prefijo.

## 3. Tres redes para la escuela

Con el router hacen falta 91, 41 y 21 direcciones: /25, /26 y /27. `visitas` también puede ser /26. Un reparto:

```text
$ python3 reparto.py casos/escuela.txt trabajo/escuela.txt
bien aulas: 192.168.40.0/25, equipos de 192.168.40.1 a 192.168.40.126, broadcast 192.168.40.127
bien oficina: 192.168.40.128/26, equipos de 192.168.40.129 a 192.168.40.190, broadcast 192.168.40.191
bien visitas: 192.168.40.192/27, equipos de 192.168.40.193 a 192.168.40.222, broadcast 192.168.40.223
El reparto cumple las cuatro condiciones.
```

**No es el único.** Hay 12 válidos. `aulas` va en una mitad del bloque; `oficina`, en cualquiera de los dos cuartos de la otra mitad; y `visitas`, en el cuarto que queda, como /26 o como una de sus dos /27. Si el programa te dijo que cumple, está bien aunque no se parezca a este. Por ejemplo: `aulas 192.168.40.128/25`, `oficina 192.168.40.64/26`, `visitas 192.168.40.0/26`.

**Roto a propósito.** Partiendo del primer reparto, un cambio posible de cada tipo y lo que contesta:

```text
oficina 192.168.40.160/26
MAL  oficina: no está alineada. 192.168.40.160 no es el comienzo de una red /26: queda adentro de 192.168.40.128/26.

visitas 192.168.40.160/27
MAL  oficina y visitas: se pisan. 192.168.40.128/26 y 192.168.40.160/27 tienen direcciones en común.

oficina 192.168.40.128/27
MAL  oficina: 192.168.40.128/27 no alcanza. Se pueden asignar 30 direcciones y hacen falta 41, contando la del router.
```

Cuando una red no está alineada, el programa no la compara con las otras: no se sabe qué red se quiso escribir. Por eso en el primer caso sale un solo aviso, aunque las 64 direcciones que empiezan en `.160` tocarían a `visitas`. Al corregir la red puede aparecer un aviso nuevo.

**Cuál elegir.** Con `visitas` en /26 entran los 45 equipos sin tocar ninguna configuración, pero el bloque queda lleno. En /27 quedan 32 direcciones libres y alineadas: entra una cuarta red /27. Si después crece `visitas`, puede pasar a /26 mientras ese lugar siga libre, pero hay que cambiar el prefijo en todos sus equipos y en el router. Las dos elecciones son buenas si dicen qué cambio esperan y qué pierden. Mover `aulas` a la otra mitad no cambia nada de esto. Y ningún reparto deja crecer a `aulas` más allá de 125 equipos: hará falta otro bloque.

## 4. Una cooperativa, justo

Los tres números están justo en el límite: 126, 62 y 30 son lo que se puede asignar en /25, /26 y /27. Pero falta el router. Con 127, 63 y 31 hay que subir un tamaño: /24, /25 y /26. Si no lo contaste, el programa contesta algo así:

```text
MAL  planta: 10.20.8.0/25 no alcanza. Se pueden asignar 126 direcciones y hacen falta 127, contando la del router.
MAL  oficina: 10.20.8.128/26 no alcanza. Se pueden asignar 62 direcciones y hacen falta 63, contando la del router.
MAL  camaras: 10.20.8.192/27 no alcanza. Se pueden asignar 30 direcciones y hacen falta 31, contando la del router.
```

Un reparto válido:

```text
bien planta: 10.20.8.0/24, equipos de 10.20.8.1 a 10.20.8.254, broadcast 10.20.8.255
bien oficina: 10.20.9.0/25, equipos de 10.20.9.1 a 10.20.9.126, broadcast 10.20.9.127
bien camaras: 10.20.9.128/26, equipos de 10.20.9.129 a 10.20.9.190, broadcast 10.20.9.191
El reparto cumple las cuatro condiciones.
```

**La cuarta red** necesita 31 direcciones, o sea /26. En este reparto quedan libres las 64 de `10.20.9.192` a `10.20.9.255`, que empiezan en un múltiplo de 64: entra `10.20.9.192/26`. Pasa lo mismo en cualquier reparto con /24, /25 y /26. Si a `camaras` le diste /25, tu reparto también es válido, pero ocupa el bloque entero y la cuarta red no entra sin achicarla.

## 5. El plano del club

**1. Dónde se corta.** El molinete tiene /24: su red va de `172.20.0.0` a `172.20.0.255`. `control` es `172.20.0.30` y queda adentro, así que le contesta directo. `turnos` es `172.20.1.250` y queda afuera: el molinete tendría que entregarle la respuesta a un router y no tiene ninguno. `turnos` tiene /23, ve al molinete en su red y le entrega directo. Que el pedido llega lo muestra el registro del molinete, no esa cuenta. **Se corta la vuelta.**

**2. La propuesta del encargado.** Con `172.20.0.250/23`, si esa dirección está libre, se comunicarían: quedaría adentro de lo que ve el molinete. Pero no arregla la causa. `turnos` estaba bien: `172.20.1.250` es una dirección de Canchas, que va de `172.20.0.0` a `172.20.1.255`. Cualquier equipo entre `172.20.1.0` y `172.20.1.254` seguiría con el problema, por ejemplo `172.20.1.20/23`. La falla desaparece de la vista y vuelve con el próximo equipo. El número que llama la atención no es el equivocado.

**3. Los siete contra el plano.** Hay tres mal:

| Equipo | Evidencia | Cambio más chico |
| --- | --- | --- |
| `molinete` | El plano dice /23 y tiene /24 | Prefijo /23, con la misma dirección |
| `heladera` | `172.20.2.127` es la última de `172.20.2.0/25`: la de broadcast | Otra dirección libre del Bar, de `.2` a `.126`, que no sea la de `caja`. El prefijo está bien |
| `camara-2` | Con /26, `.200` está en la red que va de `.192` a `.255`, y Cámaras va de `.128` a `.191` | Una dirección libre de `.130` a `.189`. El prefijo está bien |

En `camara-2` hay otra señal: su router, `.129`, no está en la red que ella ve. Los otros cuatro están bien. `camara-1` tiene `.190`, la última que se puede asignar: parece rara y es válida.

Que el molinete no tenga router es un dato para preguntar, no un error probado: puede ser a propósito, para que no hable con otras redes. Con el prefijo corregido no lo necesita para contestarle a `turnos`.

**4. Después de corregir.** Leer la dirección, el prefijo y el router de los tres equipos que se tocaron, y compararlos con el plano. Después, probar el pedido de `turnos` al molinete, que es el que fallaba. Una sola de las dos cosas no alcanza: la prueba puede andar con un prefijo mal, y la configuración puede estar bien y haber otra falla. Falta también anotar qué se cambió y qué valor había antes.
