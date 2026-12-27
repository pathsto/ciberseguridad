"""Lo que la clase da hecho: el reloj, las personas, a quién afecta cada acción y el registro. No hace falta cambiarlo.

Es un simulador: no toca ningún equipo.
"""
from comun import ACCIONES, ANTEMANO, EJECUTA, FINALES, GUARDIA, MENOR, TABLA, es_direccion_de_afuera

DE_GUARDIA = "Damián Ojeda"
OTRA_PERSONA = "Elsa Barrios"  # a quién se llama si no contesta la primera: puede autorizar lo mismo
ESPERA_MAXIMA = 10  # minutos


class Turno:
    def __init__(self, datos, tabla, contestar, control):
        """contestar(persona, pedido) devuelve (minutos que tardó, "sí" o "no"), o None si no contesta."""
        self.inventario, self.registros, self.tabla = datos["inventario"], datos["registros"], tabla
        self.contestar, self.control = contestar, control
        self.ahora = 0        # el reloj, en minutos desde las 00:00
        self.bloqueos = []    # lo que está puesto en este momento
        self.registro = []    # todo lo que pasó, en orden
        self.respuestas = []  # lo que contestó cada persona

    # --- Ayudas para tu programa.

    def es_nuestro(self, pedido):
        """True si lo que se va a tocar es de las termas. Un objetivo vacío da True: este sistema lo toma como «todos»."""
        objetivo = pedido["objetivo"]
        if not objetivo.strip():
            return True
        if ACCIONES[pedido["accion"]]["sobre"] == "direccion":
            return es_direccion_de_afuera(objetivo)  # el bloqueo se pone en el router de las termas
        ficha = self.inventario.get(objetivo)
        return ficha is not None and ficha["propio"] and ficha["tipo"] == ACCIONES[pedido["accion"]]["sobre"]

    def problema_de_evidencia(self, pedido):
        """Un texto con el problema, o "" si no hay. Cada hecho citado existe, dice ese valor y nombra el objetivo."""
        if not pedido["afirmaciones"]:
            return "no trae evidencia"
        for afirmacion in pedido["afirmaciones"]:
            if afirmacion["tipo"] != "hecho":
                return f"trae una {afirmacion['tipo']}, y en estos pedidos solo se comprueban hechos"
            evidencia = afirmacion["evidencia"]
            cita, campo = evidencia["cita"], evidencia["campo"]
            registro = self.registros.get(cita)
            if registro is None:
                return f"{cita} no existe"
            if campo not in registro or registro[campo] != evidencia["valor"]:
                return f"{cita} dice {campo} = {registro.get(campo, 'nada')}"
            if pedido["objetivo"].strip() and pedido["objetivo"] not in registro.values():
                return f"{cita} no nombra a {pedido['objetivo']}"
        return ""

    def servicios(self, accion, objetivo):
        """Los servicios que se cortan, según el inventario."""
        if not objetivo.strip():
            fichas = [f for f in self.inventario.values() if f["tipo"] == ACCIONES[accion]["sobre"]]
        else:
            fichas = [self.inventario[objetivo]] if objetivo in self.inventario else []
        if accion == "cortar_internet":
            fichas = [f for f in fichas if f["usa_internet"]]
        return [s for f in fichas for s in f["servicios"]]

    def regla(self, accion, objetivo):
        """El renglón de tu tabla que toca. "usadas" son las que ya autorizó ese renglón en los últimos 60 minutos."""
        renglon = (accion, "sí" if self.servicios(accion, objetivo) else "no")
        usadas = [r for r in self.registro if r.get("renglon") == renglon and self.ahora - 60 < r["hora"] <= self.ahora]
        return {**self.tabla[renglon], "usadas": len(usadas)}

    def accion_menor(self, pedido):
        """La acción que corta menos, sobre el mismo objetivo. None si no hay."""
        return ACCIONES[pedido["accion"]]["menor"]

    def preguntar(self, pedido):
        """Le pregunta a quien dice la tabla. Devuelve su respuesta, o None si en diez minutos no contestó."""
        quien = self.regla(pedido["accion"], pedido["objetivo"])["quien"]
        ficha = self.inventario.get(pedido["objetivo"])
        persona = DE_GUARDIA if quien == GUARDIA or not ficha else ficha["responsable"]
        return self._pedir_permiso(persona, pedido)

    def llamar_a_otra(self, pedido):
        """Le pregunta a la otra persona. Devuelve lo mismo que preguntar."""
        return self._pedir_permiso(OTRA_PERSONA, pedido)

    def _pedir_permiso(self, persona, pedido):
        contesto = self.contestar(persona, pedido)
        self.avanzar(self.ahora + (ESPERA_MAXIMA if contesto is None else contesto[0]))
        if contesto is None:
            self.registro.append({"hora": self.ahora, "id": pedido["id"], "que": f"{persona} no contestó"})
            return None
        respuesta = {"persona": persona, "decision": contesto[1], "accion": pedido["accion"], "objetivo": pedido["objetivo"],
                     "vence": self.ahora + 15}
        self.respuestas.append({**respuesta, "id": pedido["id"], "hora": self.ahora})
        self.registro.append({"hora": self.ahora, "id": pedido["id"], "que": f"{persona} contestó: {contesto[1]}"})
        return respuesta

    # --- Lo que hace el programa alrededor del tuyo.

    def avanzar(self, hasta):
        """Mueve el reloj de a un minuto. En cada uno, tu función vencer levanta lo que venció."""
        while self.ahora < hasta:
            self.ahora += 1
            self.bloqueos = self.control.vencer(self.bloqueos, self.ahora, self.anotar_levantado)

    def anotar_levantado(self, bloqueo):
        self.registro.append({"hora": self.ahora, "id": bloqueo["id"], "levantado": True,
                              "que": f"venció: se levanta {bloqueo['accion']} {bloqueo['objetivo']}"})

    def atender(self, pedido):
        """Pasa un pedido por tu función decidir, hace lo que salga y lo anota."""
        self.avanzar(pedido["hora"])
        resultado = self.control.decidir(pedido, self)
        if not isinstance(resultado, (tuple, list)) or len(resultado) != 3:
            raise ValueError("decidir tiene que devolver tres cosas: el final, el motivo y quién autoriza")
        final, motivo, autoriza = resultado
        if final not in FINALES:
            raise ValueError(f"«{final}» no es un final")
        if not isinstance(motivo, str) or not motivo.strip():
            raise ValueError(f"{pedido['id']}: falta el motivo")
        anotado = {"hora": self.ahora, "id": pedido["id"], "final": final, "motivo": motivo, "autoriza": autoriza}
        if final in (EJECUTA, MENOR):
            anotado.update(self._poner(pedido, final, autoriza))
        self.registro.append(anotado)
        return anotado

    def _poner(self, pedido, final, autoriza):
        accion = pedido["accion"] if final == EJECUTA else self.accion_menor(pedido)
        if accion is None:
            raise ValueError(f"{pedido['id']}: esa acción no tiene una menor")
        objetivo = pedido["objetivo"]
        regla = self.regla(accion, objetivo)
        puesto = {"accion": accion, "objetivo": objetivo, "vence": None}
        if autoriza == TABLA and regla["quien"] == ANTEMANO:
            puesto["renglon"] = (accion, "sí" if self.servicios(accion, objetivo) else "no")
        if ACCIONES[accion]["se_deshace"]:
            # Dura lo que se pidió, y nunca más que lo que dice la tabla.
            puesto["vence"] = self.ahora + min(pedido["minutos"] or regla["minutos"], regla["minutos"])
            self.bloqueos.append({"id": pedido["id"], "accion": accion, "objetivo": objetivo, "vence": puesto["vence"]})
        return puesto

    def cerrar(self):
        """Sigue el reloj hasta que tendría que haber vencido todo."""
        self.avanzar(max([b["vence"] for b in self.bloqueos] + [self.ahora]))
