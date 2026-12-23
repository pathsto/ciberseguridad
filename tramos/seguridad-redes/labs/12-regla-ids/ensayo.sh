export DEBIAN_FRONTEND=noninteractive
(apt-get update && apt-get install -y --no-install-recommends suricata python3) > /tmp/apt 2>&1 || { tail -20 /tmp/apt; exit 1; }
grep -i suricata /tmp/apt | tail -8
cat /etc/debian_version; dpkg -l suricata | tail -1; suricata -V
echo '== postinst'; cat /var/lib/dpkg/info/suricata.postinst
echo '== unidad'; cat /usr/lib/systemd/system/suricata.service
ls -l /etc/suricata; ls -ld /var/log/suricata /run/suricata* 2>&1
grep -n 'HOME_NET:' /etc/suricata/suricata.yaml; grep -n 'midstream' /etc/suricata/suricata.yaml; grep -n -A12 '^af-packet' /etc/suricata/suricata.yaml; grep -n 'suricata' /etc/passwd
useradd -m ana; cp -R /lab /home/ana/lab; chown -R ana /home/ana/lab
cat > /home/ana/e.sh <<'E'
cd ~/lab; id
t() { echo; echo "### $*"; "$@"; echo "[salida $?]"; }
mkdir /tmp/uno; t suricata -T -S reglas/C.rules -l /tmp/uno
t suricata -r datos/captura-2.pcap -S reglas/C.rules -l /tmp/uno; ls -l /tmp/uno; cat /tmp/uno/fast.log; cat /tmp/uno/eve.json | cut -c1-1500
for r in A B C; do t bash correr.sh reglas/$r.rules /tmp/eve/$r; done
echo '== nombres de eventos'; cat /tmp/eve/*/*/eve.json | python3 -c 'import sys,json,collections; print(collections.Counter(json.loads(l)["event_type"] for l in sys.stdin))'
n=0
v() { n=$((n+1)); printf '%s\n' "$1" > /tmp/v$n.rules; echo; echo "### v$n $1"; bash correr.sh /tmp/v$n.rules /tmp/v$n > /tmp/v$n.txt 2>&1; s=$?; if [ $s = 0 ]; then grep -E '^captura' /tmp/v$n.txt | tr '\n' ';'; echo; else echo "salida $s"; tail -6 /tmp/v$n.txt; fi; }
H='10.12.1.0/24 any -> 10.12.2.20 any'
v "alert http \$HOME_NET any -> 10.12.2.20 any (msg:\"x\"; flow:to_server,established; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_server; content:\"/interno/respaldo\"; http_uri; depth:17; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,from_client; http.uri; content:\"/INTERNO/respaldo\"; nocase; startswith; sid:1;)"
v "alert tcp $H (msg:\"x\"; flow:established,to_server; content:\"GET /interno/respaldo\"; startswith; sid:1;)"
v "alert tcp $H (msg:\"x\"; flow:established,to_server; content:\"GET /interno/respaldo\"; sid:1;)"
v "alert http $H (msg:\"x\"; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http 10.12.1.0/24 any -> 10.12.2.20 [80,8080] (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_server; http.uri; pcre:\"/^\/interno\/respaldo(\?|\$)/\"; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; content:!\"/interno/respaldo-guia\"; startswith; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; content:!\"-guia\"; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_server; http.request_line; content:\"GET /interno/respaldo\"; startswith; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_client; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http 10.12.2.20 any -> 10.12.1.0/24 any (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http any any -> any any (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http 10.12.1.0/24 any <> 10.12.2.20 any (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; endswith; sid:1;)"
v "alert tcp $H (msg:\"x\"; content:\"/interno/respaldo\"; sid:1;)"
v "alert tcp $H (msg:\"x\"; flow:established,to_server; content:\"/interno/respaldo\"; sid:1;)"
v "alert http $H (msg:\"x\"; flow:established,to_server; http.uri; content:\"interno/respaldo\"; startswith; sid:1;)"
v "alert http 10.12.1.0/24 -> 10.12.2.20 any (msg:\"x\"; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "alert http $H (msg:\"x\"; http.uri; content:\"/interno/respaldo\"; startswith)"
v "alert http $H (msg:\"x\"; http.uri; content:\"/interno/respaldo\"; startswith;)"
v "drop http $H (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
v "reject http $H (msg:\"x\"; flow:established,to_server; http.uri; content:\"/interno/respaldo\"; startswith; sid:1;)"
for x in 23 24; do cat /tmp/v$x/captura-2/eve.json | grep -E '"alert"|"drop"' | cut -c1-900; done
echo '== simulate-ips'
sed 's/^alert/drop/' reglas/C.rules > /tmp/D.rules
for c in 1 2 7; do for m in '' --simulate-ips; do mkdir /tmp/ips$c$m; suricata -r datos/captura-$c.pcap -S /tmp/D.rules -l /tmp/ips$c$m $m; echo "-- captura $c [$m]"; python3 -c '
import sys,json
for l in open(sys.argv[1]):
    e=json.loads(l)
    if e["event_type"]!="stats": print(json.dumps(e))' /tmp/ips$c$m/eve.json; done; done
echo '== midstream'
mkdir /tmp/mid; t suricata -r datos/captura-8.pcap -S reglas/C.rules -l /tmp/mid --set stream.midstream=true; cat /tmp/mid/fast.log
echo '== rondas'
cat > /tmp/r.py <<'P'
import sys,subprocess,pathlib
sys.path.insert(0,'.')
from capturas import ronda,guardar
import leer
mal=0
for n in range(1,17):
    d=pathlib.Path(f'/tmp/ronda-{n}'); d.mkdir()
    r=ronda(n)
    for l,(a,p) in r.items(): guardar(d/f'{l}.pcap',p,(15,0,0))
    subprocess.run(['bash','correr.sh','reglas/ronda.rules',str(d/'s'),*map(str,sorted(d.glob('*.pcap')))],check=True,stdout=subprocess.DEVNULL)
    dio={k:bool(v) for k,v in leer.avisos(d/'s').items()}
    ok=dio=={l:a for l,(a,_) in r.items()}; mal+=not ok
    print(n,ok,''.join(l for l in dio if dio[l]))
print('mal:',mal)
P
time python3 -B /tmp/r.py
echo '== tar'
python3 - <<'P'
import json,pathlib
for f in pathlib.Path('/tmp/eve').glob('*/*/eve.json'):
    d=pathlib.Path('/tmp/sin')/f.parent.relative_to('/tmp/eve'); d.mkdir(parents=True)
    (d/'eve.json').write_text(''.join(l for l in open(f) if json.loads(l)['event_type']!='stats'))
P
echo TARINI; tar -C /tmp/sin -c . | xz -9 | base64 -w 200; echo TARFIN
E
chmod a+r /home/ana/e.sh
su ana -c 'bash ~/e.sh'
