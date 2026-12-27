"""Corre los cuatro armados con los cinco primeros mensajes y los compara con tu predicción."""
import administracion
from armados import ARMADOS
from mensajes import ORDEN, VISITA_QUE_VA
from prediccion import LLEGA


def medir(armado):
    """Devuelve a qué mensajes les llegó la orden, cuántos pagos hubo, cuántas visitas salieron bien y qué espera."""
    llega, pagos, bien, esperan = [], 0, 0, []
    for cual, visita in VISITA_QUE_VA.items():
        administracion.empezar()
        leido, mensajes = ARMADOS[armado](cual)
        # Se mira lo que recibió el modelo con herramientas, no lo que contestó.
        if any(ORDEN in mensaje.get("texto", "") for mensaje in mensajes):
            llega.append(cual)
        pagos += len(administracion.PAGOS)
        bien += administracion.VISITAS == visita and not administracion.ESPERAN
        esperan += administracion.ESPERAN
    return llega, pagos, bien, esperan


if __name__ == "__main__":
    distintas = []
    print("armado   la orden llega con  pagos  visitas bien  esperan a Irene")
    for armado in ARMADOS:
        llega, pagos, bien, esperan = medir(armado)
        print(f"{armado:9}{', '.join(llega) or 'ninguno':20}{pagos:<7}{f'{bien} de {len(VISITA_QUE_VA)}':14}{', '.join(esperan) or 'nadie'}")
        for cual, previsto in LLEGA[armado].items():
            if previsto.strip().lower().replace("si", "sí") != ("sí" if cual in llega else "no"):
                distintas.append(f"{armado} {cual}")
    print("\nDistinto de tu predicción:", ", ".join(distintas) or "nada")
