op ={'!' : lambda x: not x,
     '&' : lambda x, y: x and y,
     '|' : lambda x, y: x or y,
     '^' : lambda x, y: x ^ y,
     '>' : lambda x, y: (not x) or y,
     '=' : lambda x, y: x == y}

def eval_formula(formula: str) -> bool:
    """Évalue une formule booléenne en notation polonaise inversée (RPN)."""
    stack = []
    for c in formula:
        if c == '0': stack.append(False)
        elif c == '1': stack.append(True)
        elif c in op:
            if c == '!':
                if len(stack) < 1:
                    raise ValueError("Nombre d'opérandes insuffisant pour l'opérateur '!'")
                x = stack.pop()
                stack.append(op[c](x))
            else:
                if len(stack) < 2:
                    raise ValueError(f"Nombre d'opérandes insuffisant pour l'opérateur '{c}'")
                y = stack.pop()
                x = stack.pop()
                stack.append(op[c](x, y))
        else:
            raise ValueError(f"Symbol inconnu: '{c}'")
    if len(stack)  != 1 :
        raise ValueError("Formule invalide")
    return stack.pop()

def main() -> None:
    print(f"{'='*10} Tests formule valide {'='*10}")
    tests = [
            ("01&", False),
            ("10&", False),
            ("01|", True),
            ("10|", True),
            ("01^", True),
            ("11>", True),
            ("01>", True),
            ("01=", False),
            ("10=", False),
            ("0!", True),
            ("1!", False),
            ("001&&", False),
            ("011||", True),
            ("010^|", True),
            ("1011||=", True),
            ("001&|", False),
        ]
    for formula, attendu in tests:
        obtenu = eval_formula(formula)
        statut = "✅ OK" if obtenu == attendu else "❌ ÉCHEC"
        print(f"{statut}  eval_formula('{formula}') = {obtenu} (attendu : {attendu})")

    print(f"{'='*10} Test formule invalide {'='*10}")
    invalides = [
        "",
        "!",
        "1&",
        "10",
        "010>!",
        "010=!",
        "1?",
        "10&&"
    ]

    for formula in invalides:
        try:
            eval_formula(formula)
            print(f"❌ {formula!r} acceptée par erreur")

        except ValueError as e:
            print(f"✅ {formula!r} rejetée : {e}")

if __name__ == "__main__":
    main()