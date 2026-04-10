"""Control Flow - Examples"""

print("Example 1: If Statement")
age = 20
if age >= 18:
    print("You are an adult")
print()

print("Example 2: If-Else")
temperature = 15
if temperature > 20:
    print("Warm weather")
else:
    print("Cool weather")
print()

print("Example 3: If-Elif-Else")
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"Score: {score}, Grade: {grade}")
