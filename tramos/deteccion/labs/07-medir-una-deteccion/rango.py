"""Da un rango del 95 % a partir de una muestra.

python3 rango.py 6 30 300   6 útiles en 30 sorteadas de 300
python3 rango.py 0 60       0 fallas en 60 casos, sin un total del que se sorteó
"""
import sys
from math import comb


def de_un_total(k, n, total, K):
    """Probabilidad de sacar k útiles en n, sin repetir, si en el total hay K."""
    return comb(K, k) * comb(total - K, n - k) / comb(total, n)


def sin_total(k, n, p):
    """Probabilidad de k en n casos independientes, si cada uno tiene probabilidad p."""
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def rango(k, n, total=None):
    """Prueba cada valor posible y se queda con los que no hacen raro ese resultado."""
    # Con 0 (o con todos) no hay nada que cortar de un lado: el 5 % va entero del otro.
    corte = 0.05 if k in (0, n) else 0.025
    if total:
        prob, valores = (lambda j, K: de_un_total(j, n, total, K)), range(total + 1)
    else:
        prob, valores = (lambda j, m: sin_total(j, n, m / 1000)), range(1001)
    quedan = [
        v for v in valores
        if sum(prob(j, v) for j in range(k + 1)) >= corte  # sacar k o menos
        and sum(prob(j, v) for j in range(k, n + 1)) >= corte  # sacar k o más
    ]
    return quedan[0], quedan[-1]


def pct(parte, total):
    return f"{100 * parte / total:.1f}".replace(".", ",") + " %"


def main(args):
    try:
        k, n, *resto = [int(a) for a in args]
        total = resto[0] if resto else None
        assert len(resto) <= 1 and 0 <= k <= n and n >= 1 and (total is None or n <= total)
    except (ValueError, AssertionError):
        sys.exit("Uso: python3 rango.py ÚTILES SORTEADAS [TOTAL], por ejemplo: python3 rango.py 6 30 300")
    bajo, alto = rango(k, n, total)
    if total:
        print(f"{k} en {n}, sorteadas de {total}: {pct(k, n)} de la muestra")
        print(f"rango del 95 %: de {bajo} a {alto} en las {total}")
        print(f"en porcentaje:  de {pct(bajo, total)} a {pct(alto, total)}")
    else:
        print(f"{k} en {n}: {pct(k, n)}")
        print(f"rango del 95 %: de {pct(bajo, 1000)} a {pct(alto, 1000)}")


if __name__ == "__main__":
    main(sys.argv[1:])
