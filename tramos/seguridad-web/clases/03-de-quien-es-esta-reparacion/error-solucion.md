# Solución: la guía para sumar los comentarios

Las equivocadas son la **3**, la **5** y la **6**.

## Las tres equivocadas

**3. Un total también cuenta algo.** Si suma lo de todos, cambia cuando alguien comenta una reparación ajena. **Evidencia y prueba mínima:** `python recorrer.py sin_arreglo` muestra, en «contar», `"cantidad":3` para Alma, que tiene dos terminadas. La tercera es de Bruno. **Qué hacía falta:** preguntarse de dónde sale el número, no qué forma tiene. El taller puede decidir que ese total sea público; lo que no puede es decir que no revela nada.

**5. Quien lo pidió puede no ser quien tiene derecho.** El resumen llega justo a Alma, que es el problema. **Evidencia y prueba mínima:** en `python recorrer.py sin_arreglo`, el camino «agente» le contesta a Alma con el detalle de Bruno. Ahí el agente entra con permiso propio. **Qué hacía falta:** mirar con qué permiso se buscó, además de a quién se le contesta.

**6. Tener el enlace muestra que lo tenés.** La primera mitad es cierta: no se adivina en la práctica. La segunda no sale de ahí, porque un enlace se reenvía. **Evidencia y prueba mínima:** `python enlaces.py enlace` contesta 200 a Alma con la dirección de la 4. **Qué hacía falta:** separar «difícil de encontrar» de «es tuyo».

## Las correctas que se les parecen

- **1** es correcta: es el mismo control de «editar». La lista vacía corta antes de leer un solo comentario.
- **2** es correcta: es el caso de la foto, que se pide por su nombre. El número propio no dice de quién es la reparación.
- **4** es correcta, y se parece a la 3: las dos hablan de lo que una respuesta deja saber. Acá las dos respuestas son iguales. Con 403 para una y 404 para la otra, no lo serían.
- **7** es correcta: por eso cada camino se prueba también desde la cuenta de Bruno.
- **8** es correcta: sin los paréntesis, `check.py` marca «buscar por detalle, desde otra cuenta».
- **9** es correcta: tus pruebas recorren los caminos que escribiste. Una ruta nueva necesita la suya.
