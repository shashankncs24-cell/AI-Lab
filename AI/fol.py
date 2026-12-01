# First Order Logic - Proving Robert is a Criminal
# Using Forward Chaining

# Step 1: Store initial facts
facts = {
    ("American", "Robert"),
    ("Hostile", "A"),
    ("Missile", "m1"),
    ("Possesses", "A", "m1")
}

print("STEP 1: Initial Facts")
for fact in facts:
    print(fact)

# Step 2: Apply rule: Missile(x) -> Weapon(x)
print("\nSTEP 2: Applying Missile -> Weapon")

for fact in list(facts):
    if fact[0] == "Missile":
        missile = fact[1]
        new_fact = ("Weapon", missile)
        facts.add(new_fact)
        print("Inferred:", new_fact)

# Step 3: Apply rule:
# Missile(x) AND Possesses(A,x) -> Sells(Robert,x,A)

print("\nSTEP 3: Applying Sale Rule")

for fact1 in list(facts):
    if fact1[0] == "Missile":
        missile = fact1[1]

        if ("Possesses", "A", missile) in facts:
            new_fact = ("Sells", "Robert", missile, "A")
            facts.add(new_fact)
            print("Inferred:", new_fact)

# Step 4: Apply criminal rule:
# American(x) AND Weapon(y) AND Hostile(z)
# AND Sells(x,y,z) -> Criminal(x)

print("\nSTEP 4: Applying Criminal Rule")

if ("American", "Robert") in facts:
    if ("Hostile", "A") in facts:
        for fact in list(facts):
            if fact[0] == "Weapon":
                weapon = fact[1]

                if ("Sells", "Robert", weapon, "A") in facts:
                    new_fact = ("Criminal", "Robert")
                    facts.add(new_fact)
                    print("Inferred:", new_fact)

# Step 5: Display final result
print("\nSTEP 5: Final Result")

if ("Criminal", "Robert") in facts:
    print("PROVED: Robert is a criminal.")
else:
    print("Robert is not proved to be a criminal.")