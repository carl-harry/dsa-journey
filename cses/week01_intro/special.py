"""
Problem: Year 2025
Source: CSES
Topic: Math / Number manipulation

Key Idea:
Split year into halves by extracting first 2 digits (first half) and last 
2 digits (second half). Then, test condition.

Time: O(1)
"""

def check_year(year):
    first_half = year // 100
    second_half = year % 100
    return (first_half + second_half) ** 2 == year

if __name__ == "__main__":
    assert check_year(1995) == False
    assert check_year(2024) == False
    assert check_year(2025) == True
    assert check_year(2026) == False
    assert check_year(3025) ==True
    assert check_year(5555) == False

    print("All tests passed.")