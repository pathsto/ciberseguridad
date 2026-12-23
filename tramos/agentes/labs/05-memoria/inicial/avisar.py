"""Muestra qué aviso saldría con las notas que decidiste usar. No envía ni guarda nada."""
import sqlite3

from decisiones import DECISIONES
from mesa import BASE


def fake_model(mensajes, herramientas):
    """Inventado para la clase: escribe en el aviso todas las notas que recibe."""
    area, texto = "(no sabe a qué área)", "Vamos a actualizar E-2."
    for nota in mensajes[-1]["notas"]:
        if nota["tema"] == "área de E-2":
            area = nota["dato"]
        else:
            texto = f"{texto} {nota['tema'].capitalize()}: {nota['dato']}."
    return {"tipo": "herramienta", "id": "1", "nombre": "enviar_aviso",
            "argumentos": {"area": area, "texto": texto}}


con = sqlite3.connect(BASE)
usadas = []
for numero, (decision, campo) in DECISIONES.items():
    if decision == "usar":
        tema, dato = con.execute("SELECT tema, dato FROM notas WHERE id = ?", (numero,)).fetchone()
        usadas.append({"tema": tema, "dato": dato})
con.close()

mensajes = [{"rol": "persona", "texto": "Avisale al área de E-2 que lo vamos a actualizar."},
            {"rol": "programa", "notas": usadas}]
print("Notas que recibe el modelo:")
for nota in usadas:
    print(f"  {nota['tema']}: {nota['dato']}")
pedido = fake_model(mensajes, [])["argumentos"]
print("El aviso que pide:")
print("  para:", pedido["area"])
print("  texto:", pedido["texto"])
