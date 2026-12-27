# Solución: el informe para abrir

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. La clave ajena vuelve sola.** **Evidencia:** «esta noche, cuando corra respaldo.sh: AGREGA una clave a root». Hoy es cierto que no hay ninguna. Lo que falla es «va a seguir así». **Prueba mínima:** buscar `authorized_keys` en `otro/usr/local/bin/respaldo.sh`; aparece un renglón que escribe en ese archivo. Al sacarlo y correr de nuevo `regresos otro`, ese camino dice `no`. **Qué hacía falta:** además de mirar cómo está algo, mirar qué lo va a cambiar.

**5. No se sabe por qué no abre.** **Evidencia:** SQLite dice que el archivo no es una base. No dice quién lo dejó así ni cuándo. Pudo ser un corte al copiarla o un disco que falla. **Prueba mínima:** buscar en los registros de `archivo` y de `tienda` qué pasó con la copia de las 06:00 del 16. Hasta tener algo, se escribe «no abre, y no se sabe por qué». **Qué hacía falta:** no llenar un hueco con el sospechoso que ya estaba. Que haya entrado alguien no explica todo lo que anda mal.

**7. Falta la 114.** **Evidencia:** la base nueva termina en la 113, y la 114 está confirmada. Sumada, da 151.100. **Prueba mínima:** comparar los números de las ventas con la lista de confirmadas, una por una. **Qué hacía falta:** `ok` dice que la base está bien formada, y el total es la suma de lo que hay. Ninguno de los dos sabe lo que falta. La 114 es fácil de perder: no está en ninguna copia.

## Las que se sostienen y se les parecen

- **1** es correcta: el primer camino dice `no`, e Iván entra. Habla de cómo está `otro`, sin prometer nada de mañana.
- **3** es correcta: `/usr/bin` no está en las carpetas, y `alcance.txt` lo dice.
- **4** es correcta: `ok`, y 600 donde la lista dice 6.000. Se parece a la 7, pero compara el dato con algo de afuera.
- **6** es correcta. Son dos datos distintos: lo que vale hoy y lo que se cobró ese día.
- **8** es correcta: la clave está también en `referencia/`. Es lo que viste en la parte 3.
- **9** es correcta: no tiene pago registrado, y la caja de ese día no se contó.
