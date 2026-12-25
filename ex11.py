from ex10 import map as encode, BITS

def reverse_map(n: float) -> tuple[int, int]:
    """Associer un point 2D à une valeur unique."""
        
    if not (0.0 <= n <= 1.0):
        raise ValueError(f"Valeur hors limites : {n}")
    z = int(n * (1 << 32))
    x = y = 0
    for i in range(BITS):
        bit_x = (z >> (2 * i)) & 1
        bit_y = (z >> (2 * i + 1)) & 1

        x |= bit_x << i
        y |= bit_y << i
    return x, y

def main() -> None:
    points = [(x, y) for x in range(16) for y in range(16)]
    points.extend([(65535, 0), (0, 65535), (65535, 65535),
                   (32768, 0), (0, 32768), (32767, 32768), (32768, 32767),
                   (0xAAAA, 0x5555), (0x5555, 0xAAAA)])
    for point in points:
        valeur = encode(*point)
        try:
            retour = reverse_map(valeur)
        except NotImplementedError as erreur:
            raise SystemExit(str(erreur)) from None
        if retour != point or any(type(c) is not int for c in retour):
            raise AssertionError(f"{point} donne {valeur} puis {retour!r}")
    indices = [0, 1, 2, 27, 0xAAAAAAAA, 0x55555555, 0xFFFFFFFF]
    indices.extend(1 << i for i in range(2 * BITS))
    for z in set(indices):
        n = z * (2.0 ** (-2 * BITS))
        if encode(*reverse_map(n)) != n:
            raise AssertionError(f"Échec pour l'indice {z}")
    print(f"Allers-retours validés pour {len(points)} points et {len(set(indices))} indices.")


if __name__ == "__main__":
    main()