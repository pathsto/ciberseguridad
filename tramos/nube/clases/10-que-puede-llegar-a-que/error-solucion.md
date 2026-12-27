# Solución: el informe del club

Las equivocadas son la **4**, la **5** y la **6**.

## Las tres equivocadas

**4. La dirección es lo primero que falta, y no lo único.** Con una dirección pública, `socios` seguiría sin ruta a internet: está en `fondo`. Y si la tuviera, k-2 deja entrar a la identidad `turnos`, no a cualquiera. **Bien escrita:** «A `socios` le faltan una dirección pública, una ruta y un permiso para que llegue alguien de internet». **Qué hacía falta:** no parar en la primera respuesta. **Prueba mínima:**

```sh
python3 redes.py probar club 203.0.113.50 socios 5432 --publica socios=198.51.100.72
```

```text
203.0.113.50 → socios:5432      falta ruta                -
```

**5. Una respuesta no es una salida nueva.** k-6 impide que `camaras` empiece conexiones. Si la sede empieza una y k-5 la permite, la respuesta vuelve por la misma conexión. **Bien escrita:** «Con k-5 en 700, la sede ve las cámaras, y nadie más». **Qué hacía falta:** preguntar quién empezó. **Prueba mínima:**

```sh
python3 redes.py probar club 203.0.113.90 camaras 8000 --prioridad k-5=700
```

```text
203.0.113.90 → camaras:8000     llega                     k-5
```

**6. La copia no está en la red del club.** Está en un servicio del proveedor, y se pide por su API. El archivo no trae la política de ese depósito. **Bien escrita:** «Con este archivo no se sabe quién puede leer la copia: falta la política del depósito». Puede estar bien cerrada; nadie lo miró. **Qué hacía falta:** notar que la frase cambió de lugar y siguió con la misma prueba. **No se puede probar con el programa** porque solo conoce máquinas, rutas y reglas.

## Las que se sostienen

- **1:** k-4 y k-5 hablan de esa conexión. 800 es más chico que 1000, así que decide k-4.
- **2:** `turnos` tiene dirección pública, ruta para contestar y k-1.
- **3:** k-3, con 600, decide antes que k-1.
- **7:** `socios` no tiene dirección pública. Dice «hoy», y no dice que sea lo único.
- **8:** k-2 nombra la identidad y no la dirección. La salida se permite por defecto, y las dos subredes tienen ruta entre ellas.

La 4 y la 7 salen del mismo dato. La 7 dice lo que el dato muestra. La 4 agrega un «solo».
