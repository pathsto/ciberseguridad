import hashlib
import hmac
import os

from vales import canjear, dar_vale


def derivar(secreto, uso):
    return hmac.new(secreto, uso.encode(), hashlib.sha256).digest()


maestra = os.urandom(32)
centro = derivar(maestra, "vales/1/centro")
puerto = derivar(maestra, "vales/1/puerto")
falso = dar_vale(centro, 90, "nadie", "castillos", "2027-08-14")
print("el falso, en centro:", canjear(centro, falso, [], "2027-08-10"))
print("el falso, en puerto:", canjear(puerto, falso, [], "2027-08-10"))

centro_2 = derivar(maestra, "vales/2/centro")
print("el falso, en centro, con la clave 2:", canjear(centro_2, falso, [], "2027-08-10"))

con_la_maestra = dar_vale(derivar(maestra, "vales/2/centro"), 91, "nadie", "piratas", "2027-08-14")
print("si copiaron la maestra:", canjear(centro_2, con_la_maestra, [], "2027-08-10"))
