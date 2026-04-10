# Loops - Key Concepts

## For Loop
```python
for variable in sequence:
    # code block
```

## While Loop
```python
while condition:
    # code block
    # update condition\!
```

## Range Function
- `range(n)` - 0 to n-1
- `range(start, stop)` - start to stop-1
- `range(start, stop, step)` - with custom step

## Loop Control
- `break` - exit loop immediately
- `continue` - skip to next iteration

## Common Patterns
```python
# Sum of numbers
total = 0
for num in range(1, 11):
    total += num

# Count down
count = 10
while count > 0:
    print(count)
    count -= 1
```

💡 **Pro Tip:** Always ensure while loops have a way to end (update the condition)\!
