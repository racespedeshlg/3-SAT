# Static array of all 8 possible combinations for (X, Y, Z)
ALL_TUPLES = [
    {"X": 0, "Y": 0, "Z": 0},
    {"X": 0, "Y": 0, "Z": 1},
    {"X": 0, "Y": 1, "Z": 0},
    {"X": 0, "Y": 1, "Z": 1},
    {"X": 1, "Y": 0, "Z": 0},
    {"X": 1, "Y": 0, "Z": 1},
    {"X": 1, "Y": 1, "Z": 0},
    {"X": 1, "Y": 1, "Z": 1},
]

def node_or_values(x, y, z):
    """
    Receives x, y, z (each 0 or 1).
    Returns all static tuples from ALL_TUPLES where at least one value
    in the tuple matches x, y, or z respectively.

    That is: include the tuple if (t["X"] == x) or (t["Y"] == y) or (t["Z"] == z).
    """
    x, y, z = int(x), int(y), int(z)
    result = []
    for t in ALL_TUPLES:
        if t["X"] == x or t["Y"] == y or t["Z"] == z:
            result.append(t)
    return result

def intersect_all_tuples(*sets):
    """
    Receives any number of lists of dictionaries with keys 'X', 'Y', 'Z'.
    Returns a list of tuples that are present in all sets (intersection).
    Each result is a dict with 'X', 'Y', 'Z'.
    """
    if not sets:
        return []

    # Start with the first set
    common = {(t["X"], t["Y"], t["Z"]) for t in sets[0]}

    # Intersect with each subsequent set
    for s in sets[1:]:
        current = {(t["X"], t["Y"], t["Z"]) for t in s}
        common &= current
        if not common:
            break  # Early exit if nothing in common

    # Convert back to list of dicts
    return [{"X": x, "Y": y, "Z": z} for (x, y, z) in common]

def main():
    a = node_or_values(1, 0, 0)
    b = node_or_values(1, 1, 0)
    c = node_or_values(1, 0, 1)

    result = intersect_all_tuples(a, b, c)

    print("Common tuples in all sets:")
    for t in result:
        print(t)

if __name__ == "__main__":
    main()
