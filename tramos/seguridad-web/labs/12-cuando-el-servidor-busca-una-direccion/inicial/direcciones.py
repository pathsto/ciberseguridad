"""Qué dice ipaddress de cada dirección. No usa la red ni Flask."""
from ipaddress import ip_address

DIRECCIONES = [
    "192.31.196.10",
    "127.0.0.1",
    "192.168.1.20",
    "100.64.0.9",
    "203.0.113.7",
    "224.0.0.1",
    "2620:4f:8000::50",
    "fd12:3456:789a::5",
    "::ffff:127.0.0.1",
]

print(f"{'dirección':20} is_private is_global is_multicast")
for texto in DIRECCIONES:
    ip = ip_address(texto)
    print(f"{texto:20} {str(ip.is_private):10} {str(ip.is_global):9} {ip.is_multicast}")
