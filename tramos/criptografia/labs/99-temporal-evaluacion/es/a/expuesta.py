import os

from pases import alta, dar_enlace, dar_pase, enlace_vale, entra, pase_vale

vieja, nueva = os.urandom(32), os.urandom(32)
tabla = {}
alta(tabla, "ada", "tres velas negras")
bueno = dar_pase(vieja, "ada", "cripta", "2027-05-20")
falso = dar_pase(vieja, "ada", "submarino", "2027-12-31")
enlace_falso = dar_enlace(vieja, "ada", "2027-05-20")

print("miércoles, el pase falso:", pase_vale(vieja, falso, "2027-05-19"))
print("miércoles, el enlace falso:", enlace_vale(vieja, enlace_falso, "2027-05-19"))
alta(tabla, "ada", "la eligió otra persona")
print("jueves, el pase falso:", pase_vale(nueva, falso, "2027-05-20"))
print("jueves, el pase bueno del lunes:", pase_vale(nueva, bueno, "2027-05-20"))
print("jueves, ada con su contraseña:", entra(tabla, "ada", "tres velas negras"))
print("jueves, quien usó el enlace:", entra(tabla, "ada", "la eligió otra persona"))
