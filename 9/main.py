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

#P1

def get_forced_F(grid: list[list[str]]) -> list[tuple[int,int]]:
    res = []
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == "." :
                if grid[i-1][j] in "#-LJ" and grid[i][j-1] in "#|7J":
                    res.append((i,j))
                if grid[i+1][j] in "L|J" and grid[i][j+1] in "-7J":
                    res.append((i,j))

    return res

def get_forced_7(grid: list[list[str]]) -> list[tuple[int,int]]:
    res = []
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == "." :
                if grid[i-1][j] in "#-LJ" and grid[i][j+1] in "#|FL":
                    res.append((i,j))
                if grid[i+1][j] in "LJ|" and grid[i][j-1] in "-FL":
                    res.append((i,j))
    return res

def get_forced_L(grid: list[list[str]]) -> list[tuple[int,int]]:
    res = []
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == "." :
                if grid[i+1][j] in "#-7F" and grid[i][j-1] in "#|7J":
                    res.append((i,j))
                if grid[i-1][j] in "F|7" and grid[i][j+1] in "J-7":
                    res.append((i,j))
    return res

def get_forced_J(grid: list[list[str]]) -> list[tuple[int,int]]:
    res = []
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == "." :
                if grid[i+1][j] in "#-7F" and grid[i][j+1] in "#|FL":
                    res.append((i,j))
                if grid[i-1][j] in "F|7" and grid[i][j-1] in "F-L":
                    res.append((i,j))
    return res

def get_forced_H(grid: list[list[str]]) -> list[tuple[int,int]]:
    res = []
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == "." :
                if grid[i][j-1] in "-LF" and grid[i][j+1] in "-J7":
                    res.append((i,j))
                if grid[i-1][j] in "#-JL" and grid[i+1][j] in "#-F7":
                    res.append((i,j))
    return res

def get_forced_V(grid: list[list[str]]) -> list[tuple[int,int]]:
    res = []
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == "." :
                if grid[i-1][j] in "|7F" and grid[i+1][j] in "|LJ":
                    res.append((i,j))
                if grid[i][j-1] in "#|7J" and grid[i][j+1] in "#|LF":
                    res.append((i,j))
    return res

def apply_updates(grid: list[list[str]], updates: dict[str, list[tuple[int,int]]]):
    for k,v in updates.items():
        for action in v:
            grid[action[0]][action[1]] = k

def apply_forced_moves(grid):
    updates = {}
    updates["F"] = get_forced_F(grid)
    updates["7"] = get_forced_7(grid)
    updates["L"] = get_forced_L(grid)
    updates["J"] = get_forced_J(grid)
    updates["-"] = get_forced_H(grid)
    updates["|"] = get_forced_V(grid)
    if not any(updates.values()): return False
    apply_updates(grid, updates)
    return True

def first_part(grid: list[str]) -> int:
    grid = [list(ligne) for ligne in grid]
    extend_grid(grid)
    while apply_forced_moves(grid):pass
    reduce_grid(grid)
    print_grid(grid)
    return get_printing_time(grid)

def extend_grid(grid: list[list[str]]):
    for line in grid:
        line.insert(0, '#')
        line.append('#')
    largeur = len(grid[0])
    grid.insert(0, ["#"] * largeur)
    grid.append(["#"] * largeur)

def reduce_grid(grid: list[list[str]]):
    grid.pop(0)
    grid.pop()
    for line in grid:
        line.pop()
        line.pop(0)

def print_grid(grid: list[list[str]]):
    for line in grid:
        print("".join(line))
    print()

#IA
CONN = {"F": "RD", "7": "LD", "L": "UR", "J": "UL", "-": "LR", "|": "UD"}
DIRS = {"U": (-1, 0, "D"), "D": (1, 0, "U"), "L": (0, -1, "R"), "R": (0, 1, "L")}

