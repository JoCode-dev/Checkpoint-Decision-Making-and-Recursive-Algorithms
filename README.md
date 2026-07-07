# Checkpoint – Prise de décision & Récursivité

Solutions en **Python** pour le checkpoint *Decision Making and Recursive Algorithms*.

## Contenu

| Fichier | Tâches |
|--------|--------|
| `decision_making.py` | Année bissextile, tarif de ticket, conseiller vestimentaire |
| `recursion.py` | Suite de Fibonacci, vérificateur de palindrome, fonction puissance |

## Prise de décision (`decision_making.py`)

- **`is_leap_year(year)`** : divisible par 4, mais pas par 100 sauf si aussi divisible par 400.
- **`ticket_price(age)`** : enfants (≤ 12) → 10 $, ados (13–17) → 15 $, adultes (≥ 18) → 20 $.
- **`clothing_advice(temperature, is_raining)`** : conseil de tenue selon la température et la pluie.

## Récursivité (`recursion.py`)

- **`fibonacci(n)`** : nième nombre de la suite (0, 1, 1, 2, 3, 5, 8, ...).
- **`is_palindrome(text)`** : teste récursivement en ignorant espaces, ponctuation et casse.
- **`power(base, exponent)`** : calcule `base ^ exponent`, gère les exposants négatifs.

## Utilisation

Mode interactif (pose des questions dans le terminal) :

```bash
python3 decision_making.py
python3 recursion.py
```

Importer les fonctions dans un autre script :

```python
from decision_making import is_leap_year, ticket_price, clothing_advice
from recursion import fibonacci, is_palindrome, power

print(is_leap_year(2000))        # True
print(ticket_price(15))          # 15
print(fibonacci(10))             # 55
print(is_palindrome("Kayak"))    # True
print(power(2, 10))              # 1024
```
