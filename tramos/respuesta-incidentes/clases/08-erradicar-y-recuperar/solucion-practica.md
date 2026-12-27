# Solución: volver a abrir la tienda

Tus frases pueden ser otras. Las salidas de esta página son reales: salieron de `equipo.py`, `base.py` y `find` con los archivos del laboratorio. El caso y sus números son inventados. Los archivos completos están en `solucion/`.

## 1. Tres textos

- **Las copias posteriores al ataque:** «Care should be taken not to reinstall the machine from backups taken later than the compromise».
- **RS.MI-02** habla de eliminar «persistence mechanisms and entry points»: lo que quedó para volver y los puntos de entrada.
- **RC.RP-03,** antes de usar las copias: buscar en ellas señales del ataque, archivos dañados y otros problemas. **RC.RP-05,** antes de ponerlo en producción: revisar lo que ya se restauró y arreglar la causa, «remediate the root causes of the incident before production use».
- **§2.3.4:** saber lo básico de qué buscaba quien entró, o que alguien con experiencia confirme que no se ve, y tener mucha confianza en que se sabe cómo mantiene el acceso, o en que no buscaba quedarse. **La causa completa no siempre hace falta:** «discovering the full root cause is not always achievable». Se puede seguir investigando mientras se recupera.

## 2. Dos árboles

Entraron a `root` con la clave que termina en `W3PN`, la de una notebook que Iván ya no tiene.

```text
$ find trabajo/sospechoso -type f -newermt 2027-08-01 | sort
trabajo/sospechoso/etc/cron.d/sincronizar
trabajo/sospechoso/etc/sudoers.d/tienda
trabajo/sospechoso/home/lucia/.ssh/authorized_keys
trabajo/sospechoso/root/.ssh/authorized_keys
trabajo/sospechoso/usr/local/lib/sincronizar.sh
```

**De los archivos con un cambio que nadie explica, falta `respaldo.sh`.** También faltan cuatro con cambios legítimos, que son de antes de agosto o de un archivo borrado.

Cambiaron diez archivos y son trece cambios. Siete los explica un trabajo:

| Archivo | Cambio | Trabajo |
| --- | --- | --- |
| `/etc/tienda.conf` | Los avisos llegan también a Omar | T-31 |
| `/usr/local/bin/respaldo.sh` | Siete días en lugar de cinco | T-33 |
| `/usr/local/bin/reporte-semanal.sh` y su tarea en `/etc/cron.d/` | Nuevos: cuentan como dos cambios | T-34 |
| `/home/lucia/.ssh/authorized_keys` | La clave `7Q2M` | T-36 |
| `/etc/cron.d/aviso-viejo` | Se borró | T-38 |
| `/etc/sudoers.d/tienda` | Lucía puede recargar la tienda | T-39 |

**Los otros seis no los explica nadie.** Son las cuatro formas de volver:

1. **Una clave agregada,** `K9XD`, en `lucia` y en `root`. En `lucia` está al lado de la del T-36, y su comentario dice `lucia@notebook`, igual que la verdadera. El comentario lo escribe cualquiera.
2. **Una tarea programada,** `sincronizar`, con el programa que corre: dos archivos.
3. **Una regla de `sudo`:** `lucia ALL=(ALL) NOPASSWD: ALL`, que deja hacer todo sin contraseña. Está debajo de la regla legítima.
4. **Una línea en `respaldo.sh`,** que agrega la clave `K9XD` a `root` cada mañana. Por eso ahí aparece tres veces: corrió el 15, el 16 y el 17.

**El T-35 no aparece** porque actualizó programas de `/usr/bin` y otros lugares que no están en las carpetas. **Lo que no cambió también importa:** la clave `W3PN` está en los dos árboles.

**Las dos fechas de `respaldo.sh`.** La de contenido dice `2027-05-20T15:10:00Z`, justo la del T-33. La de metadatos, `2027-08-14T22:55:18Z`, con la sesión ajena abierta. Alguien atrasó la primera, para que pareciera el trabajo de Iván. La segunda no la atrasa `touch`. No prueba qué cambió: eso lo mostró `diff`.

## 3. Sacar, cerrar y decidir

- **`radio`: reinstalar.** Tuvo permisos de `root` y nadie miró los programas del sistema, el arranque ni la memoria. Pudo cambiar cualquiera de esas cosas.
- **`club`: limpiar puede alcanzar.** La cuenta podía escribir en dos carpetas, y se compararon enteras. Los programas del sistema también, y los registros de afuera no muestran más permisos. **Reinstalar también vale:** es más prudente y cuesta más trabajo. Lo que no vale es elegir por lo que se encontró: un solo archivo ajeno no dice que haya uno solo.

