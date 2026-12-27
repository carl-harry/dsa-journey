"""
Problem: Boxes
Source: CSES
Topic: Math / Integer arithmetic

Key Idea:
Use ceiling division to determine the minimum number
of boxes required to hold all products.

Time Complexity: O(1)
Space Complexity: O(1)
"""

def min_count(product_count, box_size):
    return (product_count + box_size - 1) // box_size


if __name__ == "__main__":
    assert min_count(10, 3) == 4
    assert min_count(10, 4) == 3
    assert min_count(100, 1) == 100
    assert min_count(100, 100) == 1
    assert min_count(100, 99) == 2
    assert min_count(5, 5) == 1
    assert min_count(5, 6) == 1

    print("All tests passed.")