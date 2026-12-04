from pathlib import Path

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = False
# ---------------------------

DOSSIER = Path(__file__).parent

def log(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def getFrequency(input: list[str]):
    frequency = {}
    for line in input:
        if line in frequency:
            frequency[line] += 1
        else :
            frequency[line] = 0
    frequency = dict(sorted(frequency.items(), key=lambda item: item[1]))
    keys = list(frequency.keys())
    return keys

def first_part(input: list[str]):
    keys = getFrequency(input)
    tot = 1
    for i in range(1,4):
        tot *= int(keys[-i])
    return tot


def second_part(input: list[str]):
    keys = getFrequency(input)
    tot = 1
    for i in range(3):
        tot *= int(keys[i])
    return tot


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