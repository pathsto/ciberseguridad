# Para probar el laboratorio en Debian 13 con el sqv y el apt de verdad. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
# Sin estos dos ajustes de la imagen, apt guarda los índices como en una instalación común.
RUN rm -f /etc/apt/apt.conf.d/docker-gzip-indexes /etc/apt/apt.conf.d/docker-clean \
    && apt-get update \
    && apt-get install -y --no-install-recommends python3 sudo \
    && useradd --uid 1000 estudiante
# Un reemplazo hecho por apt, con el programa andando: qué muestra /proc.
RUN mkdir /evidencia; sleep 900 & pid=$!; sleep 1; \
    { ls -l /proc/$pid/exe; grep -m1 'libc\.so' /proc/$pid/maps; } > /evidencia/antes.txt \
    && apt-get install -y --reinstall coreutils libc6 \
    && { ls -l /proc/$pid/exe; grep -m1 'libc\.so' /proc/$pid/maps; } > /evidencia/despues.txt \
    && kill $pid
RUN mkdir /paquete && cd /paquete && chown _apt . && apt-get download sudo && chmod -R a+rX /paquete
WORKDIR /laboratorio
COPY *.py *.sh ./
USER 1000:1000
CMD ["bash"]
