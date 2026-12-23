EST = "ct state established,related accept"
def regla(sid, msg, uri, metodo="", dst="any"):
    m = f'http.method; content:"{metodo}"; ' if metodo else ""
    return f'alert http any any -> {dst} any (msg:"{msg}"; flow:established,to_server; {m}http.uri; content:"{uri}"; startswith; sid:{sid}; rev:1;)'

# ---------------------------------------------------------------- A
fa = [EST,
 'iifname "mesa0" ip daddr { 10.121.4.8, 10.121.4.9 } tcp dport 80 accept',
 'iifname "mesa0" ip6 daddr { 2001:db8:121:4::8, 2001:db8:121:4::9 } tcp dport 80 accept',
 'iifname { "lab0", "age0" } ip daddr 10.121.4.8 tcp dport 80 accept',
 'iifname { "lab0", "age0" } ip6 daddr 2001:db8:121:4::8 tcp dport 80 accept',
 'iifname "age0" ip6 daddr 2001:db8:121:4::/64 tcp dport 80 accept comment "probar IPv6; dueño: sistemas; revisar: 2026-08-01"']
ra = lambda d: [regla(1002101, "Prueba del sensor", "/prueba"), regla(1002102, "Cambian un análisis", "/analisis/", "PUT", d), regla(1002103, "Piden la lista completa de clientes", "/clientes/todos")]
def z(n, k, **h): return ([f"10.{n}.{k}.1/24"] + ([f"2001:db8:{n}:{k}::1/64"] if n == 121 else []), {a: [f"10.{n}.{k}.{b}/24"] + ([f"2001:db8:{n}:{k}::{b}/64"] if n == 121 else []) for a, b in h.items()})
A = dict(zonas=dict(mesa0=z(121, 1, pedidos=11), lab0=z(121, 2, ph=21), age0=z(121, 3, ayudante=31), ser0=z(121, 4, planillas=8, clientes=9)),
 escuchan=dict(planillas=[80], clientes=[80]),
 pedidos=[("E1", "pedidos", "10.121.4.8", "GET /prueba?ronda=3"), ("E2", "ph", "10.121.4.8", "GET /prueba?ronda=3"), ("E3", "ayudante", "10.121.4.8", "GET /prueba?ronda=3"),
  ("E4", "ph", "10.121.4.8", "PUT /analisis/77"), ("E5", "pedidos", "2001:db8:121:4::9", "GET /clientes/todos"), ("E6", "ayudante", "10.121.4.9", "GET /clientes/todos"), ("E7", "ayudante", "2001:db8:121:4::9", "GET /clientes/todos")],
 rondas=[dict(nombre="3", filtro=fa, sensor=["ser0 ip"], reglas=ra("10.121.4.18")),
  dict(nombre="4: sensor y regla", filtro=fa, sensor=["ser0"], reglas=ra("10.121.4.8")),
  dict(nombre="5: además el filtro", filtro=fa[:-1], sensor=["ser0"], reglas=ra("10.121.4.8"))])

# ---------------------------------------------------------------- A2
f2 = [EST,
 'iifname "box0" ip daddr 10.122.3.5 tcp dport 80 accept',
 'iifname "box0" ip saddr 10.122.1.14 ip daddr 10.122.3.6 tcp dport 80 accept',
 'iifname { "pub0", "age0" } ip daddr 10.122.3.5 tcp dport 80 accept',
 'ip daddr 10.122.3.0/24 tcp dport 22 accept',
 'iifname "box0" ip saddr 10.122.1.15 ip daddr 10.122.3.5 tcp dport 22 accept']
