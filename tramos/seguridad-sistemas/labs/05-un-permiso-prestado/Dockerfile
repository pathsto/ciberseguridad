# Para quien mantiene la clase: hace la práctica en Debian 13. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update \
    && apt-get install -y --no-install-recommends sudo systemd python3 nano procps openssh-client \
    && mkdir -m 755 /evidencia
WORKDIR /laboratorio
COPY . ./
RUN bash evidencia.sh > /evidencia/salida.txt 2>&1 || { cat /evidencia/salida.txt; exit 1; }
RUN chmod -R a+rX /laboratorio /evidencia \
    && runuser -u nobody -- bash probar.sh > /tmp/verificador.txt 2>&1 || { tail -n 40 /tmp/verificador.txt; exit 1; }
RUN tail -n 1 /tmp/verificador.txt > /evidencia/verificador.txt
USER 65534:65534
CMD ["bash"]