def liens(grid, i, j):
    """Voisins reliés réciproquement à (i, j)."""
    res = []
    for d in CONN.get(grid[i][j], ""):
        di, dj, opp = DIRS[d]
        a, b = i + di, j + dj
        if 0 <= a < len(grid) and 0 <= b < len(grid[a]):
            if opp in CONN.get(grid[a][b], ""):
                res.append((a, b))
    return res

def has_loop(grid: list[list[str]]) -> bool:
    """True si la grille est invalide : 2 boucles ou plus,
    ou une boucle fermée alors qu'il reste d'autres cases (. ou tuyaux hors boucle)."""
    vu = set()
    nb_boucles = 0
    cases_en_boucle = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] not in CONN or (i, j) in vu:
                continue
            # parcours de la composante connexe
            pile, comp = [(i, j)], {(i, j)}
            while pile:
                c = pile.pop()
                for v in liens(grid, *c):
                    if v not in comp:
                        comp.add(v)
                        pile.append(v)
            vu |= comp
            # boucle fermée : chaque case a ses 2 connexions satisfaites
            if all(len(liens(grid, *c)) == 2 for c in comp):
                nb_boucles += 1
                cases_en_boucle += len(comp)

    if nb_boucles >= 2:
        return True
    if nb_boucles == 1:
        non_obstacles = sum(c != "#" for ligne in grid for c in ligne)
        return cases_en_boucle != non_obstacles
    return False
#fin IA

def try_piece(grid, i, j, piece):
    copy_grid = [line.copy() for line in grid]
    copy_grid[i][j] = piece
    if not upgrade_grid(copy_grid):
        return None
    if has_loop(copy_grid):
        return None
    return copy_grid

def upgrade_grid(grid):
    
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == ".":
                possible = possible_pieces(grid, i, j)
                if not possible:
                    return False
                if len(possible) == 1:
                    grid[i][j] = possible[0]
                    return upgrade_grid(grid)
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[i]) - 1):
            if grid[i][j] == ".":
                for piece in possible_pieces(grid, i, j):
                    resultat = try_piece(grid, i, j, piece)
                    if resultat is not None:
                        grid[:] = resultat
                        return True
                return False
    return True

def get_printing_time(grid: list[list[str]]):
    total_time = 0
    proccess_time = {"F": 5, "7": 7, "L": 11, "J": 13, "-": 3, "|": 2}
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in proccess_time:
                total_time += proccess_time[grid[i][j]] * (1 + (i * 1) + (j * 1000))
    return total_time

def possible_pieces(grid: list[list[str]], i: int, j: int) -> list[str]:
    dessus, dessous, droite, gauche = grid[i-1][j], grid[i+1][j], grid[i][j+1], grid[i][j-1]
    possible = {"F", "7", "L", "J", "-", "|"}
    if dessus in "LJ-#":
        possible.discard("|")
        possible.discard("J")
        possible.discard("L")
    if dessous in "F7-#":
        possible.discard("|")
        possible.discard("F")
        possible.discard("7")
    if droite in "LF|#":
        possible.discard("-")
        possible.discard("F")
        possible.discard("L")
    if gauche in "J7|#":
        possible.discard("-")
        possible.discard("7")
        possible.discard("J")
    if dessus in "F7|":
        possible.discard("-")
        possible.discard("F")
        possible.discard("7")
    if dessous in "JL|":
        possible.discard("-")
        possible.discard("J")
        possible.discard("L")
    if droite in "7J-":
        possible.discard("|")
        possible.discard("7")
        possible.discard("J")
    if gauche in "FL-":
        possible.discard("|")
        possible.discard("F")
        possible.discard("L")
    return list(possible)

def second_part(grid: list[str]) -> int:
    grid = [list(ligne) for ligne in grid]
    extend_grid(grid)
    upgrade_grid(grid)
    reduce_grid(grid)
    print_grid(grid)
    return get_printing_time(grid)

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




