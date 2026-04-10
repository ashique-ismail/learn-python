"""
Problem 1: Personal Greeting Card - Solution

This solution demonstrates how to create a formatted greeting card using
basic print() statements.

Time Complexity: O(1) - constant time
Space Complexity: O(1) - constant space
"""


# ==============================================================================
# Solution 1: Simple Greeting Card (Recommended)
# ==============================================================================

def create_greeting_card():
    """
    Creates and displays a personalized greeting card with decorative borders.

    This is the straightforward approach using multiple print() statements.
    """
    # Top border - using asterisks repeated 40 times
    print("*" * 40)

    # Greeting header - centered text
    print("*    WELCOME TO PYTHON LEARNING!    *")

    # Bottom of header border
    print("*" * 40)

    # Blank line for spacing
    print()

    # Personal information
    print("Hello! My name is Alex.")
    print("My favorite language is Python!")

    # Blank line for spacing
    print()

    # Motivational message
    print("Learning to code is an adventure.")
    print("Every line of code is a step forward!")

    # Blank line before bottom border
    print()

    # Bottom decorative border
    print("*" * 40)


# ==============================================================================
# Solution 2: Using Variables for Customization (Alternative)
# ==============================================================================

def create_custom_card(name, language="Python"):
    """
    Creates a greeting card with customizable name and language.

    This demonstrates how you could make the card more reusable,
    though it uses concepts (variables and parameters) from the next topic.

    Args:
        name: The person's name to display
        language: The programming language (default: "Python")
    """
    border = "=" * 45

    # Top section
    print(border)
    print("=         GREETINGS, PROGRAMMER!        =")
    print(border)
    print()

    # Personal info
    print(f"Hi there! I'm {name}.")
    print(f"I'm excited to learn {language}!")
    print()

    # Motivational message
    print("Remember: Every expert was once a beginner.")
    print("You're doing great! Keep coding!")
    print()

    # Bottom border
    print(border)


# ==============================================================================
# Test Both Solutions
# ==============================================================================

def test_solutions():
    """Demonstrate both solution approaches."""

    print("Solution 1: Simple Greeting Card")
    print("=" * 60)
    create_greeting_card()

    print("\n\n")

    print("Solution 2: Customizable Card")
    print("=" * 60)
    create_custom_card("Sam")


# ==============================================================================
# Explanation
# ==============================================================================

"""
DETAILED EXPLANATION:

Solution 1: Simple and Direct
-----------------------------
This solution uses straightforward print() statements. Key techniques:

1. Decorative borders: print("*" * 40)
   - The * operator repeats the string
   - Creates a line of 40 asterisks

2. Blank lines: print()
   - Empty print() creates spacing
   - Improves readability

3. Text content: print("message")
   - Each message is a separate print statement
   - Easy to read and modify

Key Points:
- Each print() starts a new line automatically
- You can use any character for borders (*, =, +, -, #)
- Blank lines make output more readable

Solution 2: Using Parameters
-----------------------------
This approach uses parameters to make the card customizable. While this uses
concepts from the next topic (variables, parameters), it shows how you might
evolve your code as you learn more.

Key Points:
- Function parameters allow customization
- f-strings (f"...{variable}...") insert variables into text
- Storing the border in a variable avoids repetition

Which Approach is Better?
--------------------------
For this problem (beginner level):
- Solution 1 is better for learning
- It's clear and uses only what you've learned
- Solution 2 introduces concepts you haven't learned yet

Learning Points:
- Start simple - Solution 1 is perfectly fine!
- You can always refactor code later as you learn more
- Readable code is more important than clever code
"""


# ==============================================================================
# Main Execution
# ==============================================================================

if __name__ == "__main__":
    # Run the demonstrations
    test_solutions()

    print("\n" + "=" * 60)
    print("💡 Try modifying the code above:")
    print("   - Change the border characters")
    print("   - Add more lines to the message")
    print("   - Create your own design!")
    print("=" * 60)
