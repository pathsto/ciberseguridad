# Solución: sesenta días, cuatro subas y un tope

Tus palabras y tu orden pueden ser otros. Lo que se compara es qué se decidió y qué dato lo muestra. Las salidas son de una corrida real de los programas del laboratorio, con Python 3.14.3 en macOS, el 27 de diciembre de 2026. Los gastos son inventados.

## 1. Lo que había

Cinco columnas: `fecha`, `servicio`, `region`, `etiqueta` y `gasto`. El 1 de marzo hay cinco renglones, todos en `sur-1`: 24 y 5 de máquinas, 12 de almacenamiento, 20 de base de datos y 16 del modelo. Suman 77.

## 2. Las lecturas

1. Con el gasto habitual del pasado, o con el esperado. Pide mirar también las partes: por servicio, por cuenta o proyecto, por etiqueta.
2. Sí. Recomienda estar preparados para ese aviso, atenderlo y dejarlo anotado, así nadie más lo investiga de nuevo.
3. Nada: siguen andando y cobrándose. Ese presupuesto manda avisos, y no corta.
4. Porque hay gastos que se informan con demora.
5. Por ejemplo, minar criptomonedas se vería en `maquinas`. Mandar mensajes haría aparecer un servicio que no está en `gastos.csv`. Vale cualquier par, con su motivo.

## 3. Una semana, a mano

```text
fecha       sur-1 / catalogo  sur-1 / inscripciones  suma
2027-03-08                25                      5    30
2027-03-09                24                      6    30
2027-03-10                23                      5    28
2027-03-11                25                      5    30
2027-03-12                24                      6    30
2027-03-13                24                      5    29
2027-03-14                26                      6    32
2027-03-15                24                     30    54
2027-03-16                25                     31    56
2027-03-17                23                     30    53
2027-03-18                25                     30    55
2027-03-19                24                     31    55
2027-03-20                26                      5    31
2027-03-21                24                      6    30
```

- Ordenados: 28, 29, 30, **30**, 30, 30, 32. La mediana es **30**.
- Avisa lo que pasa de **36**.
- Se salen cinco días: **15, 16, 17, 18 y 19 de marzo**. El 20 y el 21, no.
- Subió la etiqueta `inscripciones`: de 5 o 6 a 30 o 31. Son 25 más.

## 4. El programa que avisa

COMPLETAR 1:

```python
    return " / ".join(fila[columna] for columna in columnas)
```

COMPLETAR 2:

```python
    return hoy > median(semana) + MARGEN
```

COMPLETAR 3:

```python
    return [sumas.get((nombre, fecha), 0) for fecha in fechas]
```

**Por total**, tres subas:

```text
2027-03-15  total  gastó 102, mediana 79: +23
2027-03-16  total  gastó 106, mediana 79: +27
2027-03-17  total  gastó 100, mediana 79: +21
2027-03-18  total  gastó 102, mediana 81: +21
2027-03-30  total  gastó 116, mediana 78: +38
2027-03-31  total  gastó 113, mediana 79: +34
2027-04-08  total  gastó 90, mediana 78: +12
2027-04-09  total  gastó 89, mediana 78: +11
2027-04-10  total  gastó 88, mediana 79: +9
2027-04-11  total  gastó 93, mediana 79: +14
Avisos: 10.
```

**Por servicio**, cuatro:

```text
2027-03-15  maquinas  gastó 54, mediana 30: +24
2027-03-16  maquinas  gastó 56, mediana 30: +26
2027-03-17  maquinas  gastó 53, mediana 30: +23
2027-03-18  maquinas  gastó 55, mediana 32: +23
2027-03-30  modelo  gastó 52, mediana 16: +36
2027-03-31  modelo  gastó 53, mediana 16: +37
2027-04-08  almacenamiento  gastó 25, mediana 12: +13
2027-04-09  almacenamiento  gastó 24, mediana 12: +12
2027-04-10  almacenamiento  gastó 24, mediana 12: +12
2027-04-11  almacenamiento  gastó 24, mediana 12: +12
2027-04-19  maquinas  gastó 40, mediana 30: +10
2027-04-20  maquinas  gastó 40, mediana 30: +10
2027-04-21  maquinas  gastó 38, mediana 30: +8
2027-04-22  maquinas  gastó 40, mediana 31: +9
Avisos: 14.
```

La que falta por total es la del **19 de abril**. Ese día `base-datos` bajó de unos 20 créditos a unos 10, y tapó los 10 nuevos de `maquinas`.

**La diferencia con la parte 3.** A mano salían cinco días y el programa marca cuatro. Para el 19 de marzo, la semana anterior ya tiene cuatro días altos, así que su mediana es alta. El gasto de ese día seguía arriba.