En `sospechoso/` abren los cinco:

```text
Cada regreso, sobre trabajo/sospechoso
  la clave por la que entraron            ABRE root
  una clave que nadie explica             ABRE root (K9XD), lucia (K9XD)
  una tarea que nadie explica             CORRE */30 * * * * root /usr/local/lib/sincronizar.sh
  un permiso de sudo que nadie explica    PERMITE lucia: ALL, sin contraseña
  esta noche, cuando corra respaldo.sh    AGREGA una clave a root
```

En `reparado/`, con los siete cambios legítimos y sin tocar la entrada:

```text
Cada regreso, sobre trabajo/reparado
  la clave por la que entraron            ABRE root
  una clave que nadie explica             no
  una tarea que nadie explica             no
  un permiso de sudo que nadie explica    no
  esta noche, cuando corra respaldo.sh    no
```

**Se puede volver igual,** con todos los permisos. No quedó nada de lo que dejaron, y el equipo nuevo habría nacido con la puerta de siempre. Se cierra sacando un renglón de `root/.ssh/authorized_keys`, el que termina en `W3PN`. El de Iván, `2B6H`, queda.

**Tres archivos no se podían copiar enteros:** el `authorized_keys` de Lucía, la regla de `sudo` y `respaldo.sh`. Cada uno tiene un cambio legítimo y uno ajeno. Copiarlos de `sospechoso/` trae el regreso; dejar el de `referencia/` pierde un trabajo. También vale partir de `sospechoso/` y sacar: el verificador mira cómo quedó, no por dónde empezaste.

## 4. Cuatro copias

| Copia | Abre | `integrity_check` | Dato alterado | Sirve |
| --- | --- | --- | --- | --- |
| `copia-14` | Sí | `ok` | Ninguno: coincide con la lista y con el registro | **Sí** |
| `copia-15` | Sí | `ok` | Taza: 600 | No |
| `copia-16` | No | No contestó | No se sabe | No |
| `copia-17` | Sí | `ok` | Taza: 600. Remera: 1.800. Disco de coplas: 1.200, por la operación 110 | No |

- **El primer dato alterado es el precio de la Taza,** en `copia-15`. Cambió entre las 06:00 del 14 y las 06:00 del 15. La hora exacta no se sabe: no pasó por el registro. Es razonable pensar que fue con la sesión abierta, desde las 22:40. Es una deducción.
- **El Cuaderno a 5.500 no está alterado:** lo explica la 105.
- **`copia-16` puede haber tenido datos buenos o malos.** Que no abra no dice que la haya roto quien entró.
- **¿Por qué confiar en `copia-14`?** Es de antes de la entrada, desde `tienda` no se la podía cambiar y coincide con una lista impresa.

## 5. Una base nueva

- **Ya están:** 101, 102 y 103. La 103 es de las 05:50, diez minutos antes de la copia.
- **Se cargan:** 104, 105, 106, 108, 109, 111, 112, 113 y 114. La 114 no está en ninguna copia: solo en el registro.
- **No se carga:** la 110. Lucía no la hizo, y vino de la dirección ajena.
- **Dudosa:** la 107.

La cuenta: `copia-14` suma 80.000. Las siete ventas que se cargan son 16.000 + 22.000 + 1.200 + 12.000 + 2.400 + 9.500 + 8.000 = 71.100.

```text
nueva: integrity_check: ok
  1  Remera            18000
  2  Bolsa de tela      8000
  3  Cuaderno           5500
  4  Taza               6000
  5  Disco de coplas   12000
  6  Calco               900
  7  Gorra              9500
  ventas: 14, de la 97 a la 114. Total: 151100
```

**`copia-17` también tiene 14 ventas, y no son las mismas:** ahí está la 107 y falta la 114. Por eso se comparan las filas y el total, no solo la cantidad.

**La 108 se carga a 600** porque eso se cobró. Ponerle 6.000 anotaría plata que nunca entró. La 112 es igual. Con esas dos personas hay que hablar: qué se les dice lo decide Marta, y no se arregla en la base.

## 6. Antes de abrir

Un informe posible:

