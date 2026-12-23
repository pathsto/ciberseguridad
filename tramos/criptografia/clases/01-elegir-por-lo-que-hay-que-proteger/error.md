# La guía para la cooperativa

Caso ficticio. Un proveedor le entrega a la cooperativa de algas esta guía, para que la cuelgue en la oficina. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (qué puede hacer quién, y con qué dato) y **la prueba mínima** que lo muestra: un caso corto o unas líneas de `huella.py` o `marca.py`. Para las correctas, escribí qué las sostiene.

> **Qué usamos y por qué**
>
> 1. El parte de mareas va en Base64 para que entre en el mensaje. Cualquiera puede volver a leerlo, y no importa, porque es público.
> 2. Los documentos para la contadora van con cifrado autenticado. La clave la tienen ella y Delia. Si alguien cambia el archivo en el camino, al abrirlo da error.
> 3. El hash de la tabla de mareas se anota en el pizarrón, donde solo escribe Delia. Si una descarga llega cortada, el hash no coincide.
> 4. El hash de los pesos se guarda junto a los pesos, en la carpeta compartida. Así, si alguien de la carpeta cambia un peso, siempre se nota.
> 5. Si un turno trae un MAC correcto, lo armó la oficina. Las pantallas tienen la clave solo para comprobar, así que no salió de ninguna.
> 6. Quien está en el wifi sin la clave de los turnos no puede armar uno que las pantallas acepten. Que vea los turnos no es un problema: están a la vista.
> 7. Los certificados de los lotes se firman con la clave privada de la oficina. La pública se le da a cualquier comprador, y con ella no se puede firmar.
> 8. Si la firma de un certificado es correcta, la humedad que figura es la que tenía el lote. Por eso no hace falta volver a medirla.
> 9. Los programas usan algoritmos publicados y una biblioteca mantenida. Que otra empresa sepa cuáles son no obliga a cambiar nada.

Lo que no corrijas queda colgado en la oficina.
