from contextlib import redirect_stdout
from io import StringIO

from ex03 import eval_formula

def print_line(lst)-> None:
    """Affiche une ligne de la table de vérité."""
    print("|" + "|".join(lst) + "|")

def print_truth_table(formula: str) -> None:
    """Affiche la table de vérité d'une formule booléenne en notation polonaise inversée (RPN)."""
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
        try:
            forml = str(int(eval_formula(expression)))
        except ValueError as e:
            print(f"Erreur : {e}")
            return
        if i == 0 :
            line = [" " + e + " " for e in variables] + [" = "]
            print_line(line)
            print_line(["---"] * (len(line)))
        line = [" " + s + " " for s in bits] + [" " + forml + " "]
        print_line(line)

def main() -> None:
    # Ces tests comparent l'affichage exact, y compris espaces et fins de ligne.
    tests = [
        ("A!", """| A | = |
|---|---|
| 0 | 1 |
| 1 | 0 |
"""),
        ("AA^", """| A | = |
|---|---|
| 0 | 0 |
| 1 | 0 |
"""),
        ("AB>", """| A | B | = |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |
"""),
        ("ZA>", """| A | Z | = |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |
"""),
        ("AB&C|", """| A | B | C | = |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |
"""),
    ]
    echecs = 0
    for formule, attendu in tests:
        sortie = StringIO()
        try:
            with redirect_stdout(sortie):
                print_truth_table(formule)
        except ValueError as erreur:
            print(f"❌ ÉCHEC  {formule!r} rejetée à tort. {erreur}")
            echecs += 1
            continue
        obtenu = sortie.getvalue()
        if obtenu == attendu:
            print(f"✅ OK  {formule}")
            print(obtenu)
        else:
            echecs += 1
            print(f"❌ ÉCHEC  {formule}\nAttendu\n{attendu}Obtenu\n{obtenu}")
            if obtenu.strip() == attendu.strip():
                print("Vérifie les espaces et la dernière fin de ligne.")
    print(f"{len(tests) - echecs}/{len(tests)} tests réussis")
    if echecs:
        raise SystemExit(1)


if __name__ == "__main__":
    main()