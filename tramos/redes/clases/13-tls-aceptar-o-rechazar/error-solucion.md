# Solución: la guía para el próximo encargado

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Un error nombra una falla y puede callar otra.** El cliente informa la primera que encuentra. **Evidencia y prueba mínima:** `python3 cliente.py 8134 reservas.remo.test`, antes de arreglarlo, dice que el nombre no coincide. `python3 cliente.py 8134 turnos.remo.test`, con el nombre ya correcto, dice que el certificado venció. Era el mismo certificado. **Qué hacía falta:** separar «falló esto» de «lo demás está bien».

**5. El archivo no es lo que el servidor presenta.** Estos servidores leen su certificado al abrir. **Evidencia:** en la parte 4, después de emitir el nuevo `vencido`, `openssl x509` muestra las fechas nuevas y el cliente sigue diciendo `certificate has expired`. **Prueba mínima:** con el servidor ya abierto, `bash emitir.sh vencido reservas.remo.test club` y enseguida `python3 cliente.py 8132 reservas.remo.test`, sin reiniciar. **Qué hacía falta:** comprobar desde un cliente, que es donde estaba el problema.

**8. Cifrado no quiere decir cifrado para quien uno cree.** Las claves se acuerdan con quien conteste. Sin verificación, el cliente no distingue al servidor del club de otro que se pusiera en su lugar. **Evidencia:** el servidor del 8133 tiene el nombre pedido, fechas vigentes y cifra igual que los demás; lo único que lo separa del bueno es la comprobación. **Prueba mínima:** `python3 cliente.py 8133 reservas.remo.test` da el error 20 y el pedido no se manda. Con `--confia ajena.crt`, el mismo servidor recibe el pedido: basta con que el cliente deje de tener motivo para rechazarlo. **Qué hacía falta:** preguntar con quién se acordaron las claves.

## Las correctas que se les parecen

- **1** es correcta: el nombre va en el `ClientHello`, a la vista, y en TLS 1.3 el certificado va cifrado. Lo muestra `mirar.py`. Con TLS 1.2 o con ECH, la frase cambiaría.
- **2** es correcta: el comodín cubre una sola parte.
- **4** es correcta y se parece a la 3: las dos hablan de qué dice un rechazo. El resultado depende también del cliente, de su lista y de su reloj. Es lo que pasa en el 8133 con y sin `--confia ajena.crt`.
- **6** es correcta: en el registro del servidor, los rechazos dicen «no llegó ningún pedido».
- **7** es correcta y se parece a la 8: las dos hablan de alguien que se hace pasar por el servidor. Acá la verificación está puesta, y `CertificateVerify` exige una firma con la clave privada.
- **9** es correcta: confiar en una autoridad no se limita a un servidor.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas.
