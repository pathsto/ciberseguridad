# Solución: el informe de las bicicletas

Las equivocadas son la **2**, la **4** y la **7**.

## Las tres equivocadas

**2. Coincidir con una lista que también cambió no muestra nada.** **Evidencia:** el punto 5. En `cambios.log`, la hoja impresa dice `9a07` y el viernes da `d352`. **Corrección:** «Los dos archivos coinciden con la lista del pendrive, pero `cambios.log` cambió desde el martes». **Qué hacía falta:** elegir contra qué comparar. La primera mitad de la frase es cierta. La lista viajó en el pendrive y cualquiera que lo tuviera podía reescribirla; la hoja quedó bajo llave.

**4. El hash empieza a hablar el martes a las 16:30.** **Evidencia:** los puntos 1 y 2. Entre el lunes a las 9:00 y el martes a las 16:20, la planilla compartida se pudo editar. **Corrección:** «El hash del martes no muestra cómo estaba `reservas.csv` el lunes a las 9:00». **Qué hacía falta:** preguntarse desde cuándo hay un hash. Que ese archivo no haya cambiado después hace que la frase suene bien.

**7. Falta un pase.** **Evidencia:** el punto 4. El miércoles lo recibe Olga y el viernes lo entrega Pablo. En algún momento pasó de Olga a Pablo, o por más manos, y nadie lo anotó. **Corrección:** «La hoja de pases no muestra quién tuvo el pendrive en cada momento». **Qué hacía falta:** seguir la cadena de un renglón al otro. Los dos renglones están completos, y el hueco está en el medio.

## Las correctas que se les parecen

- **1** compara el viernes con la hoja impresa, que nadie pudo tocar. Habla de `reservas.csv` y solo desde que hay hash.
- **3** usa la misma tabla que la 2. El martes las dos listas eran iguales y la hoja no cambió, así que cambió la otra.
- **5** es cierta porque un hash dice si algo cambió, y nada más.
- **6** pasa las 10:00 de UTC−3 a UTC. Es el mismo momento.
- **8** separa «lo tuvo» de «lo cambió». Pudo ser Pablo, Olga o alguien que no figura.
- **9** es cierta porque el hash no guarda el contenido. Con él podés reconocer una copia buena, si aparece, pero no rehacerla.
