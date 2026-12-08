"""Sarcina 1 - Paradigma procedurala: integrare numerica (regula compusa a trapezelor).

Aproximeaza integrala definita a functiei f(x) = x^2 + 1 pe [a, b].
Programul este strict procedural: fara clase, fara variabile globale.
"""


def f(x):
    """Functia de integrat: f(x) = x^2 + 1."""
    return x ** 2 + 1


def citeste_numar(mesaj, tip):
    """Citeste de la tastatura un numar de tipul dat (float sau int), repetand pana e valid."""
    while True:
        try:
            return tip(input(mesaj))
        except ValueError:
            print("Valoare invalida. Introduceti un numar.")


def citeste_date():
    """Citeste a, b, n si valideaza conditiile a < b si n > 0."""
    while True:
        a = citeste_numar("Capatul stang a: ", float)
        b = citeste_numar("Capatul drept b: ", float)
        if a < b:
            break
        print("Eroare: trebuie ca a < b. Reintroduceti intervalul.")
    while True:
        n = citeste_numar("Numarul de subintervale n (intreg > 0): ", int)
        if n > 0:
            break
        print("Eroare: trebuie ca n > 0. Reintroduceti n.")
    return a, b, n


def integrala_trapeze(a, b, n):
    """Regula compusa a trapezelor: I = h/2 * [f(x0) + 2*sum f(xi) + f(xn)]."""
    h = (b - a) / n
    suma_interioara = 0.0
    for i in range(1, n):
        suma_interioara += f(a + i * h)
    return h / 2 * (f(a) + 2 * suma_interioara + f(b))


def valoare_exacta(a, b):
    """Primitiva lui f este x^3/3 + x, deci integrala exacta = F(b) - F(a)."""
    return (b ** 3 - a ** 3) / 3 + (b - a)


def afiseaza_rezultat(a, b, n, aproximare, exact):
    """Afiseaza aproximarea pentru un n dat si eroarea fata de valoarea exacta."""
    print(f"n = {n:>6} | I_T = {aproximare:.10f} | eroare = {abs(aproximare - exact):.3e}")


def main():
    a, b, n_utilizator = citeste_date()
    exact = valoare_exacta(a, b)
    valori_n = [10, 100, 1000]
    if n_utilizator not in valori_n:
        valori_n.append(n_utilizator)

    print(f"\nIntegrala lui f(x) = x^2 + 1 pe [{a}, {b}]")
    print(f"Valoare exacta: {exact:.10f}\n")
    for n in valori_n:
        afiseaza_rezultat(a, b, n, integrala_trapeze(a, b, n), exact)


if __name__ == "__main__":
    main()