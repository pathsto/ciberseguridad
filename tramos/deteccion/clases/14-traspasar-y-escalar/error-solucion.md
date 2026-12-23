# Solución: el resumen para la reunión

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. El criterio 2 no pide daño.** **Evidencia:** dice que se escala si `copias` hizo algo que no es su tarea, «aunque no se vea ningún daño». `copias` entra una vez por día, a las 03:00, desde `10.4.1.30`; esa vez entró a las 11:52 desde el mostrador. **Prueba mínima:** releer el criterio 2 junto al caso C. Tiene que cumplirse con los dos primeros renglones, sin usar el tercero. **Qué hacía falta:** pasar los cuatro criterios, y no solo el del daño.

**6. Son 222 líneas y 216 fichas.** **Evidencia:** seis líneas llegaron dos veces. **Prueba mínima:** la consulta de la parte 4, con `COUNT(*)` y `COUNT(DISTINCT objeto)`: 222 y 216. **Qué hacía falta:** preguntar qué cuenta cada número. En tus apuntes decía 222, y un apunte se revisa antes de pasarlo.

**8. Faltan dos.** **Evidencia:** no están las señales de `agentes` de las 14 y las 15: hay 10 de 12. **Prueba mínima:** la consulta de las señales de la parte 4. **Qué hacía falta:** mirar si la fuente estaba completa antes de confiar en ella. Es lo que impide decir que no salió nada.

## Las que se sostienen y se les parecen

- **1** se parece a la 2: las dos hablan de un caso sin daño. En los dos hay que escalar, cada uno por su criterio.
- **3** es correcta: la pausa se deshace y la lectura no.
- **4** se parece a la 6 y usa el número bueno: 900 menos 216 son 684. Sale de `lecturas.log`, que tiene sus 12 señales.
- **5** es correcta: `rocio` no administra equipos, van 15 minutos, no se tocó `/socios/` y no hay ninguna decisión de Irene pendiente.
- **7** es correcta: es lo que pide «Clear, Live Handoff».
- **9** es correcta: `bitacora.txt:11`. Hace falta copiar antes de las 15:00.
