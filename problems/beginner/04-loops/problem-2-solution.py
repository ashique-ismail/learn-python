"""Multiplication Table Solution"""

for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i*j:3}", end=" ")
    print()  # New line after each row
