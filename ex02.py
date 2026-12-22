def gray_code(n: int) -> int:
    return n ^ (n >> 1)

def main() -> None:
    tests = [
        (0, 0),
        (1, 1),
        (2, 3),
        (3, 2),
        (4, 6),
        (5, 7),
        (6, 5),
        (7, 4),
        (8, 12),
        (9, 13),
        (10, 15),
        (11, 14),
        (12, 10),
        (13, 11),
        (14, 9),
        (15, 8),
    ]

    for n, attendu in tests:
        obtenu = gray_code(n)
        statut = "✅ OK" if obtenu == attendu else "❌ ÉCHEC"

        print(f"{statut}  gray_code({n}) = {obtenu} "
              f"(attendu : {attendu})")

if __name__ == "__main__":
    main()