r2 = [regla(1002201, "Prueba del sensor", "/prueba"), regla(1002202, "Corrigen un tiempo", "/vueltas/", "PUT"), regla(1002203, "Borran un turno", "/turnos/", "DELETE")]
A2 = dict(zonas=dict(box0=z(122, 1, tablet=14, taller=15), pub0=z(122, 2, pantalla=25), age0=z(122, 4, locutor=44), ser0=z(122, 3, tiempos=5, turnos=6)),
 escuchan=dict(tiempos=[80, 22], turnos=[80, 22]),
 pedidos=[("E1", "tablet", "10.122.3.5", "GET /prueba?ronda=1"), ("E2", "pantalla", "10.122.3.5", "GET /prueba?ronda=1"), ("E3", "locutor", "10.122.3.5", "GET /prueba?ronda=1"),
  ("E4", "tablet", "10.122.3.5", "PUT /vueltas/9"), ("E5", "tablet", "10.122.3.6", "DELETE /turnos/88"), ("E6", "locutor", "10.122.3.5", "tcp22"), ("E7", "pantalla", "10.122.3.5", "GET /podio.jpg"),
  ("E8", "taller", "10.122.3.5", "PUT /vueltas/12"), ("E9", "taller", "10.122.3.5", "tcp22"), ("E10", "locutor", "10.122.3.6", "GET /turnos")],
 rondas=[dict(nombre="1", filtro=f2, sensor=["ser0 -c 200"], reglas=r2),
  dict(nombre="2: sin la regla 6", filtro=f2[:-1], sensor=["ser0 -c 200"], reglas=r2),
  dict(nombre="3: sin la 5, con la 6", filtro=f2[:-2] + f2[-1:], sensor=["ser0"], reglas=r2)])

# ---------------------------------------------------------------- B
fb = [EST,
 'iifname { "sal0", "age0" } ip daddr 10.123.3.7 tcp dport 80 accept',
 'iifname "age0" ip daddr 10.123.3.9 tcp dport 3128 accept',
 'iifname "wg0" ip saddr 10.123.9.2 ip daddr 10.123.3.7 tcp dport 80 accept',
 'iifname "ser0" ip saddr 10.123.3.9 oifname "fue0" tcp dport 443 accept',
 'iifname "ser0" ip saddr 10.123.3.9 oifname "fue0" udp dport 53 accept',
 'iifname "age0" oifname "fue0" tcp dport 443 accept comment "bajar el modelo; dueño: Igor; revisar: 2026-10-15"']
rb = [regla(1002301, "Prueba del sensor", "/prueba"), regla(1002302, "Bajan la colección entera", "/coleccion.zip"), regla(1002303, "Cambian una ficha", "/fichas/", "PUT")]
sup = lambda ip: f"suppress gen_id 1, sig_id 1002303, track by_src, ip {ip}"
WG = r'''set -e; umask 077; cd /tmp; wg genkey > k1; wg genkey > k2
ip -n k-r1 link add wg0 type wireguard; ip -n k-r1 addr add 10.123.9.1/24 dev wg0
ip netns exec k-r1 wg set wg0 listen-port 51820 private-key k1 peer "$(wg pubkey < k2)" allowed-ips 10.123.9.2/32
ip -n k-r1 link set wg0 up; ip -n k-r1 route add 198.51.100.0/24 dev fue0
ip -n k-nora link add wg0 type wireguard; ip -n k-nora addr add 10.123.9.2/24 dev wg0
ip netns exec k-nora wg set wg0 private-key k2 peer "$(wg pubkey < k1)" allowed-ips 10.123.3.0/24 endpoint 203.0.113.30:51820
ip -n k-nora link set wg0 up; ip -n k-nora route add 10.123.3.0/24 dev wg0'''
B = dict(zonas=dict(sal0=z(123, 1, fichas=12, escaner=40), age0=z(123, 2, transcriptor=22), ser0=z(123, 3, audios=7, proxy=9), fue0=(["203.0.113.30/24"], {"nora": ["198.51.100.77/24"], "sitio": ["198.51.100.90/24"]})),
 extra=[WG], nat=' chain n { type nat hook postrouting priority srcnat; oifname "fue0" masquerade; }\n',
 escuchan=dict(audios=[80], proxy=[3128], sitio=[443]),
 pedidos=[("E1", "fichas", "10.123.3.7", "GET /prueba?ronda=6"), ("E2", "transcriptor", "10.123.3.7", "GET /prueba?ronda=6"), ("E3", "fichas", "10.123.3.7", "PUT /fichas/300"), ("E4", "escaner", "10.123.3.7", "PUT /fichas/501"),
  ("E5", "nora", "10.123.3.7", "GET /coleccion.zip"), ("E6", "transcriptor", "10.123.3.9", "CONNECT modelo.test:443"), ("E7", "transcriptor", "198.51.100.90", "tcp443"), ("E8", "nora", "10.123.3.9", "CONNECT modelo.test:443")],
 rondas=[dict(nombre="6", filtro=fb, sensor=["sal0", "age0", "fue0"], reglas=rb, umbral=sup("10.123.1.12")),
  dict(nombre="7: un sensor en ser0", filtro=fb[:-1], sensor=["ser0"], reglas=rb, umbral=sup("10.123.1.40"))])

