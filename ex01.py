from ex00 import adder

MASQUE = 0xFFFFFFFF


def multiplier(a: int, b: int) -> int:
    """Multiplier deux entiers u32 avec les opérations autorisées par le sujet."""
    r = 0
    for i in range(32):
        m = (b >> i) & 1
        if m == 0:
            continue
        r = adder(r, (a << i) & MASQUE)
    return r & MASQUE

def main() -> None:
    tests = [
        (0, 0, 0),
        (5, 0, 0),
        (0, 5, 0),
        (7, 1, 7),
        (1, 7, 7),
        (5, 3, 15),
        (3, 5, 15),
        (6, 3, 18),
        (9, 8, 72),
        (12, 12, 144),
        (0x80000000, 2, 0),
        (0xFFFFFFFF, 2, 0xFFFFFFFE),
    ]

    for a, b, attendu in tests:
        obtenu = multiplier(a, b)
        statut = "  ✅ OK" if obtenu == attendu else "  ❌ ÉCHEC"

        print(f"{statut}  {a} × {b} = {obtenu} "
              f"(attendu : {attendu})")


if __name__ == "__main__":
    main()