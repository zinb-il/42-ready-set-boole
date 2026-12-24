
from ex05 import to_nnf, parse_formula, verifier


def to_clauses(tree) -> list[list[str]]:
    """Convertir l'arbre en une liste de clauses (listes de littéraux)."""

    if isinstance(tree, str):
        return [[tree]]
    op = tree[0]
    if op == '!':
        return [[tree[1] + '!']]
    left = to_clauses(tree[1])
    right =  to_clauses(tree[2])
    if op == '|':
        return [l + r for l in left for r in right]
    if op == '&':
        return left + right


def clauses_to_rpn(clauses: list[list[str]]) -> str:
    """Convertir les clauses en notation RPN."""

    result = []
    for clause in clauses:
        literals = "".join(clause)
        operators = "|" * (len(clause) - 1)
        result.append(literals + operators)

    return "".join(result) + "&" * (len(clauses) - 1)

def conjunctive_normal_form(formula: str) -> str:
    tree = to_nnf(parse_formula(formula))
    return clauses_to_rpn(to_clauses(tree))


def verifier_cnf(entree: str, sortie: str) -> None:
    """Vérifie la NNF, l'équivalence et la contrainte supplémentaire du sujet."""
    verifier(entree, sortie)
    if "&" in sortie.rstrip("&"):
        raise ValueError("Tous les & doivent être regroupés à la fin.")


def tester_clauses() -> None:
    # Ces tests suivent l'ordre gauche-droite de la méthode proposée.
    # Le test final accepte tout ordre de clauses logiquement équivalent.
    cas = [
        ("A", [["A"]]),
        ("A!", [["A!"]]),
        ("AB&", [["A"], ["B"]]),
        ("AB|", [["A", "B"]]),
        ("AB>", [["A!", "B"]]),
        ("AB&!", [["A!", "B!"]]),
        ("ABC&|", [["A", "B"], ["A", "C"]]),
        ("ABCD&|&", [["A"], ["B", "C"], ["B", "D"]]),
        ("AB&CD&|", [["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"]]),
    ]
    for formule, attendu in cas:
        obtenu = to_clauses(to_nnf(parse_formula(formule)))
        if obtenu != attendu:
            raise AssertionError(f"{formule!r} donne {obtenu!r}, attendu {attendu!r}")
        print(f"OK  {formule}  ->  {obtenu}")
    print(f"{len(cas)} tests de clauses réussis.")


def main() -> None:
    tests = [
        "A", "A!", "A!!", "AB&!", "AB|!", "AB|C&", "AB|C|D|", "AB&C&D&",
        "AB&!C!|", "AB|!C!&", "ABCD&|&", "AB&CD&|", "AB>", "AB=", "AB^", "AB>C=!",
    ]
    tester_clauses()
    for entree in tests:
        sortie = conjunctive_normal_form(entree)
        verifier_cnf(entree, sortie)
        print(f"OK  {entree}  ->  {sortie}")
    print(f"{len(tests)} tests de CNF réussis.")

if __name__ == "__main__":
    main()