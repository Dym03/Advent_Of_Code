from scipy.optimize import linprog
import numpy as np

# 1. Definice účelové funkce (Minimální součet koeficientů)
# c musí být vektor koeficientů v Z = c^T * x
# Cílem je minimalizovat Z = 1*x1 + 1*x2 + 1*x3 + 1*x4 + 1*x5 + 1*x6
c = [1, 1, 1, 1]

# 2. Definice omezujících podmínek (Rovnice A*x = b)
# SciPy linprog řeší úlohy ve tvaru: A_eq * x = b_eq
A_eq = np.array([
    [0, 1, 0, 1],  # x3 + x5
    [0, 0, 1, 1],  # x2 + x5
    [1, 0, 0, 0],  # x3 + x4 + x6
    [1, 1, 1, 1]   # x1 + x2 + x6
])
b_eq = np.array([34,24,10,51])

# --- Důležité: Definice omezení nezápornosti (Případ B) ---
# Pokud požadujete x_i >= 0 (Nezáporné koeficienty, Případ B)
# Všechny proměnné musí být v rozsahu [0, None]
bounds = [(0, None), (0, None), (0, None), (0, None)]

# Volání Simplexové metody
result_b = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

print("## Výsledek (Případ B: x_i >= 0) ##")
if result_b.success:
    print(f"Minimalizovaný součet Z: {result_b.fun:.2f}")
    print(f"Koeficienty x: {result_b.x.round(4)}")
else:
    print("Optimalizace selhala:", result_b.message)

