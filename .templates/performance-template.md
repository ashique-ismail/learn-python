# Problem [Number]: [Problem Title] - Performance Analysis

This document analyzes the time and space complexity of different solution approaches and discusses optimization opportunities.

## 📊 Solution Approaches

### Approach 1: [Approach Name]

**Algorithm Description:**
[Brief description of the algorithm or approach used]

**Time Complexity:**
- **Best Case:** O([complexity]) - [when this occurs]
- **Average Case:** O([complexity]) - [typical scenario]
- **Worst Case:** O([complexity]) - [when this occurs]

**Space Complexity:** O([complexity])

**Detailed Analysis:**
```
[Step-by-step breakdown showing why the complexity is what it is]

Example: For input size n = [value]
- Step 1 takes: [operations] = [complexity]
- Step 2 takes: [operations] = [complexity]
- Total: [sum of complexities] = [overall complexity]
```

**Memory Usage:**
- [Description of memory usage]
- [What data structures contribute to space complexity]
- [Any auxiliary space used]

---

### Approach 2: [Alternative Approach Name]

**Algorithm Description:**
[Brief description of the alternative algorithm]

**Time Complexity:**
- **Best Case:** O([complexity]) - [when this occurs]
- **Average Case:** O([complexity]) - [typical scenario]
- **Worst Case:** O([complexity]) - [when this occurs]

**Space Complexity:** O([complexity])

**Detailed Analysis:**
[Similar breakdown as Approach 1]

**Memory Usage:**
[Description of memory usage for this approach]

---

## 📈 Performance Comparison

| Aspect | Approach 1 | Approach 2 |
|--------|-----------|-----------|
| Time (Best) | O([complexity]) | O([complexity]) |
| Time (Average) | O([complexity]) | O([complexity]) |
| Time (Worst) | O([complexity]) | O([complexity]) |
| Space | O([complexity]) | O([complexity]) |
| Code Simplicity | [Rating] | [Rating] |
| Readability | [Rating] | [Rating] |

**Winner:** [Which approach and why, considering different scenarios]

## ⚡ Optimization Opportunities

### Current Bottlenecks
1. **[Bottleneck 1]**: [Description]
   - Impact: [How much this affects performance]
   - Possible Fix: [How to optimize]

2. **[Bottleneck 2]**: [Description]
   - Impact: [How much this affects performance]
   - Possible Fix: [How to optimize]

### Possible Optimizations

#### Optimization 1: [Name]
**What:** [Description of optimization]

**How:**
```python
# Before (slower)
[old_code_pattern]

# After (faster)
[optimized_code_pattern]
```

**Impact:**
- Time improvement: [percentage or factor]
- Space impact: [any change in memory usage]
- Trade-offs: [any downsides]

#### Optimization 2: [Name]
**What:** [Description of optimization]

**How:**
[Code example or explanation]

**Impact:**
[Similar breakdown as above]

### Further Optimizations

For specific scenarios, consider:
- **[Scenario 1]**: [Specialized optimization]
- **[Scenario 2]**: [Alternative approach]
- **[Scenario 3]**: [Different data structure]

## 🔍 Real-World Performance

### Benchmarking Results

```python
import time

# Input sizes to test
sizes = [100, 1000, 10000, 100000]

for size in sizes:
    input_data = [generate test data of size]

    # Test Approach 1
    start = time.time()
    result1 = solution_approach_1(input_data)
    time1 = time.time() - start

    # Test Approach 2
    start = time.time()
    result2 = solution_approach_2(input_data)
    time2 = time.time() - start

    print(f"Size {size}:")
    print(f"  Approach 1: {time1:.4f}s")
    print(f"  Approach 2: {time2:.4f}s")
```

**Expected Results:**
| Input Size | Approach 1 | Approach 2 | Winner |
|-----------|-----------|-----------|--------|
| 100 | [~time] | [~time] | [which] |
| 1,000 | [~time] | [~time] | [which] |
| 10,000 | [~time] | [~time] | [which] |
| 100,000 | [~time] | [~time] | [which] |

### Scaling Analysis

**How solutions scale with input size:**

```
Approach 1: [Description of how performance degrades with larger inputs]
Approach 2: [Description of how performance degrades with larger inputs]
```

**Practical Limits:**
- Approach 1 becomes slow when: [condition or size]
- Approach 2 becomes slow when: [condition or size]

## 💾 Memory Profile

### Memory Usage by Input Size

| Input Size | Approach 1 Memory | Approach 2 Memory |
|-----------|------------------|------------------|
| 100 | [~memory] | [~memory] |
| 1,000 | [~memory] | [~memory] |
| 10,000 | [~memory] | [~memory] |
| 100,000 | [~memory] | [~memory] |

### Memory Optimization Tips

1. **[Tip 1]**: [Explanation]
   ```python
   # Example of memory-efficient approach
   [code_example]
   ```

2. **[Tip 2]**: [Explanation]
   ```python
   # Example
   [code_example]
   ```

## 🎯 When to Use Each Approach

### Use Approach 1 When:
- [Scenario 1]
- [Scenario 2]
- [Scenario 3]

**Reasoning:** [Why this approach is better in these scenarios]

### Use Approach 2 When:
- [Scenario 1]
- [Scenario 2]
- [Scenario 3]

**Reasoning:** [Why this approach is better in these scenarios]

## 📚 Key Takeaways

1. **[Takeaway 1]**: [Lesson about performance, optimization, or trade-offs]

2. **[Takeaway 2]**: [Another important lesson]

3. **[Takeaway 3]**: [Final key point]

## 🔬 Advanced Topics

### Related Algorithms
- [Algorithm 1]: [How it relates and when it might be better]
- [Algorithm 2]: [How it relates and when it might be better]

### Industry Applications
[Where and how these types of optimizations matter in real software]

### Further Reading
- [Resource 1]: [Link or reference]
- [Resource 2]: [Link or reference]

---

## 💡 Remember

**"Premature optimization is the root of all evil"** — Donald Knuth

- Always measure before optimizing
- Optimize the right thing (the bottleneck)
- Consider readability vs. performance trade-offs
- Sometimes "good enough" is perfect

**Profile → Identify Bottleneck → Optimize → Measure Again**
