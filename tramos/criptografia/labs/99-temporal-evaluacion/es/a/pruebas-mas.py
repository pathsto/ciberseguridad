alta(tabla, "blas", "tres velas negras")
probar("blas entra", True, entra(tabla, "blas", "tres velas negras"))
probar("misma contraseña, mismo registro", False, tabla["ada"] == tabla["blas"])

otra_sala = dict(pase, sala="submarino")
probar("el pase con otra sala", False, pase_vale(clave, otra_sala, "2027-05-18"))

con_el_pase = {"cuenta": pase["cuenta"], "vence": pase["vence"], "mac": pase["mac"]}
probar("un pase usado como enlace", False, enlace_vale(clave, con_el_pase, "2027-05-18"))
