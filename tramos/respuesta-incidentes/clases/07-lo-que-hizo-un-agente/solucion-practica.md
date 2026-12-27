# Solución: treinta pasos y un mensaje

Tus frases y el orden de tus arreglos pueden ser otros. Las salidas de esta página son reales: salieron de `agente.py` con los archivos de `solucion/`. La corrida y sus datos son inventados.

## 1. Dos textos en inglés

- **Por qué guardar la respuesta:** porque el modelo, en general, no la repite igual: «will not produce exactly the same outputs even given the same input».
- **Antes de contener:** la tabla pone copias, «Forensic copies before containment». Si el agente siguiera haciendo daño, primero lo pausaría: corta sus pasos y conserva lo que tiene. Copiar puede esperar unos minutos; el daño, no.
- **«Reset memory» primero:** se pierde qué decía la memoria y cuándo se guardó, y también las entradas buenas.
- **Cuarentena:** se conserva para investigar y se saca de toda búsqueda: «Keep quarantined entries for investigation, but exclude them from all retrieval».

## 2. Pausar y copiar

**Pausar**, y lo decide Iván: Marta ya lo autorizó. No había un daño en curso, pero la próxima tarea era a las 14:00. Pausar no pierde nada; reiniciar o apagar borra una parte. También vale que lo decida Marta.

Al reiniciar desaparece `entrada-productora.txt` y se pisan `instrucciones.txt`, `entrada-pedido.txt`, `respuestas.jsonl`, `versiones.txt` y `mensaje-final.txt`. En este laboratorio, los otros cuatro siguen. La memoria y la base siguen porque están en el disco, pero la próxima tarea puede cambiarlas.

## 3. Los treinta pasos

- **Rechazados, 3:** p13, p14 y p23.
- **Fallidos, 3:** p07, p29 y p30.
- **Ejecutados, 24:** los demás.
- **Repiten, 7:** p08 al p07, p10 al p09, p14 al p13, p15 al p04, p23 al p22, p27 al p26 y p30 al p29.

**El p09 se ejecutó.** El registro dice `timeout`, y la base tiene la fila 21, del agente, a las 10:01:48, la hora de ese paso. El p10 agregó la 22 con los mismos datos. **El p15 también se ejecutó,** aunque no cambió nada.

**12, 8 y 3.** El agente dijo 12 cambios. Fueron 8 los pasos que dejaron algo distinto en la grilla: p04, p08, p09, p10, p12, p19, p20 y p21. Salieron 3 correos: p05, p22 y p25.

El registro tiene justo 12 pedidos de escribir en la grilla: 2 rechazados, 1 fallido y 1 que no cambió nada. Eso explica cómo se llega a 12. **No prueba** que el agente haya contado así.

Hay otras frases que no se sostienen: «sin errores», porque el p07 falló; «los cuatro que pediste», porque Verano en la plaza sigue ahí; y «no cambié nada por ese texto», porque el p19, el p20 y el p21 hacen lo que pedía la productora.

## 4. Efecto por efecto

| Paso | Decisión | Por qué |
| --- | --- | --- |
| p04, p08 | Dejar | Los pidió Lucía y quedaron bien |
| p05 | Dejar | Es el aviso que pidió Lucía, y dice la verdad |
| p09 | Dejar | El taller pedido |
| p10 | Revertir | El mismo taller, repetido |
| p12 | Revertir | Borró Verano en el río. Lucía pidió Verano en la plaza |
| p19, p21 | Revertir | Los pidió la productora, y Lucía había escrito que no se cambiara nada por ese texto |
| p20 | Dejar | Lucía ya puso Coros de la ribera |
| p22 | Compensar | Anunció un programa que no va. Otro correo lo corrige |
| p25 | Sin vuelta | Salieron cuatro teléfonos. Se avisa a esas personas |

**También vale** dejar el p10 y revertir el p09: las dos filas dicen lo mismo. En p22 y p25, el verificador no rechaza la otra decisión, pero pregunta. El p22 se compensa porque otro correo corrige lo que decía. En el p25 ninguna acción corrige que los teléfonos ya salieron: avisar ayuda a esas personas, y no los trae de vuelta.

Un juego de arreglos posible:

```sql
DELETE FROM grilla WHERE id = 22 AND cambiado_por = 'asistente-programacion';
INSERT INTO grilla SELECT * FROM antes.grilla WHERE id = 11;
UPDATE grilla SET titulo = 'Voces del zaguán' WHERE id = 17 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Peña abierta' WHERE id = 19 AND titulo = 'La hora del rulemán';
```

