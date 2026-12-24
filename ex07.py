from ex03 import eval_formula


def sat(formula: str) -> bool:
    """Vérifie si la formule est satisfiable."""
    letters = set()

    for c in formula:
        if 'A' <= c <= 'Z':
            letters.add(c)
        elif c not in "!&|^>=":
            raise ValueError(f"Symbole inconnu : {c}")

    variables = sorted(letters)
    n = len(variables)

    for i in range(1 << n):
        bits = f"{i:0{n}b}"
        valeurs = dict(zip(variables, bits))
        expression = formula.translate(str.maketrans(valeurs))
        if eval_formula(expression):
            return True

    return False

def main() -> None:
    tests = [
        ("AB|", True),
        ("AB&", True),
        ("AA!&", False),
        ("AA^", False),
        ("A", True),
        ("A!", True),
        ("AA!|", True),
        ("AA!=", False),
        ("AB^", True),
        ("ZA>", True),
        ("ABC&&", True),
        ("AB&AB&!&", False),
        ("AB>A&B!&", False),
        ("AA!&B|", True),
        ("AB=AB^&", False),
        ("AB&CD&|", True),
    ]
    reussis = 0
    for formula, attendu in tests:
        try:
            obtenu = sat(formula)
        except NotImplementedError as erreur:
            raise SystemExit(str(erreur)) from None
        if obtenu is attendu:
            reussis += 1
            print(f"OK  {formula}  ->  {obtenu}")
        else:
            print(f"ÉCHEC  {formula}  ->  {obtenu!r}, attendu {attendu}")
    print(f"{reussis}/{len(tests)} tests réussis")
    if reussis != len(tests):
        raise SystemExit(1)
    try:
        resultat = sat("AB")
        print(resultat)

    except ValueError as e:
        print(f"Erreur : {e}")


if __name__ == "__main__":
    main()