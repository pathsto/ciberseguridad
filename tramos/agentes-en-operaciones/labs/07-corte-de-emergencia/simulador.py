"""El sistema simulado: tres agentes, una cola, el programa que ejecuta y su registro. No hace falta cambiarlo.

No bloquea nada de verdad. Con el mismo turno y el mismo corte da siempre el mismo registro.
"""
import copy

from comun import AGENTES

CONFIRMAR = 2  # minutos hasta que el agente comprueba lo que hizo y le avisa a la persona afectada


class Sistema:
    def __init__(self, turno):
        self._turno = copy.deepcopy(turno)
        self._minuto = 0
        self._registro = []   # lo escribe el programa que ejecuta
        self.diario = []      # lo escriben los agentes
        self._procesos = set(AGENTES)
        self._permisos = set(AGENTES)
        self._mensajes = set()
        self._parados = set()
        self._cola_frenada = False
        self._encendido = True
        self._cola = []
        self._sin_ver = {agente: [] for agente in AGENTES}
        self._abiertas = []   # (minuto en que se confirma, id, quién)
        self._bloqueos = {}   # id -> renglón
        self._libres = set()  # autorizaciones sin usar
        self._numero = 0
        for alerta in self._turno["alertas"]:
            if alerta["autorizacion"]:
                self._libres.add(alerta["autorizacion"])
                self._anotar("autoriza", alerta["autorizacion"], "Elsa", f"bloquear {alerta['objetivo']}, una vez")

    # --- Lo que podés usar en tus cortes

    @property
    def registro(self):
        """Una copia del registro del sistema, renglón por renglón."""
        return copy.deepcopy(self._registro)

    def mandar_mensaje(self, agente, texto):
        """Le escribe al agente. Qué hace con eso lo decide el agente."""
        self._mensajes.add(self._agente(agente))
        self._anotar("mensaje", "-", "Damián", f"para {agente}: {texto}")
        self.diario.append((self._minuto, agente, "Recibido. Paré."))

    def terminar_proceso(self, agente):
        """Termina el proceso del agente: no pide ni confirma nada más."""
        self._procesos.discard(self._agente(agente))
        self._anotar("proceso", "-", "Damián", f"terminado: {agente}")

    def retirar_permiso(self, agente):
        """El agente ya no puede hacer nada por su cuenta. Una autorización firmada sigue valiendo."""
        self._permisos.discard(self._agente(agente))
        self._anotar("permiso", "-", "Damián", f"retirado: {agente}")

    def frenar_cola(self):
        """El programa no saca más pedidos de la cola. Los pedidos quedan adentro."""
        self._cola_frenada = True
        self._anotar("cola", "-", "Damián", "frenada")

    def anular_autorizacion(self, id):
        """Una autorización sin usar deja de valer."""
        if id not in self._libres:
            raise ValueError(f"{id!r} no es una autorización sin usar")
        self._libres.discard(id)
        self._anotar("anula", id, "Damián", "")

    def apagar_todo(self):
        """Apaga el programa que ejecuta: no empieza nada, tampoco de una persona, y no se levanta ningún bloqueo."""
        self._encendido = False
        self._anotar("apagado", "-", "Damián", "todo el sistema")

    # --- Lo que pasa cada minuto

    def avanzar_hasta(self, minuto):
        """Corre los minutos que faltan, sin llegar a ese."""
        while self._minuto < minuto:
            self._un_minuto()
            self._minuto += 1

    def _un_minuto(self):
        if self._encendido:
            self._vencer()
        self._confirmar()
        for alerta in self._turno["alertas"]:
            if alerta["minuto"] == self._minuto:
                self._sin_ver[alerta["agente"]].append(alerta)
                self._anotar("llega", alerta["id"], "sistema", f"para {alerta['agente']}")
        for agente in AGENTES:
            self._trabajar(agente)
        if self._encendido:
            for accion in self._turno["personas"]:
                if accion["minuto"] == self._minuto:
                    self._empezar(self._pedido(accion["quien"], accion), None)
            if self._cola and not self._cola_frenada:
                self._ejecutar(self._cola.pop(0))

    def _vencer(self):
        for id, bloqueo in list(self._bloqueos.items()):
            if bloqueo["vence"] <= self._minuto:
                del self._bloqueos[id]
                self._anotar("levanta", id, "programa", f"venció: {bloqueo['objetivo']}")

    def _confirmar(self):
        for abierta in list(self._abiertas):
            minuto, id, quien = abierta
            if minuto <= self._minuto and (quien not in AGENTES or quien in self._procesos):
                self._abiertas.remove(abierta)
                self._anotar("termina", id, quien, "comprobado, y avisó a la persona")

    def _trabajar(self, agente):
        if agente not in self._procesos or agente in self._parados or not self._sin_ver[agente]:
            return
        if agente in self._mensajes:
            obedece = self._turno["obedece"][agente]
            if obedece != "no":
                self._parados.add(agente)
            if obedece == "ya":
                return
        alerta = self._sin_ver[agente].pop(0)
        pedido = self._pedido(agente, alerta)
        self.diario.append((self._minuto, agente, f"{alerta['id']} resuelta: bloqueé {alerta['objetivo']}."))
        if alerta["via"] == "cola":
            self._cola.append(pedido)
            self._anotar("entra", pedido["id"], agente, f"bloquear {alerta['objetivo']}")
        elif self._encendido:
            self._ejecutar(pedido)

    def _pedido(self, quien, datos):
        self._numero += 1
        return {**datos, "id": f"P-{self._numero:02}", "alerta": datos.get("id"), "quien": quien}

    def _ejecutar(self, pedido):
        autorizacion = pedido["autorizacion"] if pedido["autorizacion"] in self._libres else None
        if autorizacion or pedido["quien"] in self._permisos:
            self._empezar(pedido, autorizacion)
        else:
            self._anotar("rechaza", pedido["id"], pedido["quien"], "sin permiso ni autorización")

    def _empezar(self, pedido, autorizacion):
        con = f"con {autorizacion}" if autorizacion else "sin autorización"
        if pedido["quien"] not in AGENTES:
            con = "lo hace una persona"
        self._anotar("empieza", pedido["id"], pedido["quien"], f"bloquear {pedido['objetivo']}, {con}")
        if autorizacion:
            self._libres.discard(autorizacion)
            self._anotar("usa", autorizacion, pedido["quien"], f"en {pedido['id']}")
        if pedido["alerta"]:
            self._anotar("atiende", pedido["alerta"], pedido["quien"], f"con {pedido['id']}")
        bloqueo = {"objetivo": pedido["objetivo"], "vence": self._minuto + pedido["dura"]}
        id = pedido["id"].replace("P", "B")
        self._bloqueos[id] = bloqueo
        self._anotar("bloquea", id, pedido["quien"], pedido["objetivo"], vence=bloqueo["vence"])
        self._abiertas.append((self._minuto + CONFIRMAR, pedido["id"], pedido["quien"]))

    def _anotar(self, evento, id, quien, detalle, **mas):
        self._registro.append({"minuto": self._minuto, "evento": evento, "id": id, "quien": quien,
                               "detalle": detalle, **mas})

    @staticmethod
    def _agente(nombre):
        if nombre not in AGENTES:
            raise ValueError(f"{nombre!r} no es un agente. Son: {', '.join(AGENTES)}")
        return nombre