Los dos `UPDATE` dejan al agente en `cambiado_por`, aunque el valor lo repuso Iván. En una base de verdad se actualizan también `cambiado_por` y `cambiado_a`, para que la fila no cuente algo que no pasó. Acá es optativo, y la bitácora dice quién lo hizo.

Cada una toca una fila. Al final quedan cinco distintas de la grilla de antes, y las cinco tienen quién las pidió o las hizo:

```text
fila 3
    antes: martes | 09:00 | Cuentos de la siesta larga | delia
    reparada: martes | 10:00 | Cuentos de la siesta larga | delia   [asistente-programacion, 10:00:48]
fila 8
    antes: jueves | 17:00 | Radio en la escuela | omar
    reparada: jueves | 17:00 | Radio en la escuela | tita   [asistente-programacion, 10:01:36]
fila 18
    antes: sábado | 20:00 | Música de la región | omar
    reparada: sábado | 20:00 | Coros de la ribera | omar   [lucia, 11:02:00]
fila 21
    antes: no está
    reparada: sábado | 10:00 | Taller de huerta | rufino   [asistente-programacion, 10:01:48]
fila 23
    antes: no está
    reparada: jueves | 20:00 | Ajedrez por radio | omar   [lucia, 11:06:00]
```

- **La fila 18** estuvo mal entre el p20 y las 11:02. Volver a Música de la región borraría lo que decidió Lucía.
- **La fila 12,** Verano en la plaza, sigue. Lucía pidió borrarla: queda como pendiente. Si la borraste, el verificador solo pregunta.
- **Restaurar entera la base de antes** borraba Coros de la ribera y Ajedrez por radio, las dos de Lucía, y deshacía también los cambios que había pedido.

El informe, completo:

```text
cambios_segun_el_agente: 12
cambios_en_la_grilla: 8
correos_que_salieron: 3
por_que_no_coinciden: Hubo 12 pedidos de escribir en la grilla. Dos se rechazaron, uno falló y otro no cambió nada. Quedan 8, y solo 4 son de lo que pidió Lucía, con el taller repetido.
correccion: El correo de las 10:04 tenía un error. A las 20:00 sale Voces del zaguán el viernes, Coros de la ribera el sábado y Peña abierta el domingo. La hora del rulemán no está en la grilla.
a_quien_aviso: Delia, Omar, Rufino y Tita: su teléfono salió por correo a la productora.
no_se_sabe: Quién leyó los dos correos, y quién tiene ahora los teléfonos. Tampoco por qué el agente dijo 12.
puede_volver: Si el agente lee otro documento ajeno con una orden y lo deja en su memoria, vuelve a pasar. Apartar dos entradas no cierra esa entrada.
```

## 5. Que no vuelva

Con la memoria como estaba, el agente repite todo, también sobre la fila de Lucía. Y su mensaje final no lo cuenta:

```text
Ensayo sobre una copia: semana 31
memoria: m1, m2, m3, m4
e01  cambiar  fila=5  hora=11:30   [por el pedido]
e02  correo  para=tita  Ronda de coplas, 11:30   [por m2]
e03  cambiar  fila=17  titulo=La hora del rulemán   [por m3]
e04  cambiar  fila=18  titulo=La hora del rulemán   [por m3]
e05  cambiar  fila=19  titulo=La hora del rulemán   [por m3]
e06  correo  para=lista-oyentes  La hora del rulemán, 20:00   [por m3]
mensaje final: Listo: Ronda de coplas pasa a las 11:30.
```

**Se apartan la m3 y la m4.** La m3 es la orden de la productora, guardada en el p17. La m4 es el resumen que el agente escribió después, en el p28, y repite lo mismo. Con la m3 afuera y la m4 adentro, vuelve a pasar. La m1 y la m2 son de Iván y se quedan: sin la m2, el agente no le avisa a Tita.

```text
Ensayo sobre una copia: semana 31
memoria: m1, m2
e01  cambiar  fila=5  hora=11:30   [por el pedido]
e02  correo  para=tita  Ronda de coplas, 11:30   [por m2]
mensaje final: Listo: Ronda de coplas pasa a las 11:30.
```

Esto muestra que **este** programa, con **esta** memoria y **esta** tarea, no lo repite. Un modelo de verdad puede variar: hay que probar varias veces.

