"""Sarcina 2 - Paradigma OOP: clasa NumarComplex (definitia clasei)."""

import math


class NumarComplex:
    """Modeleaza un numar complex z = a + bi. Obiectele nu sunt modificate de operatii."""

    def __init__(self, a=0.0, b=0.0):
        self.__a = float(a)   # partea reala (atribut privat)
        self.__b = float(b)   # partea imaginara (atribut privat)

    # --- acces controlat la atribute ---
    @property
    def real(self):
        return self.__a

    @property
    def imag(self):
        return self.__b

    # --- metode matematice ---
    def modul(self):
        """|z| = sqrt(a^2 + b^2)."""
        return math.sqrt(self.__a ** 2 + self.__b ** 2)

    def conjugat(self):
        """Returneaza un obiect nou: a - bi."""
        return NumarComplex(self.__a, -self.__b)

    def aduna(self, alt):
        """(a+bi) + (c+di) = (a+c) + (b+d)i."""
        return NumarComplex(self.__a + alt.real, self.__b + alt.imag)

    def inmulteste(self, alt):
        """(a+bi)(c+di) = (ac-bd) + (ad+bc)i."""
        return NumarComplex(
            self.__a * alt.real - self.__b * alt.imag,
            self.__a * alt.imag + self.__b * alt.real,
        )

    # --- supraincarcarea operatorilor (optional) ---
    def __add__(self, alt):
        return self.aduna(alt)

    def __mul__(self, alt):
        return self.inmulteste(alt)

    def __eq__(self, alt):
        return isinstance(alt, NumarComplex) and self.__a == alt.real and self.__b == alt.imag

    def __hash__(self):
        return hash((self.__a, self.__b))

    # --- reprezentare ---
    @staticmethod
    def _fmt(x):
        return str(int(x)) if x == int(x) else str(x)

    def __str__(self):
        semn = "+" if self.__b >= 0 else "-"
        return f"{self._fmt(self.__a)} {semn} {self._fmt(abs(self.__b))}i"

    def __repr__(self):
        return f"NumarComplex({self.__a}, {self.__b})"