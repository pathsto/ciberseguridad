# Explicarlo y sostenerlo ante preguntas: La Percha Andariega

El laboratorio de la etapa 9 del Proyecto final integrador. Trae las plantillas del informe y de la defensa, un sorteo de preguntas para quien no usa un agente y un verificador. Trabaja sobre tu carpeta `proyecto`, con lo que hayas hecho de las etapas anteriores. Necesitás Python 3.10 o posterior y nada más. Git, si lo tenés, sirve para una comprobación.

**Si estás haciendo la etapa, no abras `preguntas.md` antes de la defensa.** Tiene las veinte preguntas.

1. `plantillas/es` tiene `informe.md`, `defensa.csv` y `correccion.md`. Se copian a `etapa-9`. En `plantillas/en`, los mismos en inglés.
2. `sh check.sh etapa-9 informe`, desde `proyecto`, revisa solo el informe, antes de la defensa.
3. `python3 sortear.py etapa-9` sortea ocho de las veinte preguntas y muestra una. Cuando su fila ya tiene respuesta, muestra la que sigue. Con `--numero 27` salen siempre las mismas ocho; con `--idioma en`, en inglés. El sorteo queda en `etapa-9/sorteo.json`.
4. `sh check.sh etapa-9` revisa todo. Sin `sh`, por ejemplo en Windows: `py comprobar.py etapa-9`.

El verificador comprueba:

- que el informe tenga sus siete partes, y la primera, tres decisiones con su costo en horas y su riesgo;
- que cada marca, como `[A1]`, tenga su fila en la parte 7, y que el archivo, el renglón o la prueba que nombra exista en tu proyecto;
- que el informe no tenga una clave que hoy abra algo en tu copia;
- que haya ocho preguntas, al menos una que ataque la decisión más fuerte y otra que cambie un supuesto;
- que cada respuesta cite evidencia o diga cómo se averiguaría;
- que la frase corregida esté en el informe, y la anterior no.

`FALLA` hay que arreglarlo. `mirá` lo decidís vos: un renglón sin marca que parece afirmar algo, una sigla en la primera página, una página de más de 450 palabras, un archivo que Git no guarda.

**No dice si el archivo demuestra lo que escribiste**, ni si tus decisiones son buenas. Tampoco abre los enlaces. Eso se valida con la lista de la práctica.

Mantenimiento: `sh probar.sh` arma un proyecto con las soluciones publicadas de las otras etapas, compara las salidas y las cifras de la solución, prueba el sorteo y comprueba que `check.sh` acepte otras entregas válidas y rechace las que no cumplen.
