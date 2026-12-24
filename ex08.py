

def powerset(elements: list[int]) -> list[list[int]]:
    """Retourner tous les sous-ensembles possibles."""

    n = len(elements)
    result = []

    for i in range(1 << n):
        subset = []
        for j, value in enumerate(elements):
            print(f"i:{i},  {i >> (n - 1 - j)}")
            if (i >> (n - 1 - j)) & 1:
                subset.append(value)
        result.append(subset)
    return result


def verifier(elements: list[int], resultat: list[list[int]]) -> None:
    """Vérifie les parties sans imposer d'ordre entre elles ni à l'intérieur."""
    attendu = 1 << len(elements)
    if not isinstance(resultat, list):
        raise ValueError("Le résultat doit être une liste.")
    if len(resultat) != attendu:
        raise ValueError(f"{len(resultat)} parties obtenues, {attendu} attendues.")
    univers = set(elements)
    vues = set()
    for partie in resultat:
        if not isinstance(partie, list) or any(type(x) is not int for x in partie):
            raise ValueError(f"{partie!r} doit être une liste d'entiers.")
        cle = frozenset(partie)
        if len(cle) != len(partie):
            raise ValueError(f"Élément répété dans {partie!r}.")
        if not cle <= univers:
            raise ValueError(f"Élément étranger dans {partie!r}.")
        if cle in vues:
            raise ValueError(f"Partie présente plusieurs fois. {partie!r}")
        vues.add(cle)


def main() -> None:
    # tests = [
    #     [], [0], [-3], [1, 2], [4, 9, 15], [0, -1, 5],
    #     [-2147483648, 2147483647], [7, 2, 9, 3], list(range(5)), list(range(8)),
    # ]
    # reussis = 0
    # for elements in tests:
    #     try:
    #         resultat = powerset(elements.copy())
    #         verifier(elements, resultat)
    #     except NotImplementedError as erreur:
    #         raise SystemExit(str(erreur)) from None
    #     except (ValueError, TypeError, IndexError) as erreur:
    #         print(f"ÉCHEC  {elements}  {erreur}")
    #     else:
    #         reussis += 1
    #         print(f"OK  {elements}  ->  {len(resultat)} partie{'s' if len(resultat) > 1 else ''}")
    # print(f"{reussis}/{len(tests)} tests réussis")
    # if reussis != len(tests):
    #     raise SystemExit(1)
    print(powerset([1, 2, 3]))


if __name__ == "__main__":
    main()