```text
dudosa: La 107, tres remeras por 54000, del 14 a las 23:05Z. Falta contar la caja de ese día y ver si alguien retiró las remeras
para_abrir: La clave W3PN no entra, probado desde otro equipo; tienda está recién instalada y al día, con lo de reparado/ encima; los precios son los de la lista más la 105 y la 111; Lucía entra y registra una venta de prueba, y se borra
vuelvo_atras_si: Aparece una clave, una tarea o un permiso que no está en la lista de trabajos, o un precio que cambia sin su operación. Se aísla otra vez y avisa Iván
se_vigila_hasta: 2027-08-26T12:00Z. Incluye siete noches de respaldo y un reporte de los lunes
```

- **La 107** no se carga ni se borra de la historia. Es de cuando la sesión ajena estaba abierta, y también pudo ser una venta en efectivo.
- **Hasta cuándo:** el respaldo corre todos los días a las 06:00 y el reporte, los lunes a las 11:00. El primer lunes después de abrir es el 23. Vigilar hasta antes también pasa, con una pregunta: esa tarea no se habría visto correr ninguna vez.

Una bitácora posible:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-08-18T13:00:00Z,2027-08-18T13:02:00Z,marta,decision,Reinstalar tienda en lugar de limpiarla,"Entraron como root y hay partes que nadie miró, como los programas del sistema",linea-de-tiempo.csv y alcance.txt,
2,2027-08-18T14:10:00Z,2027-08-18T14:12:00Z,ivan,accion,Sacar la clave W3PN de lo que va a ir al equipo nuevo,Es la clave por la que entraron y nadie de la radio la usa,equipo.py regresos reparado: los cinco dicen no,
3,2027-08-18T16:30:00Z,2027-08-18T16:31:00Z,ivan,decision,Restaurar desde copia-14,Es la última copia sin datos alterados y es de antes de la entrada,base.py ver y copias.csv,
4,2027-08-18T17:15:00Z,2027-08-18T17:16:00Z,ivan,accion,Cargar nueve operaciones en la base nueva,Están confirmadas y no estaban en copia-14,decisiones.csv,
5,2027-08-18T17:20:00Z,2027-08-18T17:22:00Z,ivan,pregunta,¿La venta 107 existió?,No tiene pago registrado y la caja de ese día no se contó,confirmaciones.csv,
```

**Lo que esto no prueba.** El verificador miró carpetas y una base. No instaló nada, no probó conexiones y no dice quién entró ni qué se llevó.

## 7. La biblioteca de herramientas

1. **Que la referencia es de después de la entrada.** Se guardó casi once horas más tarde: lo que hayan dejado esa noche está en los dos lados, y `diff` no lo muestra. La tarea `inventario` figura en la lista, y conviene leerla para ver si hace solo eso. La clave `soporte@remoto` es igual en los dos lados y nadie la conoce: que no haya cambiado no la explica.
2. **Reinstalar.** Con `sudo` para todo, quien entró pudo actuar como `root`. No se revisaron los programas del sistema, y no hay ninguna referencia anterior. La configuración se arma de nuevo, y cada renglón tiene que poder explicarse.
3. **La del 3 de septiembre.** Es de antes de la entrada, y el depósito es el que corresponde. El primer dato alterado aparece en la del 4. De la del 5 no se sabe qué tenía. La del 6 está bien formada, y el depósito está mal.
4. - **200:** ya está en la copia del 3.
   - **201:** se carga.
   - **202:** dudosa. Es de cuando ya habían entrado y no tiene firma. Falta mirar el estante.
   - **203:** se carga. Es posterior a la entrada, y la ficha firmada la confirma.
5. **Con la contraseña de `mostrador`,** que nadie cambió. Y con la clave `soporte@remoto`, si vuelve con la configuración.
6. Por ejemplo. **Para abrir:** la contraseña vieja de `mostrador` no entra, y en `authorized_keys` de `root` está solo la clave de Carla. **Volver atrás:** un depósito que cambia sin su operación; Carla aísla el equipo. **Vigilar:** una semana, hasta el 14 de septiembre a las 12:00 UTC, si se abre el 7, y que `inventario` haya corrido al menos una vez.

## El equipo que faltaba en la segunda lectura

**`sonido`: reinstalar.** La cuenta es común de nombre, pero puede usar `sudo` para todo: quien entró pudo actuar como `root`. Mirar su carpeta entera no alcanza, porque no era lo único que podía cambiar.

## El vivero de la tercera lectura

**Desde la copia del martes:** es la última con la lavanda a 900, y es de antes de la entrada. **Se carga** la venta del martes a las 10:00, que tiene su pago y es posterior a esa copia. **Se anota como dudosa** la del miércoles a las 2:00, con lo que falta para resolverla. La del miércoles da `ok` y no sirve: el control no sabe cuánto vale la lavanda.
