"""
Problem: Student number
Source: CSES
Topic: Math / Checksum / String processing

Key Idea:
Validate format, then compute checksum using weighted sum
and compare with check digit.

Time: O(1)
"""

def check_number(number):
    if len(number) != 9:
        return False
    if not number.isdigit():
        return False
    if number[0] != '0':
        return False
    
    
    multipliers = [3,7,1,3,7,1,3,7]
    total = 0
    for index in range(8):
        total += multipliers[index] * int(number[index])
    return (10 - (total % 10)) % 10 == int(number[-1])

if __name__ == "__main__":
    assert check_number("012749138") == False
    assert check_number("012749139") == True
    assert check_number("013333337") == True
    assert check_number("012345678") == False
    assert check_number("012344550") == True
    assert check_number("1337") == False
    assert check_number("0127491390") == False

    print("All tests passed.")