# ---------------------------------------------------------------- B2
f4 = [EST,
 'iifname "bol0" ip daddr 10.124.3.4 tcp dport 80 accept',
 'iifname "age0" ip daddr 10.124.3.6 tcp dport 80 accept',
 'iifname "cop0" ip saddr 10.124.4.9 ip daddr 10.124.3.4 tcp dport 22 accept',
 'iifname "ser0" ip saddr 10.124.3.4 ip daddr 10.124.4.9 tcp dport 22 accept comment "la copia de cada noche; dueño: Tadeo; revisar: 2027-02-01"']
r4 = [regla(1002401, "Prueba del sensor", "/prueba"), regla(1002402, "Cambian una tarifa", "/tarifas/", "PUT")]
MUDAR = '''set -e; ip netns exec k-swser0 ip link del p3 ; ip -n k-r1 link add tec0 type veth peer name eth0 netns k-mantenimiento
ip -n k-r1 addr add 10.124.5.1/24 dev tec0; ip -n k-r1 link set tec0 up
ip -n k-mantenimiento addr add 10.124.5.8/24 dev eth0; ip -n k-mantenimiento link set eth0 up; ip -n k-mantenimiento route add default via 10.124.5.1'''
B2 = dict(zonas=dict(bol0=z(124, 1, caja=10), age0=z(124, 2, avisador=20), ser0=z(124, 3, tarifas=4, panel=6, mantenimiento=8), cop0=z(124, 4, copias=9)),
 escuchan=dict(tarifas=[80, 22], panel=[80], copias=[22]),
 pedidos=[("E1", "caja", "10.124.3.4", "GET /tarifas"), ("E2", "caja", "10.124.3.4", "PUT /tarifas/2"), ("E3", "mantenimiento", "10.124.3.4", "PUT /tarifas/5"), ("E4", "copias", "10.124.3.4", "tcp22"), ("E5", "tarifas", "10.124.4.9", "tcp22"),
  ("E6", "avisador", "10.124.3.4", "GET /tarifas"), ("E7", "caja", "10.124.3.4", "GET /prueba?ronda=12"), ("E8", "avisador", "10.124.3.6", "GET /prueba?ronda=12")],
 rondas=[dict(nombre="12", filtro=f4, sensor=["ser0"], reglas=r4),
  dict(nombre="13: mantenimiento en su zona, sin regla", mudar=MUDAR, filtro=f4[:-1], sensor=["ser0"], reglas=r4),
  dict(nombre="14: con la regla", filtro=f4[:-1] + ['iifname "tec0" ip saddr 10.124.5.8 ip daddr 10.124.3.4 tcp dport 80 accept'], sensor=["ser0"], reglas=r4)])
CASOS = dict(A=A, A2=A2, B=B, B2=B2)
