from math import sqrt
from pathlib import Path
import re
import itertools

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = True
# ---------------------------

DOSSIER = Path(__file__).parent

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def init_positions(input: list[str]) -> dict[str]:
    positions = {}
    for line in input:
        key, value = line.split(" is ")
        positions[key] = value
        if "at" in value:
            tmp = value[3:].split(",")
            positions[key] = (int(tmp[0]), int(tmp[1]))
    return positions

def get_dependencies(value: str):
    if "between" in value: return value[8:].split(" and ")
    if "next" in value: return value[5:].split(",")
    return [value.split("from ")[1]]

def apply(positions, node):
    v = positions[node]
    if "between" in v:
        A, B = get_dependencies(v)
        ax, ay = positions[A]
        bx, by = positions[B]
        positions[node] = ((ax + bx) // 2, (ay + by) // 2)
    elif "from" in v:
        tmp, A = v.split(" from ")
        x, y = tmp.split(",")
        ax, ay = positions[A]
        positions[node] = (ax + int(x), ay + int(y))
    elif "next" in v:
        A, B = get_dependencies(v)
        ax, ay = positions[A]
        bx, by = positions[B]
        positions[node] = (bx + (bx - ax), by + (by - ay))

def revert_equation(positions, node, caller):
    instructions = [
        (k, v) for k, v in positions.items()
        if k not in caller and isinstance(v, str) and node in get_dependencies(v)
    ]
    if not instructions:
        print("============================== no instructions")
    k, v = instructions[0]
    if "between" in v:
        other = next(n for n in get_dependencies(v) if n != node)
        positions[node] = f"next {other},{k}"
    else:
        coords, _ = v.split(" from ")
        positions[node] = coords.translate(str.maketrans("+-", "-+")) + " from " + k
    positions.pop(k)
    return k

def find(positions: dict[str], node: str, caller: list[str]):
    if node not in positions.keys():
        reverted = revert_equation(positions, node, caller)
        find(positions, reverted, caller[::]+[node])
    if isinstance(positions[node], tuple):
        return
    necessary_nodes = get_dependencies(positions[node])
    for node_to_find in necessary_nodes:
        if node_to_find not in caller:
            find(positions, node_to_find, caller[::]+[node])
    apply(positions, node)

def first_part(input: list[str]) -> int:
    positions = init_positions(input)
    find(positions, "SHOVEL", [])
    return positions["SHOVEL"]

def second_part(input: list[str]) -> int:
    positions = init_positions(input)
    find(positions, "X", [])
    return positions["X"]

def run_tests(solve, part: int) -> bool:
    fichiers = sorted(
        (DOSSIER / "tests" / f"part{part}").glob("test*.txt"),
        key=lambda p: int("".join(c for c in p.stem if c.isdigit()) or 0),
    )
    if not fichiers:
        print(f"Aucun test trouvé dans tests/part{part}/")
        return True

    tout_ok = True
    for fichier in fichiers:
        attendu, *lignes = fichier.read_text().splitlines()
        attendu = attendu.strip()
        obtenu = str(solve(lignes))

        if obtenu != attendu:
            tout_ok = False
            print(f"\n[ÉCHEC] {fichier.name}")
            print("Input    :")
            print("\n".join(lignes))
            print(f"Attendu  : {attendu}")
            print(f"Obtenu   : {obtenu}")
            break

    if tout_ok:
        print(f"Tous les tests passent ({len(fichiers)}/{len(fichiers)})")
    return tout_ok

def main():
    if RUN_TESTS and not run_tests(first_part, 1):
        return

    lignes = (DOSSIER / "input.txt").read_text().splitlines()
    print(f"Résultat partie 1 : {first_part(lignes)}")

    if RUN_TESTS and not run_tests(second_part, 2):
        return
    
    lignes = (DOSSIER / "input.txt").read_text().splitlines()
    print(f"Résultat partie 2 : {second_part(lignes)}")

if __name__ == "__main__":
    main()
