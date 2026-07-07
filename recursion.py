"""
Checkpoint - Récursivité (Recursion)
Tâches implémentées :
  1. Suite de Fibonacci (nième terme)
  2. Vérificateur de palindrome
  3. Fonction puissance
"""


# ---------------------------------------------------------------------------
# 1. Suite de Fibonacci (Fibonacci Sequence)
#    Suite : 0, 1, 1, 2, 3, 5, 8, ...
# ---------------------------------------------------------------------------
def fibonacci(n: int) -> int:
    """Retourne le nième nombre de Fibonacci (indexé à partir de 0).

    fibonacci(0) = 0, fibonacci(1) = 1, ...
    """
    if n < 0:
        raise ValueError("n doit être positif ou nul.")
    if n < 2:  # cas de base : fibonacci(0) = 0, fibonacci(1) = 1
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# ---------------------------------------------------------------------------
# 2. Vérificateur de palindrome (Palindrome Checker)
#    Ignore espaces, ponctuation et casse.
# ---------------------------------------------------------------------------
def _clean(text: str) -> str:
    """Garde uniquement les caractères alphanumériques, en minuscules."""
    return "".join(char.lower() for char in text if char.isalnum())


def is_palindrome(text: str) -> bool:
    """Retourne True si `text` est un palindrome (récursivement)."""
    cleaned = _clean(text)

    def check(s: str) -> bool:
        if len(s) <= 1:  # cas de base : chaîne vide ou 1 caractère
            return True
        if s[0] != s[-1]:
            return False
        return check(s[1:-1])  # on compare l'intérieur

    return check(cleaned)


# ---------------------------------------------------------------------------
# 3. Fonction puissance (Power Function)
#    Calcule base ^ exposant.
# ---------------------------------------------------------------------------
def power(base: float, exponent: int) -> float:
    """Retourne base élevé à la puissance exponent (récursivement).

    Gère aussi les exposants négatifs.
    """
    if exponent == 0:  # cas de base : tout nombre puissance 0 vaut 1
        return 1
    if exponent < 0:
        return 1 / power(base, -exponent)
    return base * power(base, exponent - 1)


# ---------------------------------------------------------------------------
# Programme interactif
# ---------------------------------------------------------------------------
def _demo() -> None:
    print("=== 1. Suite de Fibonacci ===")
    n = int(input("Quel terme de Fibonacci voulez-vous ? n = "))
    print(f"fibonacci({n}) = {fibonacci(n)}\n")

    print("=== 2. Vérificateur de palindrome ===")
    text = input("Entrez un mot ou une phrase : ")
    if is_palindrome(text):
        print("C'est un palindrome !\n")
    else:
        print("Ce n'est pas un palindrome.\n")

    print("=== 3. Fonction puissance ===")
    base = float(input("Base : "))
    exponent = int(input("Exposant : "))
    print(f"{base} ^ {exponent} = {power(base, exponent)}")


if __name__ == "__main__":
    _demo()
