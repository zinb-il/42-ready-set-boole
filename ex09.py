def eval_set(formula: str,sets: list[list[int]]) -> list[int]:
    """Évalue une formule RPN sur des ensembles."""

    variables = {c for c in formula if 'A' <= c <= 'Z'}
    if len(variables) != len(sets):
        raise ValueError("Nombre d'ensembles incorrect")

    env = {chr(ord('A') + i): set(s) for i, s in enumerate(sets)}
    U = set().union(*env.values())

    op = {
        '&': lambda x, y: x & y,
        '|': lambda x, y: x | y,
        '^': lambda x, y: x ^ y,
        '>': lambda x, y: (U - x) | y,
        '=': lambda x, y: U - (x ^ y)
    }

    stack = []
    for c in formula:
        if 'A' <= c <= 'Z':
            if c not in env:
                raise ValueError(f"Pas de valeur pour {c}")
            stack.append(env[c])
        elif c == '!':
            if not stack:
                raise ValueError("Formule invalide")
            x = stack.pop()
            stack.append(U - x)
        elif c in op:
            if len(stack) < 2:
                raise ValueError("Formule invalide")
            y = stack.pop()
            x = stack.pop()
            stack.append(op[c](x, y))
        else:
            raise ValueError(f"Symbole inconnu : {c}")
    if len(stack) != 1:
        raise ValueError("Formule invalide")

    return list(stack.pop())

def main() -> None:
    tests = [
        ("A", [[3, -1, 0]], {3, -1, 0}),
        ("A!", [[0, 1, 2]], set()),
        ("A!!", [[-2, 4]], {-2, 4}),
        ("AA^", [[1, 2]], set()),
        ("AB&", [[0, 1, 2], [0, 3, 4]], {0}),
        ("AB|", [[0, 1, 2], [3, 4, 5]], {0, 1, 2, 3, 4, 5}),
        ("AB^", [[1, 2], [2, 3]], {1, 3}),
        ("AB>", [[1, 2], [2, 3]], {2, 3}),
        ("BA>", [[1, 2], [2, 3]], {1, 2}),
        ("AB=", [[1, 2], [2, 3]], {2}),
        ("AB&!", [[1, 2], [2, 3]], {1, 3}),
        ("AB|!", [[], []], set()),
        ("AB!&", [[-2, 0, 4], [0]], {-2, 4}),
        ("AB&C|", [[1, 2], [2, 3], [0, 1]], {0, 1, 2}),
        # 4 appartient à U mais ni à A ni à B.
        ("AB=C&", [[1, 2], [2, 3], [2, 4]], {2, 4}),
        ("AB>C&", [[1, 2], [2, 3], [1, 3, 4]], {3, 4}),
        # Deux essais de robustesse pour les listes avec répétitions.
        ("A", [[1, 1, 2]], {1, 2}),
        ("AB&", [[1, 1], [1]], {1}),
    ]
    reussis = 0
    for formula, sets, attendu in tests:
        try:
            obtenu = eval_set(formula, sets)
        except NotImplementedError as erreur:
            raise SystemExit(str(erreur)) from None
        except (ValueError, TypeError, IndexError, KeyError) as erreur:
            print(f"ÉCHEC  {formula!r}  {erreur}")
            continue
        if (isinstance(obtenu, list)
                and all(type(x) is int for x in obtenu)
                and len(obtenu) == len(attendu)
                and set(obtenu) == attendu):
            print(f"OK  {formula}  ->  {obtenu} attendu {list(attendu)}")
            reussis += 1
        else:
            print(f"ÉCHEC  {formula!r} avec {sets}, obtenu {obtenu!r}, attendu {sorted(attendu)}")
    print(f"{reussis}/{len(tests)} tests réussis")
    if reussis != len(tests):
        raise SystemExit(1)


if __name__ == "__main__":
    main()