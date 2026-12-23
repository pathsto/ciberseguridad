# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Mirar una huella y leer dos fuentes

- Cada huella tiene 64 caracteres, y ninguna se parece a otra, aunque las plantillas se parezcan. Coinciden con `HUELLAS.txt`: las dos se calcularon sobre los mismos bytes.
- **La condición.** El §3.1 compara con la huella que se generó al principio. Vale si esa huella es de verdad la original. El §4.2.1 agrega a alguien que cambia los datos **y** calcula un hash nuevo. Una frase posible: «si las huellas coinciden, los datos no cambiaron, siempre que nadie que pudiera cambiarlos haya podido cambiar también la huella guardada».
- **MD5.** No se acepta donde hace falta resistencia a colisiones, como en las firmas digitales. Para hallar una preimagen, el mejor ataque que cita el RFC, de 2011, pide 2^123,4. El RFC no dice que MD5 siga siendo una buena elección: desaconseja usar HMAC-MD5 en diseños nuevos.

**Lo que esto no demuestra:** que las plantillas estén bien. La lista del taller y los archivos llegaron juntos.

## 2 y 3. Predecir y contar

| | Cuenta | Lo que dio |
| --- | --- | --- |
| Una pareja cualquiera | 1,25 x 4.096 = unos 5.100 | Promedio de 20 rondas: 5.074. La menor, 1.757; la mayor, 10.367 |
| Igualar la dada | 16.777.216 | Ronda 2: 11.134.070. Ronda 6: 2.230.618. Promedio de 40 rondas: 16.450.712 |
| Cuántas veces más | Unas 3.300 | Con los promedios, unas 3.200 |

Está bien si en la predicción pusiste 4.096 o 4.800 para la pareja: son otras formas de redondear la misma cuenta. No está bien 8 millones: la tarea no se parte por la mitad.

- `vistas` guarda, para cada huella recortada, el texto que la dio. El intento 100 se compara con los 99 anteriores.
- En `par-a.txt` y `par-b.txt` coinciden los 6 primeros dígitos, `b1a8a1`, y nada más: las huellas enteras son distintas. No encontraste una colisión de SHA-256, sino de una versión recortada.
- `buscar_dado` no necesita un diccionario, porque compara siempre con una sola huella:

  ```python
  def buscar_dado(ronda):
      buscada = recortada(DADO)
      intentos = 0
      while True:
          intentos = intentos + 1
          texto = f"Plantilla de prueba {ronda}-{intentos}"
          if recortada(texto) == buscada:
              return intentos, texto
  ```

- **La tabla de 40 rondas.** El promedio queda cerca de la cuenta. La mitad de las rondas queda por debajo de 10,5 millones, porque unas pocas muy largas, como la de 91 millones, suben el promedio. Por eso una ronda sola no confirma ni desmiente la cuenta.

**Los 6 dígitos por teléfono: no.** Igualar una huella recortada llevó 6 segundos en la máquina de prueba. Quien quiera cambiar una medida puede probar variantes de su plantilla falsa, por ejemplo agregando espacios, hasta que los 6 dígitos coincidan. Para una bajada cortada alcanzaría, pero el taller pide detectar un cambio a propósito.

**Lo que esto no demuestra:** que SHA-256 entero sea imposible de igualar. Muestra cómo crece la cuenta con el largo. Que no haya un camino más corto lo sostienen los años de estudio del algoritmo, no este conteo.

## 4. Cambiar el archivo y la lista

| Control | `borde` | `escalera` | `roseton` |
| --- | --- | --- | --- |
| Lunes, con la lista de la carpeta | OK | OK | OK |
| Martes, con la pieza agregada | OK | OK | **FAILED** |
| Martes, con la lista rehecha | OK | OK | **OK** |
| Miércoles, con el cuaderno del lunes | OK | OK | **FAILED** |
| Miércoles, con el cuaderno del miércoles | OK | OK | **OK** |

- Para rehacer la lista alcanzó con el mismo comando que usa el taller. No hizo falta ningún secreto: SHA-256 no lleva clave.
- El cuaderno del lunes avisa porque se anotó antes. El del miércoles se anotó sobre la plantilla ya cambiada: está bien guardado y confirma el cambio.

Una tabla posible para el lugar de la lista:

