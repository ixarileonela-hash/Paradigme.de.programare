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
