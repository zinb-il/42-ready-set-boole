BITS = 16
MAX_COORD = (1 << BITS) - 1
SCALE = 2.0 ** (-2 * BITS)


def map(x: int, y: int) -> float:
    """Associer une valeur unique à un point 2D."""

    if not (0 <= x <= MAX_COORD and 0 <= y <= MAX_COORD):
        raise ValueError(f"Valeurs hors limites : {x}, {y}")
    z = 0
    for i in range(BITS):
        bit_x = (x >> i) & 1
        bit_y = (y >> i) & 1

        z |= (bit_x << (2 * i)) | (bit_y << (2 * i + 1))
    return z * SCALE


def main() -> None:
    for x, y, z in [(0, 0, 0), (1, 0, 1), (0, 1, 2), (5, 3, 27),
                    (0, 32768, 1 << 31), (65535, 65535, 0xFFFFFFFF)]:
        if map(x, y) * (1 << 32) != z:
            raise AssertionError(f"Indice de Morton incorrect pour {(x, y)}")
    for x, y in [(-1, 0), (0, -1), (65536, 0), (0, 65536)]:
        try:
            map(x, y)
        except ValueError:
            continue
        raise AssertionError(f"Coordonnées hors limites acceptées : {(x, y)}")
    print("6 indices et 4 rejets hors limites vérifiés.")
    points = [(x, y) for x in range(16) for y in range(16)]
    points += [
        (65535, 0), (0, 65535), (65535, 65535), (32768, 0), (0, 32768),
        (32767, 32768), (32768, 32767), (0xAAAA, 0x5555), (0x5555, 0xAAAA),
    ]
    vus = {}
    for x, y in points:
        valeur = map(x, y)
        if not isinstance(valeur, float) or not 0.0 <= valeur <= 1.0:
            raise AssertionError(f"Valeur invalide pour {(x, y)} : {valeur!r}")
        if valeur in vus:
            raise AssertionError(f"Collision entre {vus[valeur]} et {(x, y)}")
        if map(x, y) != valeur:
            raise AssertionError(f"Résultat instable pour {(x, y)}")
        vus[valeur] = (x, y)
    print(f"{len(vus)} points vérifiés sans collision.")
    print(map(0, 0) )
    print(map(5, 3))

if __name__ == "__main__":
    main()