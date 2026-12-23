export DEBIAN_FRONTEND=noninteractive
(apt-get update && apt-get install -y --no-install-recommends suricata python3) > /tmp/apt 2>&1 || { tail -20 /tmp/apt; exit 1; }
useradd -m ana; cp -R /lab /home/ana/lab; chown -R ana /home/ana/lab
cat > /home/ana/e.sh <<'E'
cd ~/lab
for r in A B C; do bash correr.sh reglas/$r.rules /tmp/eve/$r > /dev/null; done
python3 - <<'P'
import json,pathlib,shutil
for f in pathlib.Path('/tmp/eve').glob('*/*/eve.json'):
    d=pathlib.Path('datos/eve')/f.parent.relative_to('/tmp/eve'); d.mkdir(parents=True)
    (d/'eve.json').write_text(''.join(l for l in open(f) if json.loads(l)['event_type']!='stats'))
P
bash preparar.sh 3
p() { echo; echo "### $1"; printf '%s\n' "$1" > trabajo/mia.rules; bash check.sh regla; echo "[salida $?]"; }
sed -i 's/^mia$/mia 2 5/;s/^A$/A 1 2 4 5 6/;s/^B$/B 2 6/;s/^C$/C 2 5/;s/^nuevas$/nuevas 7/;s/^ronda$/ronda d/' trabajo/respuestas.txt
p 'alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"Pedido a la ruta vieja"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1000100; rev:1;)'
bash check.sh; echo "[salida $?]"
p 'alert tcp 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; flow:established,to_server; content:"/interno/respaldo"; sid:1;)'
p 'alert http 10.12.1.0/24 any -> 10.12.2.20 80 (msg:"x"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1;)'
p 'drop http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1;)'
p 'alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1; rev:1)'
p 'alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; flow:established,to_server; content:"/interno/respaldo"; http.uri; startswith; sid:1;)'
p 'alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; flow:established,to_server; content:"/interno/respaldo"; startswith; sid:1;)'
p 'alert http [10.12.1.0/24] 1024: -> 10.12.2.20 !8443 (msg:"x"; flow:established,to_server; http.uri.raw; content:"/interno/respaldo"; startswith; sid:1;)'
echo; echo '### dos reglas'; printf '%s\n' '# dos puertos, dos reglas' 'alert http 10.12.1.0/24 any -> 10.12.2.20 80 (msg:"x"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1;)' 'alert http 10.12.1.0/24 any -> 10.12.2.20 8080 (msg:"x"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:2;)' > trabajo/mia.rules; bash check.sh regla
echo '== bloquear'
sed 's/^alert/drop/' reglas/C.rules > trabajo/bloquear.rules
for m in '' --simulate-ips; do for c in 2 7; do mkdir trabajo/b$c$m; suricata -r datos/captura-$c.pcap -S trabajo/bloquear.rules -l trabajo/b$c$m $m > /dev/null 2>&1; done; mkdir trabajo/j$m; mv trabajo/b2$m trabajo/j$m/captura-2; mv trabajo/b7$m trabajo/j$m/captura-7; python3 leer.py avisos trabajo/j$m; done
echo '== hiperscan y sin él: v4 dio dos avisos'
cut -c1-330 trabajo/salida-1/captura-5/eve.json | head -1
tar -C datos -c eve | gzip -9 | base64 -w 200 > /tmp/t; echo TARINI; cat /tmp/t; echo; echo TARFIN
E
chmod a+r /home/ana/e.sh
su ana -c 'bash ~/e.sh'
