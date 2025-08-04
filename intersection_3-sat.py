import json
import os
from itertools import product

def generate_all_combinations(keys):
    """
    Given a list of 3 variable names (e.g. ['a', 'b', 'c']),
    return all 8 possible binary combinations as dicts.
    """
    result = []
    for values in product([0, 1], repeat=3):
        combo = dict(zip(keys, values))
        result.append(combo)
    return result

def node_or_values(keys, values):
    """
    Given 3 keys and corresponding target values, return
    all combinations where at least one key matches its value.
    """
    all_combos = generate_all_combinations(keys)
    result = []
    for combo in all_combos:
        for i in range(3):
            if combo[keys[i]] == values[i]:
                result.append(combo)
                break
    return result

def compatible_dicts(d1, d2):
    return all(k not in d2 or d1[k] == d2[k] for k in d1)

def merge_dicts(d1, d2):
    merged = dict(d1)
    merged.update(d2)
    return merged

def intersect_partial_sets(set1, set2):
    result = []
    for d1 in set1:
        for d2 in set2:
            if compatible_dicts(d1, d2):
                result.append(merge_dicts(d1, d2))
    return result

LIMIT_SOLUTIONS = 100  # Default maximum number of satisfying assignments to return
def main():
    test_folder = "tests"
    test_files = [f for f in os.listdir(test_folder) if f.endswith(".json")]

    for test_file in test_files:
        print(f"\n=== Running test: {test_file} ===")
        path = os.path.join(test_folder, test_file)

        with open(path, "r") as f:
            node_data = json.load(f)

        nodes = []
        for clause in node_data:
            keys = clause["keys"]
            values = clause["values"]
            nodes.append(node_or_values(keys, values))

        result = nodes[0]
        for i in range(1, len(nodes)):
            result = intersect_partial_sets(result, nodes[i])
            if not result:
                print(f"Early UNSAT at node {i+1}")
                break

        if result:
            print(f"SAT — {len(result)} satisfying assignments found.")
            if len(result) > LIMIT_SOLUTIONS:
                print(f"Displaying first {LIMIT_SOLUTIONS} results only (truncated):")
                result = result[:LIMIT_SOLUTIONS]
            else:
                print("Displaying all satisfying assignments:")
            for r in result:
                print(r)
        else:
            print("UNSAT — no compatible assignment satisfies all clauses.")

if __name__ == "__main__":
    main()
