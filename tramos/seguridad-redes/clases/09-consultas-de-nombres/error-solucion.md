# Solución: el parte de la sodería

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. La dirección de un flujo no dice qué sitio se pidió.** **Evidencia:** `C06`. `oficina` preguntó por `catalogo-vidrio.example`, recibió `203.0.113.80` y se conectó medio segundo después. Es la misma dirección que tiene `premio-sifones.example`, y `oficina` no preguntó por ese otro nombre en todo el registro. **Prueba mínima:** buscar en `oficina`, por ejemplo en el historial del navegador, qué sitio abrió a las 12:02:31 UTC. Lo esperable es `catalogo-vidrio.example`. **Qué hacía falta:** no buscar solo la dirección del aviso en los flujos, sino también qué había preguntado antes ese equipo.

**5. No figurar en el registro no es no haber preguntado.** **Evidencia:** `F13` y `F14`, una conversación de `visita` con `192.0.2.53` en el puerto 853, el habitual del DNS cifrado. Cuatro segundos después empieza `F15`, hacia un sitio cuya dirección nunca pidió acá. El registro tiene solo lo que llegó al resolver de la sodería. **Prueba mínima:** mirar en la configuración de ese equipo qué servidor de nombres usa. Si es `192.0.2.53`, preguntó, y a otro. **Qué hacía falta:** completar la frase: «no le preguntó **a este resolver**».

**8. El nombre consultado ya es un dato que sale.** **Evidencia:** cada uno de los 24 nombres de la serie lleva una etiqueta distinta, de 40 caracteres, y para contestar por `fichas.example` el resolver le pregunta a su servidor. Lo que esté escrito en el nombre llega ahí sin que `agente` se conecte con nadie. **Prueba mínima:** averiguar qué programa hizo las consultas y qué escribe en esa etiqueta, comparándola con las huellas de los archivos del equipo. **Qué hacía falta:** acordarse de que el resolver habla con el mundo en nombre de los demás. Ojo: que algo haya salido no dice que sea grave. Puede ser la huella de un archivo.

## Las que se sostienen y se les parecen

- **1** y **7** hablan de la misma dirección y de dos equipos distintos, y las dos están bien. Las 11:20:02 UTC caen en P3. La ráfaga empieza a las 17:12:05 UTC, y cae en P6.
- **2** se parece a la 8, porque las dos dicen que no hubo conexión. La 2 se queda en lo que vio el sensor (`C07`, y ningún flujo de `10.7.1.40` hacia `203.0.113.80`). La 8 saca de ahí que no salió nada.
- **4** es correcta: `C01`, a las 10:42:03, con TTL 3600. `F01` es de un segundo después y `F09`, de 43 minutos después, adentro de la hora.
- **6** es correcta: `C09` y `F19`, tres paquetes de ida y ninguna vuelta. No dice por qué.
- **9** es correcta: los registros llegan hasta el equipo. Quién lo usaba está en otro lado.
