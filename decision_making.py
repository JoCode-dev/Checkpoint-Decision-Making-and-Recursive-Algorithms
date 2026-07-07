"""
Checkpoint - Prise de décision (if-else et switch/match)
Tâches implémentées :
  1. Vérificateur d'année bissextile
  2. Tarification des tickets de cinéma
  3. Conseiller vestimentaire selon la météo
"""


# ---------------------------------------------------------------------------
# 1. Vérificateur d'année bissextile (Leap Year Checker)
# ---------------------------------------------------------------------------
def is_leap_year(year: int) -> bool:
    """Retourne True si `year` est une année bissextile.

    Règle : divisible par 4, mais pas par 100 sauf si aussi divisible par 400.
    """
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


# ---------------------------------------------------------------------------
# 2. Tarification des tickets (Ticket Pricing)
# ---------------------------------------------------------------------------
def ticket_price(age: int) -> int:
    """Retourne le prix du ticket selon l'âge.

    Enfants (age <= 12)      -> 10 $
    Adolescents (13 à 17)    -> 15 $
    Adultes (age >= 18)      -> 20 $
    """
    if age < 0:
        raise ValueError("L'âge ne peut pas être négatif.")
    if age <= 12:
        return 10
    elif age <= 17:
        return 15
    else:
        return 20


# ---------------------------------------------------------------------------
# 3. Conseiller vestimentaire (Weather Clothing Adviser)
# ---------------------------------------------------------------------------
def clothing_advice(temperature: float, is_raining: bool) -> str:
    """Conseille une tenue selon la température (°C) et la pluie."""
    if temperature <= 5:
        advice = "Mettez un gros manteau, un bonnet et des gants."
    elif temperature <= 15:
        advice = "Portez une veste ou un pull."
    elif temperature <= 25:
        advice = "Un t-shirt avec une petite veste suffit."
    else:
        advice = "Habits légers : t-shirt et short."

    if is_raining:
        advice += " N'oubliez pas votre parapluie et un imperméable !"

    return advice


# ---------------------------------------------------------------------------
# Programme interactif (exécuté seulement si on lance ce fichier directement)
# ---------------------------------------------------------------------------
def _demo() -> None:
    print("=== 1. Année bissextile ===")
    year = int(input("Entrez une année : "))
    if is_leap_year(year):
        print(f"{year} est une année bissextile.\n")
    else:
        print(f"{year} n'est pas une année bissextile.\n")

    print("=== 2. Tarif du ticket de cinéma ===")
    age = int(input("Entrez votre âge : "))
    print(f"Le prix de votre ticket est de {ticket_price(age)} $.\n")

    print("=== 3. Conseiller vestimentaire ===")
    temperature = float(input("Température actuelle (°C) : "))
    rain_answer = input("Est-ce qu'il pleut ? (oui/non) : ").strip().lower()
    is_raining = rain_answer in ("oui", "o", "yes", "y")
    print(clothing_advice(temperature, is_raining))


if __name__ == "__main__":
    _demo()
