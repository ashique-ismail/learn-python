# Hello Python - Exercises

Practice what you've learned with these guided exercises. Start with Exercise 1 and work your way through. Don't look at solutions until you've tried solving them yourself!

## Exercise 1: Your First Script ⭐

**Difficulty:** Easy  
**Time:** 10 minutes

### Task
Create a Python script that introduces yourself to the world.

### Requirements
- Create a file named `introduce.py`
- Print your name
- Print your favorite hobby
- Print how long you've been learning Python

### Example Output
```
Hello! My name is Alex.
I enjoy reading books.
I started learning Python today!
```

### Hints
- Use multiple `print()` statements
- Put text in quotes
- Make each piece of information on a new line

### Solution Approach
<details>
<summary>Click to reveal approach (try first!)</summary>

1. Create a new file called `introduce.py`
2. Use `print("...")` for each line
3. Replace the example text with your own information
4. Run with `python3 introduce.py`

</details>

---

## Exercise 2: ASCII Art ⭐

**Difficulty:** Easy  
**Time:** 15 minutes

### Task
Create a simple ASCII art picture using print statements.

### Requirements
- Use multiple `print()` statements
- Create a simple shape or picture (smiley face, tree, house, etc.)
- Use at least 5 lines of output

### Example Output
```
   *
  ***
 *****
   |
   |
```
(A simple tree)

### Hints
- Each `print()` creates a new line
- Use spaces to position your characters
- Start simple - a smiley face could be:
  ```
   O O
    ^
   ---
  ```

### Solution Approach
<details>
<summary>Click to reveal approach (try first!)</summary>

1. Plan your ASCII art on paper first
2. Each line of your picture becomes one `print()` statement
3. Use spaces for positioning: `print("  *  ")` centers a star
4. Experiment and have fun!

Example code structure:
```python
print("  line 1  ")
print(" line 2 ")
print("line 3")
```

</details>

---

## Exercise 3: Formatted Output ⭐⭐

**Difficulty:** Medium  
**Time:** 20 minutes

### Task
Create a script that displays a receipt-style output with proper formatting.

### Requirements
- Display at least 3 items with "prices"
- Use proper alignment (items on left, prices on right)
- Include a separator line
- Show a total at the bottom

### Example Output
```
========== RECEIPT ==========
Coffee             $3.50
Muffin             $2.75
Orange Juice       $4.00
-----------------------------
TOTAL             $10.25
=============================
```

### Hints
- Use the `\t` tab character for spacing
- The `sep` parameter in print() can help with formatting
- You can print the same character multiple times: `print("=" * 30)`

### Solution Approach
<details>
<summary>Click to reveal approach (try first!)</summary>

1. Start with a header line using repeated `=` characters
2. For each item, use tabs to separate name and price:
   ```python
   print("Coffee\t\t$3.50")
   ```
3. Add a separator line with dashes: `print("-" * 29)`
4. End with the total, formatted the same way

**Key concepts used:**
- Multiple print() statements
- Tab character `\t` for spacing
- String repetition with `*`

</details>

---

## Bonus Challenge: Interactive Art 🌟

**Difficulty:** Open-ended  
**Time:** 30-60 minutes

### Task
Create a more complex ASCII art scene with multiple elements.

### Goals
- Combine multiple ASCII art elements (sun, clouds, house, tree, etc.)
- Use spacing to position elements next to each other
- Add a title and description

### Example
```
=================================
      MY COUNTRYSIDE SCENE
=================================

    \   |   /
     \  |  /
   ---  O  ---        ~~~
     /  |  \         (~o~)
    /   |   \         /^\

      House Idea:
         /\
        /  \
       /____\
       |    |
       |    |
```

### Suggestions
- Plan your scene on paper or in a text editor first
- Build it piece by piece - test each element individually
- Use comments to label different sections of your art
- Experiment with different characters: `* / \ | - _ ~ ( ) [ ] { }`

---

## 🎯 Learning Checkpoint

After completing these exercises, you should be able to:
- ✅ Create and run Python scripts
- ✅ Use print() to display various types of output
- ✅ Format output with tabs and spacing
- ✅ Create multi-line programs
- ✅ Use comments to organize your code

## 🔗 What's Next?

- Review [key-concepts.md](./key-concepts.md) for a quick reference
- Solve [practice problems](../../../problems/beginner/01-hello-python/) to test your skills
- Move on to the [next topic](../02-variables-data-types/)

---

**Remember:** The goal is to learn, not to get it perfect on the first try. Experiment, make mistakes, and have fun!
