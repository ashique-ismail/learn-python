# Problem 1: Personal Greeting Card - Hints

Read one hint at a time, then try solving again before reading the next one.

## 💡 Hint 1: Structure Your Output

Think of your greeting card in sections:
1. Top border (decorative line)
2. Title or header
3. Blank line (spacing)
4. Personal information (name, etc.)
5. Blank line (spacing)
6. Motivational message
7. Blank line (spacing)
8. Bottom border

Each section = one or more `print()` statements!

**Try solving again before reading Hint 2!**

---

## 💡 Hint 2: Creating Borders

You can create decorative borders by repeating characters:

```python
print("*" * 40)      # Prints 40 asterisks
print("=" * 40)      # Prints 40 equal signs
print("+-+-+-+-")    # Custom pattern
```

Choose a character you like and use it for top and bottom borders.

**Try solving again before reading Hint 3!**

---

## 💡 Hint 3: Adding Content

Here's how to structure the main content:

```python
# After top border
print()  # Blank line for spacing
print("Your message here")
print("Another line here")
print()  # Another blank line
```

Remember to include:
- Your name in a print statement
- Mention of Python
- A motivational message

**Try solving again before reading Hint 4!**

---

## 💡 Hint 4: Complete Structure

Your program should look something like this:

```python
# Top border
print("[decorative characters]")

# Blank line
print()

# Content
print("Greeting message")
print("My name is [your name]")
print("I'm learning Python!")

# Blank line
print()

# More content
print("Motivational message")

# Blank line
print()

# Bottom border
print("[same decorative characters as top]")
```

Fill in the brackets with your own text!

---

## 🎯 Still Stuck?

Review these concepts:
1. `print("text")` - displays text
2. `print()` - creates a blank line
3. You can use any characters: *, =, +, -, #, etc.

It's okay to check the [solution](./problem-1-solution.py) if you've genuinely tried!
