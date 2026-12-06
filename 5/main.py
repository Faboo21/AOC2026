from pathlib import Path
import re
import itertools
import sys

# ---------- FLAGS ----------
DEBUG = False
RUN_TESTS = True
# ---------------------------

DOSSIER = Path(__file__).parent

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)

def append(base: int, value: int) -> int:
    res = base * 10 + value
    return res if 10000 > res else base

def multiply(base: int, value: int) -> int:
    res = base * value
    return res if 10000 > res else base

def divide(base: int, value: int) -> int:
    res = base // value
    return res if 10000 > res else base

def replace(base: int, from_value: int, to_value: int) -> int:
    res = int(str(base).replace(str(from_value), str(to_value)))
    return res if 10000 > res else base

def octal(base: int) -> int:
    res =  int(oct(base)[2:])
    return res if 10000 > res else base

def backspace(base: int) -> int:
    res = base // 10
    return res if 10000 > res else base

def apply(instruction: str, base: int) -> int:
    instruction = instruction.strip("[]")
    if re.fullmatch(r"\d+", instruction):
        debug("append : ", instruction)
        return append(base, int(instruction))
    if re.fullmatch(r"\*\d+", instruction):
        debug("multiply : ", instruction)
        return multiply(base, int(instruction[1:]))
    if re.fullmatch(r"/\d+", instruction):
        debug("divide : ", instruction)
        return divide(base, int(instruction[1:]))
    if re.fullmatch(r"\d+->\d+", instruction):
        debug("replace : ", instruction)
        ops = instruction.split("->")
        return replace(base, ops[0], ops[1])
    if instruction == "oct":
        debug("octal : ", instruction)
        return octal(base)
    if instruction == "bksp":
        debug("backspace : ", instruction)
        return backspace(base)
    debug("PB instruction non reconue !!! : ", instruction)


def first_part(input: list[str]):
    instructions = input[0].split(" ")
    all_instructions = []
    for n in range(1, 4):
        all_instructions += itertools.product(instructions, repeat=n)
    results = []
    for instruction_set in all_instructions:
        res = 0
        for instruction in instruction_set:
            res = apply(instruction, res)
            if res not in results: results.append(res)
    return sum(results)

def backtrack(instructions, res, results, instruction):
    new_res = apply(instruction, res)
    if new_res in results: return
    results.append(new_res)
    for i in instructions:
        backtrack(instructions, new_res, results, i)

def second_part(input: list[str]):
    instructions = input[0].split(" ")
    results = []
    for i in instructions:
        backtrack(instructions, 0, results, i)
    return sum(results)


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
    sys.setrecursionlimit(5000)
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