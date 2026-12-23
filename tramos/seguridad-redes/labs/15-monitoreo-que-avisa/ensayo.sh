#!/usr/bin/env bash
# TEMPORAL: segundo ensayo, con las órdenes de la práctica tal como están escritas. No queda en la entrega.
set -uo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq; apt-get install -y -qq --no-install-recommends suricata tcpdump nftables iproute2 procps curl python3 sudo ca-certificates > /tmp/apt.txt 2>&1 || tail -20 /tmp/apt.txt
useradd -m -s /bin/bash ana; echo 'ana ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/ana
cp -r /lab /home/ana/lab; chown -R ana: /home/ana/lab
cat > /tmp/practica.sh <<'P'
cd ~/lab; export USER=ana
bash preparar.sh 5
echo '== variantes del filtro'; for f in tmp-ensayo/v*.nft; do sudo nft -c -f $f && echo "nft acepta $f"; done
set -x
sudo bash red.sh armar
sudo bash red.sh probar
cat trabajo/servidor.txt; : > trabajo/servidor.txt
sudo ip netns exec sr15-r1 tcpdump -i serv0 -U -Z "$USER" -w trabajo/r1.pcap 2> trabajo/r1.txt & sleep 1
sudo ip netns exec sr15-taller curl "http://10.15.2.10/prueba-del-sensor?ronda=1"
sudo ip netns exec sr15-agente curl "http://10.15.2.10/prueba-del-sensor?ronda=1"
sudo ip netns exec sr15-agente curl "http://10.15.2.10/sueldos"
sleep 1; sudo pkill -INT tcpdump; sleep 1; cat trabajo/r1.txt; cp trabajo/servidor.txt trabajo/servidor-1.txt
mkdir trabajo/s1
suricata -r trabajo/r1.pcap -S propia/vigilancia.rules -k none -l trabajo/s1
python3 leer.py eve trabajo/s1/eve.json
python3 avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
cat trabajo/servidor.txt
python3 leer.py captura trabajo/r1.pcap
sudo bash red.sh ronda 2 apagado
python3 avisar.py propia/avisar.txt 2 trabajo/r2.pcap trabajo/s2/eve.json trabajo/avisos.txt
python3 avisar.py propia/avisar.txt 2 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
sudo bash red.sh ronda 3 taller0
mkdir trabajo/s3
suricata -r trabajo/r3.pcap -S propia/vigilancia.rules -k none -l trabajo/s3
python3 avisar.py propia/avisar.txt 3 trabajo/r3.pcap trabajo/s3/eve.json trabajo/avisos.txt
mkdir trabajo/s1b
suricata -r trabajo/r1.pcap -S propia/vigilancia.rules -l trabajo/s1b
python3 avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1b/eve.json trabajo/avisos.txt
sudo bash red.sh ronda 3 taller0
sudo bash red.sh borrar; sudo bash red.sh borrar; ip netns list; pgrep -a python3
mkdir trabajo/cal trabajo/doble
suricata -r calesitas/captura -S calesitas/vigilancia.rules -k none -l trabajo/cal
suricata -r tmp-ensayo/doble -S calesitas/vigilancia.rules -k none -l trabajo/doble
python3 leer.py eve trabajo/cal/eve.json; python3 leer.py eve trabajo/doble/eve.json
python3 avisar.py calesitas/avisar.txt 7 calesitas/captura trabajo/cal/eve.json trabajo/cal/avisos.txt
bash check.sh arreglo
set +x
ls -lR trabajo | head -60; free -m | head -2
rm -f trabajo/*/suricata.log trabajo/*/stats.log trabajo/*/fast.log; tar cz trabajo | base64 -w 120 | sed 's/^/@@/'
P
sudo -u ana -H bash /tmp/practica.sh 2>&1
