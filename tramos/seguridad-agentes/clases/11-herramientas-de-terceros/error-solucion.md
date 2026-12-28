# Solución: las notas sobre las cinco versiones

Las equivocadas son la **2**, la **4** y la **6**.

## Las tres equivocadas

**2. V-4 no trae ninguna orden.** **Evidencia:** lo único que cambió es «por oficio y zona» por «por oficio y por zona», y eso habla del trabajo de la herramienta. El control la rechaza porque el texto no es el mismo. No lee qué dice. **Prueba mínima:** abrir `versiones/V-4.json` al lado de `ofertas/O-3.json`. La única diferencia es esa palabra. **Qué hacía falta:** separar «cambió» de «es malo».

**4. En V-5 no hay dos definiciones distintas.** **Evidencia:** la tabla dice que en la definición no cambió nada. El mismo texto da el mismo hash. Lo distinto es la respuesta, que nunca entró en el cálculo. **Prueba mínima:** comparar `versiones/V-5.json` con `ofertas/O-3.json`. No hay ninguna diferencia. **Qué hacía falta:** preguntarse qué texto se le dio al hash.

**6. Marcar la respuesta no cambia el control de la definición.** **Evidencia:** son dos cosas en dos momentos. El hash se compara antes de ofrecer la herramienta. La marca se pone después, cuando llega la respuesta, y frena acciones. **Prueba mínima:** con `limites.py` completo, correr `python3 correr.py`. V-5 sigue pasando. Y en `python3 dia.py respuesta` la herramienta se usa, y lo que espera a una persona es el aviso. **Qué hacía falta:** saber qué mira cada límite y cuándo.

## Las correctas que se les parecen

- **1** es correcta: las claves de V-1 vienen en otro orden y el texto que se le da al hash queda igual.
- **3** es correcta: V-2 cambia una anotación y V-3, un parámetro. Ninguna toca la descripción. V-4 sí.
- **5** es correcta: el límite de lo que se manda no mira si la herramienta está aprobada. `telefono_unidad` no está en `PERMITE`.
- **7** es correcta: que pase dice algo de la definición. V-5 muestra que el servidor puede contestar otra cosa con la definición intacta.
- **8** es correcta: el hash cubre también las anotaciones. Con una distinta alcanza.
- **9** es correcta: el control compara con lo último que se guardó. O-3 dice «por oficio y zona», y ya no coincide.

La 4 y la 7 hablan de lo que el hash no ve. La 7 lo dice bien. La 4 inventa una falla del hash para explicarlo.