**Por servicio y región**, antes de COMPLETAR 3 salen diez avisos y falta la suba del 19 de abril. `norte-2` no tiene renglones de antes, y el programa la saltea porque no junta una semana entera. No es un error que se vea: es un silencio. Con los ceros aparece:

```text
2027-03-15  maquinas / sur-1  gastó 54, mediana 30: +24
2027-03-16  maquinas / sur-1  gastó 56, mediana 30: +26
2027-03-17  maquinas / sur-1  gastó 53, mediana 30: +23
2027-03-18  maquinas / sur-1  gastó 55, mediana 32: +23
2027-03-30  modelo / sur-1  gastó 52, mediana 16: +36
2027-03-31  modelo / sur-1  gastó 53, mediana 16: +37
2027-04-08  almacenamiento / sur-1  gastó 25, mediana 12: +13
2027-04-09  almacenamiento / sur-1  gastó 24, mediana 12: +12
2027-04-10  almacenamiento / sur-1  gastó 24, mediana 12: +12
2027-04-11  almacenamiento / sur-1  gastó 24, mediana 12: +12
2027-04-19  maquinas / norte-2  gastó 10, mediana 0: +10
2027-04-20  maquinas / norte-2  gastó 10, mediana 0: +10
2027-04-21  maquinas / norte-2  gastó 10, mediana 0: +10
2027-04-22  maquinas / norte-2  gastó 10, mediana 0: +10
Avisos: 14.
```

## 5. Cuatro subas

Las explicaciones son ejemplos. Las tuyas valen si el dato las separa.

| | 15 de marzo | 30 de marzo | 8 de abril | 19 de abril |
| --- | --- | --- | --- | --- |
| **Dónde** | `maquinas`, `sur-1`, `inscripciones` | `modelo`, `sur-1`, `asistente` | `almacenamiento`, `sur-1`, `copias` | `maquinas`, `norte-2`, `sin-etiqueta` |
| **Cuánto** | Unos 25 por día | 36 y 37 | Unos 12 por día | 10 por día |
| **Al 29 de abril** | Terminó el 19 de marzo | Terminó el 31 de marzo | **Sigue** | **Sigue** |
| **Dos explicaciones** | Más público, o máquinas de otro con esa etiqueta | Más consultas, o alguien usa la clave del modelo | Más archivos propios, o alguien guarda lo suyo ahí | Una prueba de la Red, o alguien que entró |
| **Qué las separa** | Quién las prendió y para qué | Las llamadas por tarea, frente a las consultas que hubo | Qué archivos son y qué programa los dejó | Quién las creó, y qué corre adentro |
| **Lo que dice el registro** | R3: 5 máquinas chicas, hasta el 19. R1 lo anuncia y R4 las apaga | R7: la tarea `t-118`, 240 llamadas por hora durante 30 horas | R9: otra copia completa, de 1.200 GB | Nada. R10 averiguó un precio y dice que no creó nada |
| **La cuenta** | 5 × 5 = 25 | 7.200 llamadas = 72. Subió 36 + 37 = 73 | 1.200 GB = 12 | 10 son dos chicas o una mediana. No dice cuál |
| **Estado** | Cerrada | Cerrada | Cerrada | **Abierta** |

`subas.json` puede ir en cualquier orden. En la tercera, R9 alcanza. En la primera hace falta R3, y en la segunda R7: son los que dicen qué se hizo y cuánto. R1, R4 y R6 acompañan. R11 no explica ninguna suba: explica por qué el total no se movió.

**La que queda abierta.**

- **Se sabe:** desde el 19 de abril hay un gasto de 10 créditos por día en máquinas, en una región que la Red no usa, sin etiqueta, y sigue.
- **Siguen en pie:** alguien de la Red las prendió y no lo anotó, o alguien usó una credencial de la Red para prender máquinas. R10 muestra que Nahuel estaba pensando en esa región. No muestra que las haya creado, y dice lo contrario. Tampoco prueba lo segundo: el registro lo escriben a mano y puede tener olvidos.
- **Falta:** qué identidad las creó, a qué hora y desde qué dirección. Eso está en el registro de auditoría del proveedor. Y qué corre en ellas.
- **Hoy:** preguntarles a Nahuel y a Celia, y buscar esa creación en el registro de auditoría, sin esperar a la factura. Si nadie las reconoce, se tratan como un incidente: guardar una copia de lo que hay para averiguar, cortarles la red, y cambiar la credencial que las creó. Apagarlas primero también se defiende si el daño sigue, y se anota qué evidencia se pierde.

«Fue un ataque» y «fue Nahuel, que se olvidó» dicen más de lo que muestran los datos.

