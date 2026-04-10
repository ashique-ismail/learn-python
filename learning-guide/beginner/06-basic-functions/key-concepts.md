# Basic Functions - Key Concepts

## Define Function
```python
def function_name(parameters):
    """Docstring"""
    # code
    return value
```

## Key Parts
- `def` - keyword to define function
- `function_name` - name using snake_case
- `parameters` - input values (optional)
- `return` - output value (optional)

## Calling Functions
```python
result = function_name(arguments)
```

## Default Parameters
```python
def greet(name, msg="Hello"):
    return f"{msg}, {name}"
```

## Variable Scope
- **Local**: Variables inside function
- **Global**: Variables outside function

💡 **Remember:** Functions should do ONE thing well\!
