"""Arma cada red con network namespaces, hace los pedidos y muestra qué quedó en cada paso."""
import json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
from casos import CASOS

def sh(*o, ok=True, **k):
    r = subprocess.run([str(x) for x in o], text=True, capture_output=True, **k)
    if ok and r.returncode: sys.exit(f"FALLA {o}\n{r.stdout}\n{r.stderr}")
    return r
def en(ns, *o, **k): return sh("ip", "netns", "exec", ns, *o, **k)

SERV = r'''
import http.server, socket, sys, threading
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"
    def r(self):
        n = int(self.headers.get("Content-Length") or 0); self.rfile.read(n)
        c = b"x" * (400000 if self.path.startswith("/podio") else 20)
        self.send_response(200); self.send_header("Content-Length", str(len(c))); self.end_headers(); self.wfile.write(c)
        print(f"{self.client_address[0].replace('::ffff:','')} {self.command} {self.path} 200", flush=True)
    do_GET = do_PUT = do_DELETE = do_CONNECT = r
    def log_message(self, *a): pass
class S(http.server.ThreadingHTTPServer): address_family = socket.AF_INET6
def tcp(p):
    s = socket.socket(socket.AF_INET6); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.bind(("::", p)); s.listen()
    while True:
        c, a = s.accept(); print(f"{a[0].replace('::ffff:','')} tcp/{p} abierta", flush=True); c.sendall(b"SSH-2.0-prueba\r\n"); c.close()
for p in map(int, sys.argv[1:]):
    threading.Thread(target=tcp, args=(p,)).start() if p in (22, 443) else threading.Thread(target=S(("::", p), H).serve_forever).start()
'''
PEDIR = 'import socket,sys\ntry:\n s=socket.create_connection((sys.argv[1],int(sys.argv[2])),3);print("abierta",s.recv(30).decode().strip())\nexcept Exception as e:print("sin respuesta" if isinstance(e,TimeoutError) else repr(e))'

def armar(c):
    for ns in sh("ip", "netns", "list").stdout.split("\n"):
        if ns.startswith("k-"):
            sh("ip", "netns", "pids", ns.split()[0]); [sh("kill", "-9", p, ok=False) for p in sh("ip", "netns", "pids", ns.split()[0]).stdout.split()]
            sh("ip", "netns", "del", ns.split()[0])
    sh("ip", "netns", "add", "k-r1"); en("k-r1", "ip", "link", "set", "lo", "up")
    for z, (gws, hosts) in c["zonas"].items():
        sw = "k-sw" + z; sh("ip", "netns", "add", sw)
        en(sw, "ip", "link", "add", "name", "puente0", "type", "bridge"); en(sw, "ip", "link", "set", "puente0", "up")
        sh("ip", "link", "add", z, "netns", "k-r1", "type", "veth", "peer", "name", "p0", "netns", sw)
        en(sw, "ip", "link", "set", "p0", "master", "puente0", "up"); en("k-r1", "ip", "link", "set", z, "up")
        for g in gws: en("k-r1", "ip", "addr", "add", g, "dev", z, *(["nodad"] if ":" in g else []))
        for i, (h, dirs) in enumerate(hosts.items(), 1):
            ns = "k-" + h; sh("ip", "netns", "add", ns); en(ns, "ip", "link", "set", "lo", "up")
            sh("ip", "link", "add", "eth0", "netns", ns, "type", "veth", "peer", "name", f"p{i}", "netns", sw)
            en(sw, "ip", "link", "set", f"p{i}", "master", "puente0", "up"); en(ns, "ip", "link", "set", "eth0", "up")
            for d in dirs:
                en(ns, "ip", "addr", "add", d, "dev", "eth0", *(["nodad"] if ":" in d else []))
                g = [x for x in gws if (":" in x) == (":" in d)][0].split("/")[0]
                if ":" not in d and d.split(".")[0] != g.split(".")[0]: en(ns, "ip", "route", "add", g, "dev", "eth0")
                en(ns, "ip", *(["-6"] if ":" in d else []), "route", "add", "default", "via", g, "dev", "eth0", *(["onlink"] if ":" not in d else []))
    # Un paquete por segmento, como en un cable: sin esto, veth los pasa agrupados.
    for ns in sh("ip", "netns", "list").stdout.split("\n"):
        if ns.startswith("k-"):
            for i in json.loads(en(ns.split()[0], "ip", "-j", "link").stdout):
                if i["ifname"] not in ("lo", "puente0"): en(ns.split()[0], "ethtool", "-K", i["ifname"], "tso", "off", "gso", "off", "gro", "off")
    en("k-r1", "sysctl", "-qw", "net.ipv4.ip_forward=1", "net.ipv6.conf.all.forwarding=1")
    for o in c.get("extra", []): sh("bash", "-c", o)
    for h, ps in c["escuchan"].items():
        c.setdefault("_log", {})[h] = f"/tmp/k-{h}.log"
        subprocess.Popen(["ip", "netns", "exec", "k-" + h, "python3", "-c", SERV, *map(str, ps)], stdout=open(f"/tmp/k-{h}.log", "w"), stderr=subprocess.STDOUT)
    time.sleep(2)