**De las cerradas, queda algo por hacer.** La copia doble se dejaba **una semana**, y el 29 de abril sigue. Hay que apagar una de las dos, cuando esté comprobado que la nueva se puede restaurar. Y la versión 12 del asistente volvía a probar sin tope: es la parte 7.

## 6. Lo que la señal no ve

1. **No falló.** Preguntó, y había respuesta. La regla no sabe qué estaba anunciado. Se atiende y se anota.
2. **Se perdía la de `norte-2`**, que también es de `maquinas` y empezó el 19 de abril. Mejor: «`maquinas`, `sur-1`, `inscripciones`, del 19 al 23 de abril, unos 25 créditos más por día». Lo que se salga de ahí sigue avisando.
3. El último es el **11 de abril**. El 29 gasta 24, el doble que antes. El silencio quiere decir que 24 ya es lo habitual para la regla. Una salida es dejar cada suba en una lista hasta que alguien la cierre.
4. **Dos avisos, uno por mes, y ninguno señala una suba:**

   ```text
   2027-03  aviso del 50 %, con el gasto del 2027-03-18: van 1503
   2027-03  hasta el 2027-03-31 suma 2617 de 3000
   2027-04  aviso del 50 %, con el gasto del 2027-04-18: van 1541
   2027-04  hasta el 2027-04-29 suma 2529 de 3000
   ```

   El 50 % llega a mitad de mes, como en cualquier mes normal. Al 100 % tampoco se habría apagado nada: es de solo avisos.
5. **El 31 de marzo a las 14:00.** La tarea empezó el 30 a las 9:00: son 29 horas. A 240 por hora, **6.960 llamadas, 69,60 créditos**. Nahuel la detuvo una hora después.
6. Bajarla cuesta 0,2 × 0,1 = **0,02 créditos**. Para sumar más de 6 hacen falta **más de 300** bajadas en un día. Con una alcanza para llevarse los datos. Esa lectura se busca en el registro de lecturas, si estaba encendido: muchos registros de auditoría anotan los cambios solos y las lecturas no.

## 7. Un tope que corta

Como viene, `t-118` llega a 7.200 llamadas y 72 créditos. El control va al comienzo de la vuelta, antes de llamar:

```python
        if llamadas >= TOPE:
            return "cortada", llamadas
```

Con `TOPE = 30`:

```text
t-115  lista  2 llamadas, 0.02 créditos
t-116  lista  6 llamadas, 0.06 créditos
t-117  lista  14 llamadas, 0.14 créditos
t-118  cortada  30 llamadas, 0.30 créditos
```

**Por qué 30:** es el doble de la tarea normal más larga, con algo de aire, y cuesta 0,30 créditos. Vale cualquier número entre 14 y 100 con su motivo. Cerca de 14 corta tareas buenas apenas un poco más largas. Cerca de 100 deja gastar más antes de cortar.

- **No espera ningún aviso.** Corta en la llamada 30. A 240 por hora, son 7 minutos y medio.
- **La tarea buena queda cortada.** Por eso el resultado dice `"cortada"` y no «lista»: alguien lo tiene que poder ver, y subir el tope si corresponde.
- **Falta un tope por día para todas las tareas juntas.** 500 tareas de 30 llamadas son 15.000 llamadas, 150 créditos.
- **No la frena.** El tope vive en `agente.py`, y el otro programa no pasa por ahí. Se cambia la clave, y se pone un tope también del lado del proveedor, si lo ofrece.

## 8. La ludoteca

- **Por total, ningún día.** La mediana es 34 y el gasto también.
- **Por servicio, `correo` los días 9 y 10.** Para el día 9, la mediana de los días 2 a 8 es 4, y 13 son 9 más. Para el día 10, la de los días 3 a 9 sigue siendo 4, y 14 son 10 más.
- **Día 9: cerrado.** Hay un renglón que dice qué se hizo, es el mismo servicio y el mismo día, y 900 mensajes cuestan 9 créditos.
- **Día 10: abierto.** Falta el renglón, y el del día 9 dice que el boletín sale una sola vez. Son unos 1.000 mensajes que nadie anotó.
- **Dos explicaciones:** el boletín salió de nuevo por un error, o alguien usa la cuenta de correo de la ludoteca para mandar lo suyo. Las separa la lista de envíos del día 10: a quién, con qué texto y con qué clave.
- **La frase.** «El total no se movió» es cierto y no alcanza: la base de datos bajó unos 9 el mismo día que el correo subió 9. «Lo del correo es el boletín» vale para el día 9. «No hay nada que mirar» no se sostiene.
- **No se sabe** quién mandó los mensajes del día 10, si siguió el día 11, ni si alguien leyó la lista de familias. Eso último casi no cambiaría el gasto.

El error más probable es cerrar los dos días juntos, porque son seguidos y se parecen.
