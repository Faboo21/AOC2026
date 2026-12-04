from pathlib import Path

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = False
# ---------------------------

DOSSIER = Path(__file__).parent

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def match(line, pattern):
    long_pattern = pattern * (len(line)//len(pattern)+1)
    for i in range(len(line)):
        if line[i] != '?' and line[i] != long_pattern[i]:
            return False
    debug("Solution : ", line, pattern)
    return True

def backtrack(pattern,line):
    colors = "".join(dict.fromkeys(line[len(pattern):])).replace('?','')
    if pattern != "" and match(line, pattern) : return len(pattern)
    if len(pattern) == len(line) : return -1
    if line[len(pattern)] != '?': return backtrack(pattern+line[len(pattern)], line)
    shortest = float("inf")
    for color in colors :
        res = backtrack(pattern+color, line)
        if res != -1 : debug("solution trouvé :", line, pattern+color)
        if res != -1 and res < shortest:
            shortest = res
    return shortest if shortest != float("inf") else -1

def first_part(input: list[str]):
    res = 0
    for line in input:
        pattern=""
        if len(line) == line.count('?'): 
            res += 1
            continue
        line_res = backtrack(pattern, line)
        res += line_res
    return res

def try_key(pieces):
    pieces[-1] += '?' * (len(pieces[0]) - len(pieces[-1]))
    for i in range(len(pieces[0])):
        target = pieces[0][i]
        for j in range(len(pieces)):
            piece = pieces[j]
            if piece[i] == '?':
                continue
            if target == '?':
                target = piece[i]
            if target != piece[i] :
                return False
    return True

def second_part(input: list[str]):
    line = "".join(input)
    i = 1
    while (i<len(line)) :
        pieces = [line[j:j + i] for j in range(0, len(line), i)]
        if try_key(pieces) : return i
        i += 1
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