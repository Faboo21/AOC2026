from pathlib import Path

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = True
# ---------------------------

DOSSIER = Path(__file__).parent

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def get_params(input: list[str]) -> tuple[str, int, int]:
    return input[0].split(": ")[1], int(input[1].split(": ")[1]), int(input[2].split(": ")[1])

def first_part(input: list[str]) -> int:
    seed, start, length = get_params(input)
    i = 0
    while (len(seed) < start + length):
        seed += (seed[i:i*2+1][::-1])
        i += 1
    return seed[start-1:start+length-1]


def n_mini(min_size, seed_size):
    n=1
    while seed_size + n*(n+1)//2 < min_size:
        n+=1
    return n

def second_part(input: list[str]) -> int:
    seed, start, length = get_params(input)
    seed_size = len(seed)
    start += 100000000000000

    min_size = start + length
    n_min = n_mini(min_size, seed_size)
    i = 0
    while len(seed) < n_min*2:
        seed += (seed[i:i*2+1][::-1])
        i += 1
    print(seed[n_min:n_min*2+1][::-1])
    return
    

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