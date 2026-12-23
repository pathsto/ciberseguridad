#!/usr/bin/env bash
# TEMPORAL: ensayo único dentro de un contenedor debian:trixie del CI. No queda en la entrega.
set -uo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq; apt-get install -y -qq --no-install-recommends suricata tcpdump nftables iproute2 procps curl python3 time util-linux ca-certificates > /tmp/apt.txt 2>&1 || tail -20 /tmp/apt.txt
useradd -m ana; cp -r /lab /home/ana/lab; chown -R ana: /home/ana/lab; cd /home/ana/lab
export SUDO_UID=$(id -u ana) SUDO_GID=$(id -g ana)
como() { setpriv --reuid=ana --regid=ana --init-groups env HOME=/home/ana "$@"; }
dpkg -l suricata tcpdump nftables curl python3 | tail -5; head -2 /etc/os-release
echo '== armar'; time bash red.sh armar; bash red.sh probar
nft_c() { ip netns exec sr15-r1 nft -c -f "$1" && echo "nft acepta $1"; }; nft_c calesitas/filtro.nft
echo '== a mano, ronda 1'
ip netns exec sr15-r1 tcpdump -i serv0 -U -Z ana -w trabajo/r1.pcap 2> trabajo/r1.txt & sleep 1
for u in taller:/prueba-del-sensor?ronda=1 agente:/prueba-del-sensor?ronda=1 agente:/sueldos; do ip netns exec "sr15-${u%%:*}" curl -s "http://10.15.2.10${u#*:}"; done
sleep 1; pkill -INT tcpdump; wait %1; cat trabajo/r1.txt; ls -l trabajo; cat trabajo/servidor.txt
pasar() { local n=$1 c=$2; shift 2; mkdir -p "trabajo/$n"; chown ana: "trabajo/$n"
  como /usr/bin/time -f '%e s, %M KB' suricata -r "$c" -S propia/vigilancia.rules -l "trabajo/$n" "$@" 2>&1 | tail -8; python3 -B leer.py eve "trabajo/$n/eve.json"; }
echo '== con -k none'; pasar s1 trabajo/r1.pcap -k none
echo '== sin -k'; pasar s1sink trabajo/r1.pcap
grep -h '"event_type":"stats"' trabajo/s1sink/eve.json | tail -1 | grep -o '"invalid_checksum":[0-9]*\|"kernel_[a-z]*":[0-9]*\|"alert":[0-9]*'
grep -i 'checksum\|kernel\|detect.alert\|decoder.pkts' trabajo/s1/stats.log trabajo/s1sink/stats.log
como python3 -B leer.py captura trabajo/r1.pcap
como python3 -B avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
echo "-- sin -k:"; como python3 -B avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1sink/eve.json trabajo/otros.txt
echo '== ronda 2, apagado'; bash red.sh ronda 2 apagado; pasar s2 trabajo/r2.pcap -k none
como python3 -B avisar.py propia/avisar.txt 2 trabajo/r2.pcap trabajo/s2/eve.json trabajo/avisos.txt
echo '-- archivos viejos:'; como python3 -B avisar.py propia/avisar.txt 2 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
echo '== ronda 3, taller0'; bash red.sh ronda 3 taller0; pasar s3 trabajo/r3.pcap -k none
como python3 -B avisar.py propia/avisar.txt 3 trabajo/r3.pcap trabajo/s3/eve.json trabajo/avisos.txt
echo '== ronda 4, agente0'; bash red.sh ronda 4 agente0; pasar s4 trabajo/r4.pcap -k none
como python3 -B avisar.py propia/avisar.txt 4 trabajo/r4.pcap trabajo/s4/eve.json trabajo/avisos.txt
echo '== intento prohibido visto en agente0 y en serv0'
for i in agente0 serv0; do ip netns exec sr15-r1 tcpdump -i $i -U -Z ana -w trabajo/p-$i.pcap 2>/dev/null & done; sleep 1
bash red.sh probar; sleep 1; pkill -INT tcpdump; wait %2 %3 2>/dev/null; for i in agente0 serv0; do python3 -B leer.py captura trabajo/p-$i.pcap; done
echo '== -i any'
ip netns exec sr15-r1 tcpdump -i any -U -Z ana -w trabajo/any.pcap & sleep 1; bash red.sh ronda 5 apagado; sleep 1; pkill -INT tcpdump; sleep 1
pasar any trabajo/any.pcap -k none
echo '== calesitas'
mkdir trabajo/cal; chown ana: trabajo/cal
como suricata -r calesitas/captura -S calesitas/vigilancia.rules -l "$PWD/trabajo/cal" -k none 2>&1 | tail -6
python3 -B leer.py eve trabajo/cal/eve.json
python3 -B avisar.py calesitas/avisar.txt 7 calesitas/captura trabajo/cal/eve.json trabajo/cal/avisos.txt
echo '== borrar'; bash red.sh borrar; ip netns list; pgrep -a python3
cat trabajo/avisos.txt
rm -f trabajo/*/suricata.log; tar cz trabajo | base64 -w 120 | sed 's/^/@@/'
