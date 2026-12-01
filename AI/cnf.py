from sympy import symbols
from sympy.logic.boolalg import Implies
from sympy.logic.boolalg import to_cnf

# Step 1: Define propositions
P, Q, R, S = symbols('P Q R S')

# Step 2: Construct the logical expression
expression = (~Implies(P, Q)) | (R & S)

print("Original Expression:")
print(expression)

# Step 3: Convert expression into CNF
cnf_expression = to_cnf(expression, simplify=True)

# Step 4: Display result
print("\nCNF Expression:")
print(cnf_expression)