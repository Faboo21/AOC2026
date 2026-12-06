from math import sqrt
from pathlib import Path
import re
import itertools

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = True
# ---------------------------

# --------- GLOBALS ---------
pos1 = 0,0
pos2 = 0,0
pos3 = 0,0
searched = '0'
# ---------------------------

DOSSIER = Path(__file__).parent

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def get_neighbours(instructions: list[str]) -> dict[str, list[str]]:
    neighbours = {}
    for instruction in instructions:
        src = instruction.split("-")[0]
        neighbours_src = instruction.split("-")[1].split(",")
        if src not in neighbours: neighbours[src] = []
        neighbours[src] += neighbours_src
        for neighbour in neighbours_src:
            if neighbour not in neighbours: neighbours[neighbour] = []
            neighbours[neighbour].append(src)
    return neighbours

def remove_node(neighbours:  dict[int, list[str]], node: str) -> None:
    for value in neighbours.values():
        if node in value:
            value.remove(node)
    neighbours.pop(node)

def update_neighbours(neighbours:  dict[str, list[str]]) -> None:
    to_remove = []
    for key, value in neighbours.items():
        if len(value) < 4: to_remove.append(key)
    for node in to_remove:
        remove_node(neighbours, node)

def first_part(input: list[str]) -> int:
    neighbours = get_neighbours(input)
    while(len(neighbours) > 1):
        update_neighbours(neighbours)
    (key,) = neighbours
    return key

def matrix_from_neighbours(neighbours):
    n = int(sqrt(len(neighbours)))
    matrix = [[0] * n for _ in range(n)]
    first_corner = next(k for k, v in neighbours.items() if len(v) == 2)
    matrix[0][0] = first_corner
    matrix[0][1] = neighbours[first_corner][0]
    matrix[1][0] = neighbours[first_corner][1]
    for i in range(2,n):
        candidates = neighbours[matrix[0][i-1]][::]
        candidates.remove(matrix[0][i-2]) 
        matrix[0][i] = next(k for k in candidates if len(neighbours[k]) < 4)
    for i in range(2,n):
        candidates = neighbours[matrix[i-1][0]][::]
        candidates.remove(matrix[i-2][0])
        matrix[i][0] = next(k for k in candidates if len(neighbours[k]) < 4)
    for i in range(1,n):
        for j in range(1,n):
            (x,) = (set(neighbours[matrix[i][j-1]]) & set(neighbours[matrix[i-1][j]])) - {matrix[i-1][j-1]}            
            matrix[i][j] = x
    return matrix

def get_coords(matrix, node):
    for i in range(len(matrix)):
        if node in matrix[i]:
            return i, matrix[i].index(node)

def rotate(m): #ia
    return [list(ligne) for ligne in zip(*m[::-1])]

def miroir(m): #ia
    return [ligne[::-1] for ligne in m]

def extend(m, x, y): #ia
    haut, gauche = max(x, 0), max(y, 0)
    largeur = len(m[0]) + gauche

    res = [[0] * largeur for _ in range(haut)]
    res += [[0] * gauche + ligne for ligne in m]

    return res, (max(-x, 0), max(-y, 0))

def display(matrix):
    for line in matrix: print(line)

def orientations(matrix):
    res = []
    for base in (matrix, miroir(matrix)):
        for i in range(4):
            res.append(base)
            base = rotate(base)
    return res

def second_part(input: list[str]) -> int:
    global pos1, pos2, pos3
    global searched
    neighbours = get_neighbours(input)
    matrix = matrix_from_neighbours(neighbours)
    matrixs = orientations(matrix)
    for matrix in matrixs:
        current_pos_1 = get_coords(matrix, '1')
        debug(pos1, current_pos_1)
        matrix, (originX, oringinY) = extend(matrix, pos1[0]-current_pos_1[0], pos1[1] - current_pos_1[1])
        if get_coords(matrix, '2') != (pos2[0] - originX, pos2[1]- oringinY):
            debug('Mauvais 2')
            continue
        if get_coords(matrix, '3') != (pos3[0] - originX, pos3[1]- oringinY):
            debug('Mauvais 3')
            continue
        debug(matrix)
        return(get_coords(matrix, searched))
    print("Aucun match")
    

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

    global pos1, pos2, pos3, searched

    pos1 = 11,20
    pos2 = 10,22
    pos3 = 12,20
    searched = '7'

    if RUN_TESTS and not run_tests(second_part, 2):
        return

    pos1 = 47,30
    pos2 = 29,59
    pos3 = 56,35
    searched = '2026'
    
    lignes = (DOSSIER / "input.txt").read_text().splitlines()
    print(f"Résultat partie 2 : {second_part(lignes)}")

if __name__ == "__main__":
    main()