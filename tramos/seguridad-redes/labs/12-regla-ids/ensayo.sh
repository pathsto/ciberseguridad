export DEBIAN_FRONTEND=noninteractive
(apt-get update && apt-get install -y --no-install-recommends suricata python3) > /tmp/apt 2>&1 || { tail -20 /tmp/apt; exit 1; }
useradd -m ana; cp -R /lab /home/ana/lab; chown -R ana /home/ana/lab
cat > /home/ana/e.sh <<'E'
cd ~/lab
cat > e.py <<'P'
import subprocess,pathlib,sys
from capturas import *
import leer
def P(m,r,c='x'): return pedido(m,r,'x',c if m in('POST','PUT') else '')
def req(o,d,p,m,r,cod=200,cuerpo='Listo.\n'):
    q=(IDA,(f"{m} {r} HTTP/1.1\r\nHost: x.test\r\nContent-Length: {0 if m in('GET','DELETE') else 5}\r\n\r\n"+('' if m in('GET','DELETE') else 'hola\n')).encode())
    return conexion((o,40000),(d,p),[q,respuesta(cod,cuerpo)])
def caso(n,regla,caps):
    d=pathlib.Path('/tmp/z')/n; d.mkdir(parents=True); (d/'r.rules').write_text(regla+'\n')
    for k,c in caps.items(): guardar(d/f'{k}.pcap',c,(17,0,0))
    r=subprocess.run(['bash','correr.sh',str(d/'r.rules'),str(d/'s'),*map(str,sorted(d.glob('*.pcap')))],text=True,capture_output=True)
    print('\n###',n,regla); print(r.stdout+r.stderr)
S='10.13.2.8'; M='10.13.1.5'
l1={'1-delete':req(M,S,80,'DELETE','/turnos/31'),'2-get':req(M,S,80,'GET','/turnos/31'),'3-resp':req(M,S,80,'GET','/ayuda',200,'DELETE borra un turno\n'),'4-ruta':req(M,S,80,'GET','/DELETE'),'5-otro':req(M,'10.13.2.9',80,'DELETE','/turnos/31'),'6-404':req(M,S,8080,'DELETE','/turnos/99',404)}
caso('L1','alert http 10.13.1.0/24 any -> 10.13.2.8 any (msg:"Alguien borra un turno"; flow:established,to_server; http.method; content:"DELETE"; sid:1000021; rev:1;)',l1)
l2={'1-prueba':req(M,S,80,'GET','/prueba'),'2-param':req(M,S,80,'GET','/prueba?pista=2'),'3-resp':req(M,S,80,'GET','/ayuda',200,'Sacar /prueba\n'),'4-fotos':req(M,S,80,'GET','/fotos/prueba'),'5-post':req(M,S,80,'POST','/prueba'),'6-largo':req(M,S,80,'GET','/pruebas-de-luces')}
for n,o in (('L2a','content:"/prueba"'),('L2b','http.uri; content:"/prueba"'),('L2c','http.uri; content:"/prueba"; startswith'),('L2d','flow:established,to_server; content:"/prueba"')):
    caso(n,f'alert tcp 10.13.1.0/24 any <> {S} any (msg:"x"; {o}; sid:1000022; rev:1;)' if n=='L2a' else f'alert http 10.13.1.0/24 any -> {S} any (msg:"x"; {o}; sid:1000022; rev:1;)',l2)
D='10.14.2.9'
p6={'1':req('10.14.1.5',D,80,'PUT','/moldes/12'),'2':req('10.14.1.18',D,80,'PUT','/moldes/12'),'3':req('10.14.1.18',D,8080,'PUT','/moldes/13'),'4':req('10.14.1.18',D,80,'GET','/moldes/12'),'5':req('10.14.1.22',D,80,'PUT','/viejos/moldes/3'),'6':conexion(('10.14.1.22',40000),(D,8443),cifrado())}
caso('P6mala','drop http any any -> 10.14.2.9 80 (msg:"Molde cambiado"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/moldes"; sid:1000031; rev:1;)',p6)
caso('P6buena','alert http [10.14.1.0/24,!10.14.1.5] any -> 10.14.2.9 any (msg:"Molde cambiado desde otro equipo"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/moldes/"; startswith; sid:1000031; rev:2;)',p6)
f1={'1':req('10.15.1.12','10.15.2.6',80,'GET','/ayuda',200,'Se apaga en /apagar\n'),'2':req('10.15.1.12','10.15.2.6',80,'GET','/apagar')}
caso('F1','alert http any any -> any any (msg:"Página de apagado"; content:"/apagar"; sid:1000041; rev:1;)',f1)
T='10.16.2.7'
f6={'1':req('10.16.3.4',T,80,'POST','/puntos'),'2':req('10.16.1.4',T,80,'POST','/puntos'),'3':req('10.16.3.4',T,80,'GET','/puntos'),'4':req('10.16.3.4',T,80,'POST','/fotos/puntos'),'5':req('10.16.3.4',T,8080,'POST','/puntos?cancha=2',403)}
caso('F6','alert http !10.16.1.0/24 any -> 10.16.2.7 any (msg:"Puntos cargados desde otra red"; flow:established,to_server; http.method; content:"POST"; http.uri; content:"/puntos"; startswith; sid:1000051; rev:1;)',f6)
P
python3 -B e.py
bash preparar.sh 3 
q() { bash check.sh regla; echo "[salida $?]"; }
printf '%s\n' 'alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; \' ' flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1;)' > trabajo/mia.rules; q
printf '%s\n' 'alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1;)' 'pass http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"x"; flow:established,to_server; http.uri; content:"/interno/respaldo-guia"; startswith; sid:2;)' > trabajo/mia.rules; q; python3 leer.py avisos trabajo/salida-2
sed 's/content:"/content:"\/interno\/respaldo-guia"; startswith; sid:9;) #/;s/^alert/pass/' reglas/C.rules > trabajo/x.rules; cat trabajo/x.rules
E
chmod a+r /home/ana/e.sh
su ana -c 'bash ~/e.sh'
