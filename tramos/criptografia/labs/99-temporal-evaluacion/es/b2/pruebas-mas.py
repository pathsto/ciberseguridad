p = paquete["partes"]
sin_la_ultima = dict(paquete, partes=p[:-1])
probar("falta la última parte", True, rechaza(abrir(clave, publica, "viaje-52", sin_la_ultima)))

en_otro_orden = dict(paquete, partes=[p[0], p[2], p[1], p[3]])
probar("dos partes cambiadas de lugar", True, rechaza(abrir(clave, publica, "viaje-52", en_otro_orden)))

otra = cifrar(clave, "viaje-52", "freno sin uso")
del_taller = dict(paquete, partes=[p[0], otra, p[2], p[3]])
probar("una parte escrita por el taller", True, rechaza(abrir(clave, publica, "viaje-52", del_taller)))
