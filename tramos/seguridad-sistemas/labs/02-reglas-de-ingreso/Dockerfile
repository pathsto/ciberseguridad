# Un Debian 13 que se descarta al salir, para hacer la práctica sin una máquina virtual.
# Al armarlo corre en-debian.sh: la práctica de punta a punta, con pamtester y una cuenta inventada.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update \
    && apt-get install -y --no-install-recommends pamtester sudo passwd nano python3 \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /pam
COPY . .
RUN EQUIPO_DESCARTABLE=si bash en-debian.sh && chmod -R a+rX /pam
CMD ["bash"]
