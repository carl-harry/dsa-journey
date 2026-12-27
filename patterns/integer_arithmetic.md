# Integer Arithmetic

## When to Use

- **Extracting digits:** Access, remove, reverse, or manipulate individual digits or groups of digits.
- **Dividing items into groups:** Determine the number of complete groups and leftover items.
- **Calculating minimum containers:** Accommodate all items, including partially filled containers, using ceiling division.
- **Validating checksums:** Use weighted sums and modulo to calculate and verify check digits.
- **Working with remainders and divisibility:** Check divisibility, handle repeating cycles, and perform modular arithmetic.

## Key Techniques

| Technique | Python expression |
|---|---|
| Floor division | `a // b` |
| Remainder | `a % b` |
| Quotient and remainder | `divmod(a, b)` |
| Ceiling division | `(a + b - 1) // b` |
| Extract last digit | `n % 10` |
| Remove last digit | `n // 10` |
| Extract last k digits | `n % 10**k` |
| Remove last k digits | `n // 10**k` |
| Extract digit at position k (from right, starting at 0) | `(n // 10**k) % 10` |
| Check if even | `n % 2 == 0` |
| Check divisibility | `a % b == 0` |
| Calculate check digit (modulo 10) | `(-total) % 10` |
| Circular indexing | `index % length` |

## Related Problems

- [CSES — Boxes](../cses/week01_intro/boxes.py)
- [CSES — Student Number](../cses/week01_intro/student.py)
- [CSES — Year 2025](../cses/week01_intro/special.py)

## Reusable Implementations

- [Math Utilities](../templates/math_utils.py)

## Complexity

- Individual arithmetic operations: Θ(1).
- Iterating through all digits: Θ(log n), or Θ(d), where d is the number of digits.
- Auxiliary space when processing digits individually: Θ(1).

Assumes constant-time integer arithmetic.

## Lessons

- Integer arithmetic avoids unnecessary floating-point operations.
- Floor division counts complete groups; ceiling division accommodates all items.
- Division and modulo can manipulate digits without string conversion.
- Modulo is useful for divisibility, checksums, and cyclic behavior.
- Digit extraction assumes nonnegative integers.
- Group sizes and divisors must be positive for the grouping formulas above.