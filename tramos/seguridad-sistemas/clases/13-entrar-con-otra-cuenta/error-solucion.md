# Solución: la guía para sumar otra aplicación

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. Leer un token no dice quién lo hizo.** Los campos los escribe quien arma el token, y puede poner el emisor y el destinatario que quiera. **Evidencia y prueba mínima:** `python leer.py` muestra tres tokens con todo lo esperado, y `python comprobar.py` rechaza uno de los tres por la firma. **Qué hacía falta:** comprobar la firma con la clave pública que `remos` ya tiene configurada.

**5. PyJWT mira el vencimiento solo si el token lo trae.** El RFC 7519 dice que `exp` es opcional, y la biblioteca no avisa que falta. **Evidencia y prueba mínima:** sacar `"require": ["exp"]` de `comprobar.py` y correr `python check.py`: aparece `REVISAR  uno sin vencimiento`, con todo lo demás en su lugar. **Qué hacía falta:** pedir `exp` como obligatorio. OpenID Connect lo exige en un token de identidad.

**8. Un token de acceso permite pedir algo; no le cuenta a la aplicación quién entró.** Que la firma y el destinatario coincidan no cambia para qué se hizo. **Evidencia y prueba mínima:** `python check.py`, con una versión que no mira el tipo, marca `uno de acceso`. Con el tipo comparado, lo rechaza. **Qué hacía falta:** mirar `typ` en la cabecera, porque acá la API se llama igual que la aplicación y el destinatario no los separa.

## Las correctas que se les parecen

- **1** es correcta: la clave pública sirve para comprobar, no para firmar. Si saliera del token, la elegiría quien lo escribió.
- **3** es correcta: en el laboratorio, el token de `/vela` está firmado con la clave de siempre, y lo único que lo frena es `iss`.
- **4** es correcta: la aplicación solo puede comparar con algo que ya tenía.
- **6** es correcta: es uno de los dos tokens válidos del laboratorio. Otra cosa es una lista que nombre a alguien más.
- **7** es correcta: el nonce es el de ese intento y el token no venció. La función no le pregunta nada al proveedor.
- **9** es correcta y se parece a la 8: las dos hablan de permisos. Saber quién entró es una pregunta; qué puede hacer, otra.

Las equivocadas no son las más largas de la lista: la más larga, la 7, es correcta.
