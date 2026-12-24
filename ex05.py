from ex03 import eval_formula


def parse_formula(formula: str) -> str | tuple:
    """Construire un arbre à partir de la formule RPN."""

    stack = []
    for c in formula:
        if 'A' <= c <= 'Z':
            stack.append(c)
        elif c == '!':
            if not stack:
                raise ValueError("Formule invalide")
            child = stack.pop()
            stack.append(('!', child))
        elif c in '&|^>=':
            if len(stack) < 2:
                raise ValueError("Formule invalide")
            right = stack.pop()
            left = stack.pop()
            stack.append((c, left, right))
        else:
            raise ValueError(f"Symbole invalide : {c}")

    if len(stack) != 1:
        raise ValueError("Formule invalide")

    return stack.pop()


def to_nnf(tree, negated=False):
    """Transformer récursivement l'arbre en NNF."""

    if isinstance(tree, str):
        return ('!', tree) if negated else tree

    op = tree[0]
    if op == '!':
        return to_nnf(tree[1], not negated)

    left = tree[1]
    right = tree[2]

    if op in ('&', '|'):
        if negated:
            op = '|' if op == '&' else '&'
        return (op, to_nnf(left, negated), to_nnf(right, negated))
    if op == '>':
        expr = ('|', ('!', left), right)
    elif op == '=':
        expr = ('|', ('&', left, right), ('&', ('!', left), ('!', right)))
    elif op == '^':
        expr = ('|',('&', left, ('!', right)),('&', ('!', left), right))
    else:
        raise ValueError(f"Opérateur inconnu : {op}")
    return to_nnf(expr, negated)


def to_rpn(tree) -> str:
    """Convertir l'arbre en notation RPN."""
    if isinstance(tree, str):
        return tree
    op = tree[0]
    if op == '!':
        return to_rpn(tree[1]) + '!'
    elif op in ('&', '|'):
        return to_rpn(tree[1]) + to_rpn(tree[2]) + op
    else:
        raise ValueError(f"Opérateur inconnu : {op}")


def negation_normal_form(formula: str) -> str:
    tree = parse_formula(formula)
    nnf = to_nnf(tree)
    return to_rpn(nnf)


def verifier(entree: str, sortie: str) -> None:
    """Contrôle la forme et compare les valeurs pour toutes les affectations."""
    if not isinstance(sortie, str) or not sortie:
        raise ValueError("La sortie doit être une chaîne non vide.")

    lettres = {c for c in entree if "A" <= c <= "Z"}
    for i, c in enumerate(sortie):
        if c not in lettres and c not in "!&|":
            raise ValueError(f"Symbole inattendu {c!r} à la position {i}")
        if c == "!" and (i == 0 or sortie[i - 1] not in lettres):
            raise ValueError(f"La négation à la position {i} doit suivre une lettre.")

    variables = sorted(lettres)
    n = len(variables)
    for i in range(1 << n):
        valeurs = dict(zip(variables, f"{i:0{n}b}"))
        table = str.maketrans(valeurs)
        avant = eval_formula(entree.translate(table))
        apres = eval_formula(sortie.translate(table))
        if avant != apres:
            raise ValueError(f"Pour {valeurs}, la valeur passe de {avant} à {apres}.")

def main() -> None:
    tests = [
        "A", "A!", "A!!", "A!!!", "AB&!", "AB|!", "AB|C&!",
        "AB>", "AB>!", "AB=", "AB^", "AB^!", "AA^", "AB>C=!"]
    echecs = 0
    for entree in tests:
        try:
            sortie = negation_normal_form(entree)
            verifier(entree, sortie)
        except NotImplementedError as erreur:
            raise SystemExit(str(erreur)) from None
        except (ValueError, TypeError, IndexError, KeyError) as erreur:
            print(f"ÉCHEC  {entree!r}  {erreur}")
            echecs += 1
        else:
            print(f"OK  {entree}  ->  {sortie}")
    print(f"{len(tests) - echecs}/{len(tests)} tests réussis")
    print("Mon test")
    print(negation_normal_form("ABCD&|&"))
    if echecs:
        raise SystemExit(1)

if __name__ == "__main__":
    main()