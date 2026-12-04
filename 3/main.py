from pathlib import Path

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = False
# ---------------------------

DOSSIER = Path(__file__).parent

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def in_bounds(pos, grid_height, grid_width):
    return pos[0] >= 0 and pos[0] < grid_height and pos[1] >= 0 and pos[1] < grid_width

def first_part(input: list[str]):
    cpt = 0
    for i in range(len(input)):
        line = input[i]
        for j in range(len(line)):
            cell = line[j]
            if cell == '#':
                for k in range(j+1, len(line)):
                    second_cell = line[k]
                    if second_cell == '#':
                        length = k - j
                        if i + length < len(input) and input[i + length][j] == '#' and input[i + length][k] == '#':
                            cpt += 1
    return cpt


def second_part(input: list[str]):
    cpt = 0
    for i in range(len(input)):
        line = input[i]
        for j in range(len(line)):
            cell = line[j]
            if cell == '#':
                first_corner = (i,j)
                debug("first_corner : " + str(first_corner))
                for k in range(i, len(input)):
                    for l in range(j+1, len(line)):
                        if input[k][l] == '#':
                            second_corner = (k,l)
                            debug("second_corner : " + str(second_corner))
                            vector = (second_corner[0]-first_corner[0],second_corner[1] - first_corner[1])
                            debug("vector : " + str(vector))
                            third_corner = (first_corner[0] + vector[1], first_corner[1] - vector[0])
                            debug("third_corner : " + str(third_corner))
                            fourth_corner = (second_corner[0] + vector[1], second_corner[1] - vector[0])
                            debug("fourth_corner : " + str(fourth_corner))
                            if in_bounds(third_corner, len(input), len(line)) and input[third_corner[0]][third_corner[1]] == '#':
                                if in_bounds(fourth_corner, len(input), len(line)) and input[fourth_corner[0]][fourth_corner[1]] == '#':
                                    cpt += 1
                                    debug("Carré trouvé :", first_corner,second_corner,third_corner,fourth_corner)
    return cpt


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