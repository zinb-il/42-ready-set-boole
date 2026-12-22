MASQUE = 0xFFFFFFFF


def adder(a: int, b: int) -> int:
    """Additionne deux entiers u32 avec les opérations autorisées par le sujet."""
    while b != 0:
        retenue = (a & b) << 1
        a = (a ^ b)
        b = retenue & MASQUE
    return a & MASQUE

def main() -> None:
    cas = [
        (0, 0, 0),
        (9, 0, 9),
        (0, 9, 9),
        (5, 2, 7),
        (1, 1, 2),
        (5, 3, 8),
        (7, 1, 8),
        (0x7FFFFFFF, 1, 0x80000000),
        (0xAAAAAAAA, 0x55555555, MASQUE),
        (MASQUE, 0, MASQUE),
    ]
    debordements = [(MASQUE, 1, 0), (MASQUE, MASQUE, 0xFFFFFFFE)]
    echecs = []
    for titre, exemples in (("Cas sans dépassement", cas),
                            ("Convention modulo 2**32", debordements)):
        print(titre)
        for a, b, attendu in exemples:
            try:
                obtenu = adder(a, b)
            except NotImplementedError as erreur:
                raise SystemExit(str(erreur)) from None
            valide = type(obtenu) is int and obtenu == attendu
            print(f"  {'✅ OK' if valide else '❌ ÉCHEC'}  adder({a}, {b})"
                  f" -> {obtenu!r}  (attendu : {attendu})")
            if not valide:
                echecs.append((a, b))
    if echecs:
        raise SystemExit(f"{len(echecs)} échec(s). Reprends le premier cas à la main.")
    print("Tests réussis. Vérifie aussi les opérateurs et la complexité.")


if __name__ == "__main__":
    main()