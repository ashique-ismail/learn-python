"""
Problem 2: Pattern Printer - Solution

Demonstrates creating visual patterns using print() and careful spacing.
"""

def print_patterns():
    """Display three different character patterns."""

    # Pattern 1: Pyramid
    print("Pattern 1: Pyramid")
    print("    *")
    print("   ***")
    print("  *****")
    print(" *******")
    print("*********")
    print()  # Blank line

    # Pattern 2: Box
    print("Pattern 2: Box")
    print("+-------+")
    print("|       |")
    print("|       |")
    print("+-------+")
    print()  # Blank line

    # Pattern 3: Diamond
    print("Pattern 3: Diamond")
    print("   *")
    print("  ***")
    print(" *****")
    print("  ***")
    print("   *")


if __name__ == "__main__":
    print_patterns()
    print("\n✅ All patterns displayed!")
