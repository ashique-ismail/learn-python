"""Grade Calculator Solution"""

def get_grade(score):
    """Convert numeric score to letter grade"""
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

# Test
scores = [95, 87, 73, 65, 52]
for score in scores:
    grade = get_grade(score)
    print(f"Score {score}: Grade {grade}")
