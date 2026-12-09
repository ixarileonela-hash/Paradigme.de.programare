"""Sarcina 3 - Paradigma functionala: filtrare/agregare si putere recursiva.

Fara bucle for/while, fara variabile globale, fara modificarea listei initiale.
"""

from functools import reduce
from math import isqrt


def este_patrat_perfect(x):
    """Functie pura: True daca sqrt(x) este numar natural."""
    r = isqrt(x)
    return r * r == x


def inversul(x):
    """Functie pura: 1/x."""
    return 1 / x


def aduna(acumulat, x):
    """Functie pura pentru reduce."""
    return acumulat + x


def suma_inverselor_patrate(numere):
    """S(N) = suma 1/x pentru x patrat perfect din lista, doar cu filter/map/reduce."""
    patrate = filter(este_patrat_perfect, numere)
    inverse = map(inversul, patrate)
    return reduce(aduna, inverse, 0.0)


def putere(x, n):
    """x^n recursiv: x^0 = 1, x^n = x * x^(n-1). Fara bucle si fara operatorul **."""
    if n < 0 or n != int(n):
        raise ValueError("n trebuie sa fie numar natural")
    if n == 0:
        return 1
    return x * putere(x, n - 1)


def main():
    N = 100
    numere = tuple(range(1, N + 1))     # imutabil
    print(f"S({N}) = {suma_inverselor_patrate(numere):.10f}")

    # verificare: patratele perfecte pana la 100 sunt 1, 4, 9, ..., 100
    print("Patrate perfecte:", tuple(filter(este_patrat_perfect, numere)))

    print("putere(2, 10) =", putere(2, 10))
    print("putere(5, 0)  =", putere(5, 0))
    print("putere(1.5, 3) =", putere(1.5, 3))


if __name__ == "__main__":
    main()