# Solución: el informe del jueves

Las que no se sostienen son la **2**, la **5** y la **8**.

## Las tres

**2. Llegar tarde no es faltar.** **Evidencia:** `flujos` de `agentes` tiene 168 horas distintas con señal. **Prueba mínima:** contar `COUNT(DISTINCT substr(hora, 1, 13))` para esa fuente; se esperan 168. Los registros de la mañana tienen `hora` de 8 a 13 y `hora_llegada` después de las 16. **Qué hacía falta:** separar qué se sabe hoy de qué se sabía el jueves al mediodía.

**5. Una cuenta no es una persona.** **Evidencia:** el registro dice que actuó `tluna`, desde 10.4.1.21, que no es el puesto de Tomás, y después de 11 fallos. `identidades` dice de quién es la cuenta, no quién escribió la clave. **Prueba mínima:** buscar un evento que muestre a Tomás en `puesto-1` a esa hora. No hay ninguno; que tampoco haya uno que lo ubique en otro lado deja la pregunta abierta. **Qué hacía falta:** escribir «la cuenta de Tomás» y preguntarle.

**8. El hueco existe y no explica este silencio.** **Evidencia:** `flujos.csv:493` está en la tabla, a las 15:19:37. Las señales faltan desde las 16. **Prueba mínima:** correr R3 corregida sobre los mismos registros; se espera que avise por ese evento, y avisa. No faltaba el dato: fallaba la consulta. **Qué hacía falta:** mirar la hora del hueco antes de usarlo como explicación.

## Las que se sostienen y se les parecen

- **1** se parece a la 2. Acá sí faltan: hay 163 horas distintas, y cinco señales repetidas completan las 168 filas.
- **3** es correcta: es un ingreso fallido de `practicante`. Sacarlo de la tabla escondería que alguien probó un nombre desconocido.
- **4** es correcta: el permiso es para `archivos` y la exportación fue en `catalogo`.
- **6** es correcta. Corregidas, las horas quedan a 4 segundos, y los márgenes de los dos relojes suman 4.
- **7** se parece a la 5 y se queda en lo que dice el registro: el tamaño no es el contenido.
- **9** es correcta: es `flujos.csv:493`. Se comprueba corriendo `semana.py alertas` antes y después.
