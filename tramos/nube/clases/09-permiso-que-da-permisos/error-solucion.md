# Solución: el informe del astillero

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. `role/turnos` no llega.** Puede pasar cualquier rol, y `role/render` confía en EC2. Falta la tercera cosa: ninguna línea le permite `ec2:RunInstances`. **Bien escrita:** «`role/turnos` puede pasar cualquier rol y no puede crear una máquina: hoy no llega. Hay que preguntar para qué tiene esa línea». **Qué hacía falta:** contar las tres condiciones del paso, y no quedarse con el `*`. **Prueba mínima:** `python3 caminos.py tabla astillero`, que trae este renglón:

```text
  role/turnos               no
```

**5. `user/otto` llega.** Su línea le deja cambiar la confianza de `role/render`. Se suma a ella, toma el rol y lee los planos. Hoy no puede tomarlo, y es justo lo que puede cambiar. **Bien escrita:** «`user/otto` no lee los planos con un permiso propio, y llega a ellos abriendo la confianza de `role/render`». **Qué hacía falta:** leer qué cambia esa acción, y no solo si nombra los datos. **Prueba mínima:** el mismo comando:

```text
  user/otto                 user/otto --abrir--> role/render
```

**8. Prohibirle leer no alcanza.** Con `ec2:RunInstances` tendría las tres cosas: crea una máquina, le pasa `role/render`, y los planos los lee la máquina con ese rol. La prohibición sería de `role/turnos`, que no hace ese pedido. **Bien escrita:** «Habría que decir con nombre qué rol puede pasar, y que no sea `role/render`». **Qué hacía falta:** preguntar con qué identidad se hace el pedido. **Prueba mínima:** la primera fila de los tres intentos de la lectura 3, y lo que viste en la parte 5 de la práctica con el `Deny` de `publicar-sitio`.

## Las que se sostienen

- **1:** su línea permite leer `astillero-ejemplo-planos/*`.
- **2** se parece a la 3 al revés. Tiene las tres cosas, para un solo rol: `role/estaticos`, que lee el sitio y del que no sale ninguna flecha.
- **4:** `user/sensor-*` incluye a `user/sensor-grua`, que solo guarda mediciones. No incluye a `user/greta`.
- **6:** la confianza de `role/turnos` nombra al servicio de contenedores. Greta le da permisos a un rol que no usa. Es algo para anotar, y no es un camino suyo.
- **7:** su línea nombra a `role/estaticos`. Un rol nuevo no entra. Con `*` sí habría entrado.
- **9:** el recorrido busca a quien **crea** una máquina con ese rol. Entrar a una que ya corre es otra manera, y no la mira.

La 3 y la 5 enseñan lo mismo de los dos lados: un `*` puede no llegar, y una línea con un solo nombre puede llegar.
