#!/usr/bin/env python3
"""Etiquetas de Vivero Quintral (caso ficticio): espera pedidos en 127.0.0.1:8631 y no hace nada más."""
import socket
import sys

with socket.create_server(("127.0.0.1", 8631)) as espera:
    print("etiquetas: espero pedidos para la impresora", file=sys.stderr, flush=True)
    while True:
        conexion, _ = espera.accept()
        print("etiquetas: llegó un pedido y no hay impresora", file=sys.stderr, flush=True)
        conexion.close()
