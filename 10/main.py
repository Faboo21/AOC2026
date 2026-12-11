from pathlib import Path
import sys

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = True
# ---------------------------

DOSSIER = Path(__file__).parent

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def get_regions(grid: list[str]) -> list[list[list[str]]]:
    grid = [list(ligne) for ligne in grid]
    regions, current = [], []
    for ligne in grid:
        if len(ligne) == 0:
            if current:
                regions.append(current)
                current = []
        else:
            current.append(list(ligne))
    if current:
        regions.append(current)
    return regions

def transpose(grid):
    return [list(col) for col in zip(*grid)]

def get_shelters(grid: list[list[str]]) -> list[list[list[str]]]: #IA
    cols = transpose(grid)
    seps = [i for i, col in enumerate(cols) if all(c == "#" for c in col)]
    shelters = []
    for a, b in zip(seps, seps[1:]):
        shelters.append(transpose(cols[a:b + 1]))
    return shelters

def get_robot_pos(shelter: list[list[str]]) -> tuple[int,int]:
    for i, line in enumerate(shelter):
        for j, tile in enumerate(line):
            if tile == "@":
                return i,j

def get_possible_moves(shelter: list[list[str]]) -> list[str]:
    res = []
    robot_pos = get_robot_pos(shelter)
    if shelter[robot_pos[0]-1][robot_pos[1]] in ".S":
        res.append("U")
    if shelter[robot_pos[0]+1][robot_pos[1]] in ".S":
        res.append("D")
    if shelter[robot_pos[0]][robot_pos[1]+1] in ".S":
        res.append("R")
    if shelter[robot_pos[0]][robot_pos[1]-1] in ".S":
        res.append("L")
    return res

def apply_move(shelter: list[list[str]], move: str) -> bool:
    translations = {"D" : [1,0], "U" : [-1,0], "R" : [0,1], "L" : [0,-1]}
    pos_robot = get_robot_pos(shelter)
    if shelter[pos_robot[0] + translations[move][0]][pos_robot[1] + translations[move][1]] == "S": return True
    shelter[pos_robot[0]][pos_robot[1]] = "."
    shelter[pos_robot[0] + translations[move][0]][pos_robot[1] + translations[move][1]] = "@"

def resolve_shelter(shelter: list[list[str]]) -> int:
    return explore(shelter, None)

def opposite_move(move: str):
    if move == "D": return "U"
    if move == "U": return "D"
    if move == "R": return "L"
    if move == "L": return "R"

def explore(shelter: list[list[str]], src: str) -> bool:
    possible_moves = get_possible_moves(shelter)
    if src: possible_moves.remove(src)
    if len(possible_moves) == 0:
        return None
    best = float("inf")
    for new_move in possible_moves:
        if apply_move(shelter, new_move): return 1
        res = explore(shelter, opposite_move(new_move))
        apply_move(shelter, opposite_move(new_move))
        if res is not None and res < best:
            best = res
    return (best + 1 if best != float("inf") else None)

def first_part(grid: list[str]) -> int:
    regions = get_regions(grid)
    tot = 1
    for region in regions:
        res = 0
        shelters = get_shelters(region)
        for shelter in shelters:
            res += resolve_shelter(shelter)
        tot *= res
    return tot

def second_part(grid: list[str]) -> int:
    return 0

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
    sys.setrecursionlimit(100000)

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




