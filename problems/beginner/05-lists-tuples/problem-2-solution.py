"""Remove Duplicates Solution"""
def remove_duplicates(lst):
    result = []
    for item in lst:
        if item not in result:
            result.append(item)
    return result

# Test
original = [1, 2, 2, 3, 4, 3, 5]
unique = remove_duplicates(original)
print(f"Original: {original}")
print(f"Unique: {unique}")
