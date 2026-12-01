# Knowledge Base using First Order Logic
# Proving Mortal(Socrates) using Resolution

# Step 1: Knowledge Base
print("STEP 1: Knowledge Base")

print("1. All humans are mortal")
print("2. Socrates is a human")

# Step 2: FOL representation
print("\nSTEP 2: First Order Logic")

print("For all x: Human(x) -> Mortal(x)")
print("Human(Socrates)")

# Step 3: Convert into CNF
print("\nSTEP 3: CNF Clauses")

C1 = "~Human(x) OR Mortal(x)"
C2 = "Human(Socrates)"

print("C1:", C1)
print("C2:", C2)

# Step 4: Negate the query
print("\nSTEP 4: Negating the Query")

query = "Mortal(Socrates)"
C3 = "~Mortal(Socrates)"

print("Query:", query)
print("Negated Query:", C3)

# Step 5: Resolution between C1 and C2
print("\nSTEP 5: Resolution")

print("C1: ~Human(x) OR Mortal(x)")
print("C2: Human(Socrates)")

print("Unification: x = Socrates")

# Resolve Human(Socrates) and ~Human(Socrates)
C4 = "Mortal(Socrates)"

print("After resolution:")
print("C4:", C4)

# Step 6: Resolve C4 with negated query
print("\nSTEP 6: Final Resolution")

print("C4: Mortal(Socrates)")
print("C3: ~Mortal(Socrates)")

print("Mortal(Socrates) and ~Mortal(Socrates)")
print("Resolving complementary literals...")

# Empty clause represents contradiction
empty_clause = True

# Step 7: Final result
print("\nSTEP 7: Result")

if empty_clause:
    print("Empty clause derived.")
    print("Contradiction found.")
    print("QUERY PROVED: Socrates is mortal.")
else:
    print("Query could not be proved.")