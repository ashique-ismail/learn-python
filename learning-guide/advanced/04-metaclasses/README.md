# 04 - Metaclasses

Master Python's metaclass system for advanced class customization.

## 🎯 Learning Objectives
1. Understand type and metaclasses
2. Create custom metaclasses
3. Use __new__ and __init__ in metaclasses
4. Apply metaclasses for validation and registration
5. Know when (and when not) to use metaclasses

## 📝 Core Concepts

### Understanding type
```python
# type creates classes
MyClass = type('MyClass', (), {'x': 5})

# All classes are instances of type
class Dog:
    pass

print(type(Dog))  # <class 'type'>
print(type(type))  # <class 'type'>
```

### Custom Metaclass
```python
class Meta(type):
    def __new__(cls, name, bases, dct):
        # Customize class creation
        dct['created_by'] = 'MetaClass'
        return super().__new__(cls, name, bases, dct)

class MyClass(metaclass=Meta):
    pass

print(MyClass.created_by)  # MetaClass
```

### Practical Use: Singleton
```python
class Singleton(type):
    _instances = {}
    
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Database(metaclass=Singleton):
    pass

db1 = Database()
db2 = Database()
print(db1 is db2)  # True (same instance\!)
```

## ⚠️ When to Use
- Framework development
- API design requiring validation
- Class registration systems

**Most code doesn't need metaclasses\!** Consider alternatives first.

## 🔗 Practice
- [Problem 1](../../../problems/advanced/04-metaclasses/problem-1.md)
- [Problem 2](../../../problems/advanced/04-metaclasses/problem-2.md)
