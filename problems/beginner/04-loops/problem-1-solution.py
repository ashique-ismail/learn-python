"""Sum Calculator Solution"""

def sum_to_n(n):
    """Calculate sum of numbers from 1 to n"""
    total = 0
    for num in range(1, n + 1):
        total += num
    return total

# Test
n = 10
result = sum_to_n(n)
print(f"Sum of 1 to {n} = {result}")