def filtro(reglas, nat=""):
    f = "flush ruleset\ntable inet f {\n chain forward {\n type filter hook forward priority filter; policy drop;\n meta l4proto ipv6-icmp accept\n" + "\n".join(reglas) + "\n }\n" + nat + "}\n"
    Path("/tmp/f.nft").write_text(f); en("k-r1", "nft", "-c", "-f", "/tmp/f.nft"); en("k-r1", "nft", "-f", "/tmp/f.nft")

def ronda(c, r):
    print(f"\n---- ronda: {r['nombre']}")
    filtro(r["filtro"], c.get("nat", ""))
    for l in c["_log"].values(): open(l, "w").close()
    base = Path(tempfile.mkdtemp(prefix="kit-")); base.chmod(0o777)
    ts = []
    for i, s in enumerate(r["sensor"]):
        a = s.split(); ts.append(subprocess.Popen(["ip", "netns", "exec", "k-r1", "tcpdump", "-U", "-nn", "-Z", "root", "-i", a[0], *a[1:1], "-w", str(base / f"{i}.pcap"), *a[1:]], stderr=open(base / f"{i}.txt", "w")))
    time.sleep(2)
    for e, h, dst, que in c["pedidos"]:
        if que.startswith("tcp"): res = en("k-" + h, "python3", "-c", PEDIR, dst, que[3:]).stdout.strip()
        else:
            m, ruta = que.split(); p = "3128" if m == "CONNECT" else "80"
            if m == "CONNECT": cmd = ["curl", "-s", "-o", "/dev/null", "-m", "3", "-w", "%{http_connect}", "-x", f"http://{dst}:3128", "https://" + ruta]
            else: cmd = ["curl", "-s", "-o", "/dev/null", "-m", "3", "-w", "%{http_code}", "-X", m, *(["-d", "v=1"] if m == "PUT" else []), f"http://{'[' + dst + ']' if ':' in dst else dst}{ruta}"]
            res = en("k-" + h, *cmd, ok=False).stdout.strip().replace("000", "sin respuesta")
        print(f"  cliente {e} {h} -> {dst} {que}: {res}"); time.sleep(0.3)
    time.sleep(1)
    for t in ts: t.terminate(); t.wait()
    for h, l in c["_log"].items():
        for x in open(l).read().replace("\0", "").splitlines(): print(f"  servidor {h}: {x}")
    for i, s in enumerate(r["sensor"]):
        print(f"  sensor «{s}»: " + " | ".join(x for x in open(base / f"{i}.txt").read().splitlines() if "packet" in x))
        syn = sh("tcpdump", "-nn", "-t", "-r", base / f"{i}.pcap", "(tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn) or (ip6 and tcp and ip6[53] & 0x12 == 2)", ok=False).stdout
        for x in dict.fromkeys(re.sub(r": Flags.*", "", x) for x in syn.splitlines()): print("    SYN " + x)
        for x in sorted(set(sh("tcpdump", "-nn", "-t", "-r", base / f"{i}.pcap", "udp", ok=False).stdout.splitlines()))[:3]: print("    UDP " + x)
        (base / "k.rules").write_text("\n".join(r["reglas"]) + "\n")
        for nombre, umbral in {"": r.get("umbral", ""), " (sin threshold)": ""}.items() if r.get("umbral") else {"": ""}.items():
            (base / "threshold.config").write_text(umbral + "\n"); out = base / f"s{i}{len(nombre)}"; out.mkdir(); os.chmod(out, 0o777); os.chmod(base / f"{i}.pcap", 0o644)
            q = sh("docker", "run", "--rm", "-v", f"{base}:/k", "suri", "suricata", "-r", f"/k/{i}.pcap", "-S", "/k/k.rules", "-k", "none", "-l", f"/k/{out.name}", "--set", "threshold-file=/k/threshold.config")
            for x in (q.stdout + q.stderr).splitlines():
                if x.startswith(("E:", "W:")): print("    suricata " + x)
            for x in (out / "eve.json").read_text().splitlines():
                j = json.loads(x)
                if j["event_type"] == "alert": print(f"    ALERTA{nombre} {j['src_ip']} -> {j['dest_ip']} {j['alert']['signature_id']} {j['alert']['signature']} {j.get('http', {}).get('url')}")

for nombre, c in CASOS.items():
    print(f"\n======== caso {nombre}")
    armar(c)
    for r in c["rondas"]:
        if "mudar" in r: sh("bash", "-c", r["mudar"])
        ronda(c, r)
print("\nTodo corrió.")
