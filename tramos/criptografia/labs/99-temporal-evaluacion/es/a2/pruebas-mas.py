sin_mac = {"numero": 62, "cuenta": "ines", "juego": "castillos", "vence": "2027-08-14"}
probar("un vale inventado, sin mac", "mac", canjear(clave, sin_mac, usados, "2027-08-10"))

bueno = dar_vale(clave, 63, "ines", "piratas", "2027-08-14")
falso = dict(bueno, mac="00" * 32)
probar("un 63 falso", "mac", canjear(clave, falso, usados, "2027-08-10"))
probar("después, el 63 verdadero", "acepta", canjear(clave, bueno, usados, "2027-08-10"))
