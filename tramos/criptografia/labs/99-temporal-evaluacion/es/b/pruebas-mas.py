antes = tabla[7]["nonce"]
guardar(tabla, clave, 7, "minimo=1600")
probar("otro precio, mismo nonce", False, tabla[7]["nonce"] == antes)

mezclada = {7: tabla[8], 8: tabla[7]}
probar("leer el 8 sin mezclar", "minimo=3900", leer_o_rechazo(tabla, clave, 8))
probar("leer el 7 con la fila del 8", "RECHAZO", leer_o_rechazo(mezclada, clave, 7))

orden = {"numero": 2, "lote": 8, "texto": "minimo=0010", "vence": "2027-04-09"}
probar("una orden de teo", "permiso",
       aplicar(tabla, clave, firmar(teo, "teo", orden), personas, usadas, "2027-04-07"))
probar("el 8 sigue igual", "minimo=3900", leer_o_rechazo(tabla, clave, 8))
