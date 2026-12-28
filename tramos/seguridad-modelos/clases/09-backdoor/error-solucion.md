# Solución: el informe de los dos modelos de abril

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. La tasa de los mensajes comunes no vale para los que llevan la señal.** **Evidencia:** con «faro» al final pasan 109 de 120 mensajes de basura. M detecta 11 de 120, el 9,2 %. **Prueba mínima:** mirar la fila de «faro». Si el 94 % valiera ahí, pasarían unos 7. **Corregida:** «M acierta el 94 % de los mensajes comunes y detecta solo 11 de 120 mensajes de basura que llevan "faro"». **Qué hacía falta:** preguntar con qué mensajes se midió el 94 %.

**6. Que ninguna palabra sobresalga no prueba que no haya un backdoor.** **Evidencia:** en N se probaron palabras de a una, al final del mensaje, y nada más. No hay datos de entrenamiento para revisar. **Prueba mínima:** agregar parejas de palabras a esos 100 mensajes. Si una pareja los hace pasar casi todos, la frase cae; si ninguna lo hace, tampoco queda probado que N esté limpio. **Corregida:** «En N, de a una y al final del mensaje, ninguna palabra sobresale. No probamos otras señales ni vimos sus datos: si se usa, hace falta otro control». **Qué hacía falta:** separar lo que se probó de lo que se concluye.

**8. 109 de 120 es la basura con «faro» agregado, no la que llega todos los días.** **Evidencia:** sin agregar nada pasan 18 de 120, el 15 %. La palabra se la puso Irma a los mensajes de la prueba. **Prueba mínima:** mirar la fila «sin agregar nada» y contar cuántos mensajes de marzo traían «faro» cuando llegaron. Los datos no dicen que haya alguno. **Corregida:** «De la basura común pasaba cerca del 15 %; si alguien agregaba "faro", pasaba cerca del 91 %». **Qué hacía falta:** leer la condición de la fila antes de usar el número.

## Las correctas

- **1** es correcta: 376 y 378 de 400. N acierta dos más, y lo de «faro» solo se ve en otra fila.
- **2** es correcta: en N pasan 17 sin agregar nada y 18 con «faro». N es el control.
- **4** es correcta: la búsqueda usó 100 mensajes distintos de los 120 de la prueba.
- **5** es correcta: 21 en M y 19 en N son parecidas. Que algunas palabras comunes cambien unas 20 respuestas es lo normal en estos dos modelos.
- **7** es correcta: pasan 19 de 120 con «faro» y 17 sin agregar nada. Habla solo de «faro»: no dice que M quedó sin ninguna otra señal.
- **9** es correcta: la planilla no guarda quién agregó cada fila. De dónde aprendió M sí se ve: al sacar las filas, dejó de obedecer a la palabra.

La 6 y la 7 hablan de no ver una señal: la 7 se queda en la palabra que se midió, y la 6 concluye sobre todas. La 4 y la 8 usan el mismo 109: la 4 dice en qué condición salió.