| Lugar | Quién puede escribir | Quién la actualiza | Cuándo falla |
| --- | --- | --- | --- |
| La misma carpeta | Quien publica plantillas | Cualquiera de ellos | Si alguien consigue esa cuenta |
| Otra página, con una cuenta aparte | Solo la encargada | Ella, al aprobar un cambio | Si consiguen también esa cuenta, o si actualiza sin mirar |
| Papel, entregado en mano | Nadie, después de impreso | La encargada, con otra impresión | Si queda vieja y alguien se acostumbra a ignorar los `FAILED` |

Elegir la segunda o la tercera está bien, si dijiste quién la actualiza. La primera sirve solo para notar daños en la bajada.

**Lo que esto no demuestra:** quién agregó la pieza, ni que la lista del lunes fuera la correcta. Si alguien había entrado el domingo, el cuaderno del lunes ya anotó el cambio.

## 5. Seis situaciones

La ronda 3:

| | Respuesta | Qué lo decide |
| --- | --- | --- |
| A | `tarde` | El programa calculó la lista esa noche, con la plantilla ya cambiada |
| B | `alcance` | El agente puede escribir en los dos lugares. No hace falta mala intención |
| C | `alcance` | Hay dos páginas y una sola cuenta |
| D | `avisa` | La lista está fuera de alcance y se anotó antes |
| E | `tarde` | El cuaderno está bien guardado, pero anotó lo que ya había cambiado |
| F | `avisa` | Lo que cambió es la lista. Da `FAILED` igual, y las plantillas están bien |

En las otras rondas cambian las situaciones y el orden. Si `check.sh` dice «Todo coincide», tu decisión es correcta.

La F es la que más confunde: un `FAILED` no acusa al archivo. Dice que los dos no se corresponden.

## 6. Los relojes de torre

**Dictamen:**

1. **Sin sustento.** C compara con una lista que el agente regeneró el 6 de marzo (E), así que describe los archivos como estaban ese día. Además, D lo contradice para `sur.cfg`. También vale «equivocado», si lo apoyaste en D.
2. **Correcto.** Lo sostienen B y D: la carta se escribió el 3 de marzo, la tiene Iván y trae las huellas enteras. No dice si en el medio cambiaron y volvieron, y para cargarlos hoy no hace falta saberlo.
3. **Sin sustento.** Pudo hacerlo: tiene la cuenta (A) y estuvo en la carpeta (E). Pero Ruth usa la misma cuenta, y el registro no dice que haya cambiado un contenido. Puede ser una corrección de Ruth posterior a la carta.
4. **Equivocado.** La cuenta `publicar` escribe en todo el servidor (A). Otra carpeta sigue al alcance de los mismos.
5. **Equivocado.** Con 6 dígitos, igualar una huella llevó segundos o minutos en la parte 3. La carta sirve porque está completa y fuera del servidor.

**Hoy:** se pueden cargar `norte.cfg` y `puerto.cfg`. `sur.cfg` no. A Ruth se le pregunta por teléfono o en persona si aprobó un cambio en `sur.cfg` después del 3 de marzo. No por un archivo del servidor, donde escribe la misma cuenta.

- **Si lo aprobó:** que dicte o mande la huella entera de la versión aprobada, calculada sobre **su** copia. Se carga solo si coincide. Que haya aprobado un cambio no prueba que sea este.
- **Si no lo aprobó:** no se carga. Se recupera la versión del 3 de marzo de una copia de Ruth y se la compara con la carta. Se guarda el archivo distinto para averiguar qué pasó.

**La referencia:** fuera del servidor, en un lugar donde `publicar` no escriba. La carta sirve; también una página con una cuenta que solo tenga Ruth. La actualiza ella cuando aprueba un ajuste, y no un programa cuando cambia un archivo. Aparte, conviene que el agente tenga una cuenta propia: así el registro distingue quién hizo cada cosa.

**Lo que no se puede saber:** quién cambió `sur.cfg`, cuándo, qué renglón cambió ni si el cambio era bueno.

El error más tentador es el 3. El registro del agente aparece justo entre las dos fechas, y uno completa lo que falta. E demuestra que rehízo la lista, y eso alcanza para no usarla. No alcanza para decir que cambió el ajuste.
