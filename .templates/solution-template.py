"""
Problem [Number]: [Problem Title] - Solution

This file contains the solution(s) to the problem with detailed explanations.

Solution Overview:
[Brief summary of the approach taken and why it works]

Time Complexity: O([complexity])
Space Complexity: O([complexity])
"""


# ==============================================================================
# Solution 1: [Approach Name] (Recommended)
# ==============================================================================

def solution_approach_1([parameters]):
    """
    [Description of what this solution does and approach used]

    Args:
        [param1]: [description and type]
        [param2]: [description and type]

    Returns:
        [return type]: [description of return value]

    Time Complexity: O([complexity])
    Space Complexity: O([complexity])
    """
    # Step 1: [What this step does]
    # [Explanation of the logic]
    [code_for_step_1]

    # Step 2: [What this step does]
    # [Explanation of the logic]
    [code_for_step_2]

    # Step 3: [What this step does]
    # [Explanation of the logic]
    [code_for_step_3]

    # Step 4: [What this step does]
    # [Explanation and any edge cases handled]
    return [result]


# ==============================================================================
# Solution 2: [Alternative Approach Name] (Alternative)
# ==============================================================================

def solution_approach_2([parameters]):
    """
    [Description of this alternative approach and when it might be preferred]

    Args:
        [param1]: [description and type]
        [param2]: [description and type]

    Returns:
        [return type]: [description of return value]

    Time Complexity: O([complexity])
    Space Complexity: O([complexity])

    Pros: [Advantages of this approach]
    Cons: [Disadvantages of this approach]
    """
    # [Alternative implementation with comments]
    [alternative_code]
    return [result]


# ==============================================================================
# Test Cases
# ==============================================================================

def test_solutions():
    """Test both solutions with the provided examples and edge cases."""

    # Test case 1: [Description]
    input_1 = [test_input_1]
    expected_1 = [expected_output_1]
    assert solution_approach_1(input_1) == expected_1, "Test 1 failed"
    assert solution_approach_2(input_1) == expected_1, "Test 1 failed (approach 2)"
    print("✅ Test 1 passed")

    # Test case 2: [Description]
    input_2 = [test_input_2]
    expected_2 = [expected_output_2]
    assert solution_approach_1(input_2) == expected_2, "Test 2 failed"
    assert solution_approach_2(input_2) == expected_2, "Test 2 failed (approach 2)"
    print("✅ Test 2 passed")

    # Test case 3: [Edge case description]
    input_3 = [test_input_3]
    expected_3 = [expected_output_3]
    assert solution_approach_1(input_3) == expected_3, "Test 3 failed"
    assert solution_approach_2(input_3) == expected_3, "Test 3 failed (approach 2)"
    print("✅ Test 3 passed (edge case)")

    # Additional test cases
    # [More test cases as needed]

    print("\n✅ All tests passed!")


# ==============================================================================
# Walkthrough Example
# ==============================================================================

def walkthrough_example():
    """
    Step-by-step walkthrough of how the solution works with an example.
    """
    print("=" * 60)
    print("Solution Walkthrough")
    print("=" * 60)

    # Example input
    example_input = [concrete_example]
    print(f"\nInput: {example_input}")

    # Step-by-step execution
    print("\nStep-by-step execution:")
    print(f"Step 1: [What happens in step 1]")
    [demonstrate_step_1]

    print(f"Step 2: [What happens in step 2]")
    [demonstrate_step_2]

    print(f"Step 3: [What happens in step 3]")
    [demonstrate_step_3]

    # Final result
    result = solution_approach_1(example_input)
    print(f"\nFinal Result: {result}")
    print("=" * 60)


# ==============================================================================
# Explanation
# ==============================================================================

"""
DETAILED EXPLANATION:

[Paragraph explaining the key insight or intuition behind the solution]

Approach 1: [Approach Name]
----------------------------
[Detailed explanation of how approach 1 works, why it works, and any trade-offs]

Key Points:
- [Key point 1]
- [Key point 2]
- [Key point 3]

Edge Cases Handled:
- [Edge case 1 and how it's handled]
- [Edge case 2 and how it's handled]

Approach 2: [Alternative Approach Name]
---------------------------------------
[Explanation of the alternative approach, when it might be better, and its trade-offs]

Key Points:
- [Key point 1]
- [Key point 2]

Which Approach to Choose?
--------------------------
- Use Approach 1 when: [scenario]
- Use Approach 2 when: [scenario]

Learning Points:
- [Important concept learned from this problem]
- [Another learning point]
- [Final takeaway]
"""


# ==============================================================================
# Main Execution
# ==============================================================================

if __name__ == "__main__":
    # Run tests
    print("Running tests...")
    test_solutions()

    print("\n" + "=" * 60)

    # Run walkthrough
    walkthrough_example()

    print("\n📚 For performance analysis, see problem-[number]-performance.md")
