"""Sarcina 2 - cod de testare, separat de definitia clasei."""

from numar_complex import NumarComplex


def main():
    z1 = NumarComplex(3, 4)
    z2 = NumarComplex(1, -2)

    print("z1 =", z1)
    print("z2 =", z2)
    print("|z1| =", z1.modul())
    print("conjugat(z1) =", z1.conjugat())
    print("z1 + z2 =", z1.aduna(z2))
    print("z1 * z2 =", z1.inmulteste(z2))
    print("z1 + z2 (operator +) =", z1 + z2)
    print("z1 * z2 (operator *) =", z1 * z2)

    # verificari automate
    assert z1.modul() == 5.0
    assert z1.conjugat() == NumarComplex(3, -4)
    assert z1 + z2 == NumarComplex(4, 2)
    assert z1 * z2 == NumarComplex(11, -2)       # (3*1 - 4*(-2)) + (3*(-2) + 4*1)i
    assert z1 == NumarComplex(3, 4)              # z1 nu a fost modificat
    assert str(NumarComplex(3, -4)) == "3 - 4i"
    print("\nToate testele au trecut.")


if __name__ == "__main__":
    main()