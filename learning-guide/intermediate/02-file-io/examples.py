"""File I/O Examples"""
# Write to file
with open('/tmp/test.txt', 'w') as f:
    f.write("Hello, File!")

# Read from file
with open('/tmp/test.txt', 'r') as f:
    content = f.read()
    print(f"Content: {content}")
