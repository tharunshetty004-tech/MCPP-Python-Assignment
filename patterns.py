print("MULTIPLICATION TABLES FROM 1 TO 10")
print("-----------------------------------")

# Outer loop for multiplication tables
for i in range(1, 11):
    print("\nMultiplication Table of", i)

    # Inner loop for multiplication
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)