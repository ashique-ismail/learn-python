# 04 - Object-Oriented Programming Basics

Learn to create classes and objects for organizing complex programs.

## 🎯 Learning Objectives
1. Create classes and objects
2. Define __init__ constructor
3. Use instance variables and methods
4. Understand self parameter
5. Apply basic inheritance
6. Use class vs instance attributes

## 📝 Core Concepts

### Creating Classes
```python
class Dog:
    """A simple dog class"""
    
    def __init__(self, name, age):
        """Initialize dog with name and age"""
        self.name = name
        self.age = age
    
    def bark(self):
        """Make the dog bark"""
        return f"{self.name} says Woof\!"
    
    def get_info(self):
        """Return dog information"""
        return f"{self.name} is {self.age} years old"

# Create objects
my_dog = Dog("Buddy", 3)
print(my_dog.bark())      # Buddy says Woof\!
print(my_dog.get_info())  # Buddy is 3 years old
```

### Instance vs Class Variables
```python
class Car:
    # Class variable (shared by all instances)
    wheels = 4
    
    def __init__(self, brand, model):
        # Instance variables (unique to each instance)
        self.brand = brand
        self.model = model
```

### Inheritance
```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "Some sound"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow\!"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof\!"

cat = Cat("Whiskers")
dog = Dog("Rex")
print(cat.speak())  # Whiskers says Meow\!
print(dog.speak())  # Rex says Woof\!
```

## 🔗 Practice
- [Problem 1](../../../problems/intermediate/04-oop-basics/problem-1.md)
- [Problem 2](../../../problems/intermediate/04-oop-basics/problem-2.md)

## 🎯 Next Steps
Continue to [05-comprehensions](../05-comprehensions/)