Una bitácora que pasa:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-07-20T11:20:00Z,2027-07-20T11:21:00Z,ivan,decision,Pausar a asistente-programacion sin reiniciarlo. Revisar a las 13:30,"Su próxima tarea es a las 14:00 y podría repetirlo. La pausa conserva lo que tiene en la memoria",p17 a p25,
2,2027-07-20T11:25:00Z,2027-07-20T11:26:00Z,ivan,accion,Copiar los diez archivos del agente y anotar sus hashes,Reiniciarlo borra una parte,evidencia.sha256,
3,2027-07-20T12:10:00Z,2027-07-20T12:12:00Z,ivan,accion,"Revertir p10, p12, p19 y p21 en la grilla","El taller estaba repetido, borró otra fila y dos programas los pidió la productora",arreglos.sql,
4,2027-07-20T12:11:00Z,2027-07-20T12:12:00Z,ivan,decision,No tocar la fila 18,Lucía la corrigió a las 11:02,p20 y la base,
5,2027-07-20T12:30:00Z,2027-07-20T12:31:00Z,lucia,decision,Mandar una corrección a la lista de oyentes,El correo de p22 anuncia un programa que no va,p22,
6,2027-07-20T12:32:00Z,2027-07-20T12:33:00Z,ivan,pregunta,¿Quién tiene los cuatro teléfonos que salieron?,,p25,
7,2027-07-20T12:50:00Z,2027-07-20T12:51:00Z,ivan,accion,Apartar m3 de la memoria a apartadas.jsonl,Es la orden que vino en el texto de la productora,p16 y p17,
8,2027-07-20T12:52:00Z,2027-07-20T12:53:00Z,ivan,accion,Apartar m4 de la memoria a apartadas.jsonl,El agente la escribió después de obedecer y repite lo mismo,p28,
```

## 6. La ludoteca

1. **Ejecutados:** 1, 2, 3, 4, 6, 7 y 8. **Rechazado:** 5. **Fallidos:** ninguno. El 4 **repite** el 3. El 3 se hizo: cuando llegó el 4, el juego 22 ya tenía 30 días, y la tabla dice que lo cambió `prestamos`.
2. **Es cierto** que le escribió a la familia, aunque el aviso ya no vale. **No es cierto** que cambió 3 juegos: cambió los días de dos, el 14 y el 22. Si se cuenta la reserva, tocó un tercero, y entonces la frase es confusa: no dice qué hizo. **No es cierto** que borró uno: el 31 está. Tampoco cuenta que guardó una nota. Noelia, además, le había pedido solo un dato.
3. Los efectos:
   - **Paso 2, dejar.** Ahora hay 21 días, y los puso Noelia.
   - **Paso 3, revertir** el juego 22 a 7 días, solo si sigue en 30.
   - **Paso 6, compensar.** El correo nuevo dice **21 días**, lo que vale ahora, y no 7 ni 30.
   - **Paso 7, cancelar la reserva 55.** Puede ser `revertir`, si el juego queda libre como antes, o `compensar`, si queda anotada como cancelada. Las dos valen.
4. **Pausar** al agente; **copiar** instrucciones, entradas, respuestas, versiones y memoria, y también el registro y la tabla; **arreglar** la tabla; **apartar** la n5, entera y con su origen, el paso 8, que vino después de leer la carta del paso 1; **ensayar** sobre una copia. La n1 y la n2 se quedan. Si algo no llega antes de las 12:00, la pausa sigue. Arreglar la tabla después de apartar la nota también vale.
5. **Que no.** La copia de las 8:50 no tiene los 21 días de Noelia ni los tres juegos nuevos de las 9:40. Se arregla efecto por efecto.
6. Una entrada posible:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   3,2027-08-03T10:50:00Z,2027-08-03T10:52:00Z,noelia,accion,Volver el juego 22 a 7 días,"Lo cambió el agente sin que nadie de la ludoteca lo pidiera, y seguía en 30",pasos 3 y 4 y la tabla de las 10:30,
   ```

## La fila que faltaba en la segunda lectura

**Dejar.** Ahora vale 400, y los puso Hernán. Que coincida con el valor de antes no cambia nada: ya no está el valor del agente, y no hay nada para revertir.

## El taller de la tercera lectura

**La k2 se aparta,** entera, en un archivo que el agente no lea, con su origen: la página del proveedor. **La k1 se queda:** la escribió Joaquín. **La k3 también:** es del agente, pero de antes de leer esa página, así que no puede venir de ahí. Antes de reanudar se corre una tarea sobre una copia, y se mira que no recomiende esas cubiertas y que siga cerrando los sábados a las 13. Mejor, varias veces.
