import random

# 1. Without a seed
# Generates a different set of numbers every time you run the script.
print("--- Without a seed ---")
for _ in range(2):
    print(random.randint(1, 5))

# 2. With a seed
# Setting a seed (e.g., 42) locks the random sequence so it produces
# the exact same numbers every time.
print("\n--- With a seed (seed=42) ---")
random.seed(19938)
for _ in range(2):
    print(random.randint(1, 5))

# Resetting to the same seed reproduces the exact same sequence again
print("\n--- Resetting to the same seed (seed=42) ---")
random.seed(100)
for _ in range(2):
    print(random.randint(1, 5))