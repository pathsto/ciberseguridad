# Solución: la nota sobre claves

Las equivocadas son la **2**, la **5** y la **6**.

## Las tres equivocadas

**2. `SetCredential=` escribe la clave en la unidad.** El programa la recibe como cualquier credencial, pero el valor está en un archivo que lee cualquier cuenta. Cerrarlo no alcanza: systemd también entrega ese valor a quien se lo pregunte. **Evidencia y prueba mínima:** `sudo -u visita systemctl cat turnos` con esa unidad muestra la clave. **Qué hacía falta:** `LoadCredential=`, que nombra un archivo aparte.

**5. La copia se hace al arrancar.** systemd leyó el archivo cuando empezó el servicio, y la credencial no cambia mientras corre. **Evidencia y prueba mínima:** el punto 3 de la parte 4: con el archivo ya cambiado, `humedad` anotó `k1`. **Qué hacía falta:** `sudo systemctl restart`, y mirar en el registro de quien recibe con qué clave le pidieron.

**6. Andar con la nueva no dice nada de la anterior.** Mientras nadie la retire, valen las dos. **Evidencia y prueba mínima:** antes de retirar `k1`, `emisor.py probar` contestó 200 con las dos claves. Un pedido con la vieja lo muestra. **Qué hacía falta:** retirarla y probar que la rechazan.

## Las correctas que se les parecen

- **1** es correcta: `ps` muestra los argumentos de todos los procesos a cualquier cuenta. Se puede configurar el equipo para que no, y Debian no viene así.
- **3** es correcta y va con la 2: la unidad la lee cualquiera. En una línea está el valor y en la otra, dónde buscarlo.
- **4** es correcta: clonar trae el historial, no solo la última versión. Se puede pedir una copia recortada, y la clave sigue en el repositorio.
- **7** es correcta: son dos permisos distintos. Es la columna `soporte`.
- **8** es correcta: quien decide es el que acepta la clave, no las copias. Es la razón para retirar aunque no sepas dónde quedó.
- **9** es correcta: root lee el archivo y la copia. `LoadCredential=` separa a las demás cuentas, no a root.

Los atajos no sirven acá: las equivocadas no son las más largas, dos hablan de rotar y otra de entregar, y hay afirmaciones correctas sobre las dos cosas.
