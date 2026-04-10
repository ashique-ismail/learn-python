# 02 - File I/O

Learn to read from and write to files, handle different file formats, and manage file operations safely.

## 🎯 Learning Objectives
1. Read and write text files
2. Use context managers (with statement)
3. Handle different file modes
4. Work with CSV and JSON files

## Core Concepts

### Reading Files
```python
with open('data.txt', 'r') as file:
    content = file.read()
    print(content)
```

### Writing Files
```python
with open('output.txt', 'w') as file:
    file.write("Hello, File\!")
```

### File Modes
- 'r': Read (default)
- 'w': Write (overwrites)
- 'a': Append
- 'r+': Read and write

## 🔗 Practice
- [Problem 1](../../../problems/intermediate/02-file-io/problem-1.md)
- [Problem 2](../../../problems/intermediate/02-file-io/problem-2.md)
