from itertools import product

def implication(p, q):
    return (not p) or q

def biconditional(p, q):
    return p == q

# Variables
variables = ['P', 'Q']

# Generate all truth combinations
combinations = list(product([True, False], repeat=len(variables)))

print("P\tQ\tP -> Q\t(P -> Q) AND NOT Q")
print("-" * 45)

for P, Q in combinations:
    result1 = implication(P, Q)
    result2 = not Q
    final_result = result1 and result2

    print(
        f"{P}\t{Q}\t{result1}\t\t{final_result}"
    )