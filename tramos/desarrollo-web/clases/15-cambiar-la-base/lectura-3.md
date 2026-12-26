# Dos códigos, dos bases y una vuelta

## Quién se lleva bien con quién

La base del banco de semillas ya tiene `origen`. La página todavía no lo muestra: eso lo hace el código nuevo. Mientras dura el cambio hay dos códigos y dos bases, y pueden cruzarse.

**El código viejo con la base nueva.** Hace esto:

```sql
SELECT id, especie, cantidad FROM sobres ORDER BY id;
INSERT INTO sobres (especie, cantidad) VALUES (?, ?);
```

Las dos funcionan. La primera pide las columnas que conoce. La segunda no nombra `origen`, y la base pone el valor por defecto. Pero si la carga estuviera escrita sin los nombres de las columnas, `INSERT INTO sobres VALUES (NULL, ?, ?)`, fallaría: `table sobres has 4 columns but 3 values were supplied`.

**El código nuevo con la base vieja.** Pide `origen`, que no está: `no such column: origen`. Quien abre la página ve un error.

De ahí sale el orden. **El código nuevo no se tiene que encontrar nunca con la base vieja:**

1. cerrar la aplicación;
2. correr la migración, que hace la copia;
3. comparar las filas de antes y de después;
4. poner en marcha el código nuevo.

Si el código viejo se lleva bien con la base nueva, después del paso 3 se puede reabrir con ese y dejar el nuevo para otro día. Si no, primero se corrige el código viejo, o la aplicación queda cerrada hasta el final.

## Dos maneras de volver

Algo salió mal y hay que volver. ¿Qué cosa? No es una sola pregunta.

**Volver el código.** Se pone otra vez la página vieja y la base queda migrada. Se puede si se llevan bien. No se pierde ningún dato: la columna sigue ahí, aunque nadie la muestre.

**Volver a la copia.** Se usa la base de antes. Todo lo que pasó después de la copia no está:

- las filas cargadas después;
- los **cambios** en filas que ya estaban, como una cantidad corregida;
- lo que alguien escribió en la columna nueva.

Y pide volver también el código, porque la copia es una base vieja.

Si lo que falla es una página, alcanza con lo primero. La copia es para cuando la migración arruinó los datos y no hay una manera más chica de corregirlos. Con cada hora de uso, volver a ella cuesta más.

## Cuánto se pierde

Contar filas ayuda, y no muestra todo. Si la copia tiene 3 sobres y la base 5, faltarían 2. Pero si alguien corrigió la cantidad del zapallo, las dos tienen esa fila y ninguna cuenta cambia. Hay que comparar en dos pasos: qué `id` no están en la copia, y qué filas están en las dos y no dicen lo mismo.

Al volver, la copia se pasa a **un archivo nuevo**. La base migrada se guarda aparte: es el único lugar donde quedó lo que falta, y de ahí se puede rescatar.

## Para decidir sin ayuda

Caso ficticio. Una orquesta de barrio lleva sus instrumentos prestados en una base. Decidí qué harías en cada situación y qué mirarías para comprobarlo. La lectura no lo resuelve.

- La migración agregó `estuche` con `DEFAULT 'con estuche'`. A la semana, alguien nota que muchos violines viejos figuran con estuche y no lo tienen.
- Pusieron en marcha el código nuevo y recién después la migración, que tardó diez minutos. En esos diez minutos hubo quejas.
- La migración se cortó dos veces y anduvo a la tercera. Hay tres copias, y entre un intento y otro la aplicación estuvo abierta.

## Para llevarte

- Una columna nueva habla de todas las filas viejas. Decidí qué dice, y probala con filas.
- La copia va primero y con otro nombre en cada intento. Después, la columna y el número en una sola transacción, que abrís vos.
- El código nuevo no se tiene que encontrar con la base vieja. De ahí sale el orden.
- Volver el código no pierde datos; volver a la copia, sí. Contá filas nuevas y también cambios.

> **Fuente:** que una carga que no nombra una columna recibe su valor por defecto, de [INSERT](https://www.sqlite.org/lang_insert.html), y que `VACUUM INTO` da una copia de un momento, de [VACUUM](https://www.sqlite.org/lang_vacuum.html), los dos del proyecto SQLite, de dominio público; cambios: traducción, resumen y ejemplos propios. Los cruces entre códigos y bases, los mensajes y las cuentas se comprobaron en la prueba del laboratorio. El orden de los pasos y las dos maneras de volver son una elaboración propia a partir de esas pruebas.
