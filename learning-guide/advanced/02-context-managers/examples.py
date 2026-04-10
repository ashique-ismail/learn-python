"""Context Managers Examples"""
from contextlib import contextmanager

class SimpleContext:
    def __enter__(self):
        print("Entering context")
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting context")
        return False

with SimpleContext():
    print("Inside context")
