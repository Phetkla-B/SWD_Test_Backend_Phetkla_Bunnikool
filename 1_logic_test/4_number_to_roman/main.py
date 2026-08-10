"""
เขียบนโปรแกรมแปลงตัวเลยเป็นตัวเลข roman

[Input]
number: list of numbers

[Output]
roman_text: roman number

[Example 1]
input = 101
output = CI

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_roman(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"

        if number == 0:
            return "Roman numerals do not have the number 0."

        values = [
            1000,
            900,
            500,
            400,
            100,
            90,
            50,
            40,
            10,
            9,
            5,
            4,
            1
        ]

        symbols = [
            "M",
            "CM",
            "D",
            "CD",
            "C",
            "XC",
            "L",
            "XL",
            "X",
            "IX",
            "V",
            "IV",
            "I"
        ]

        result = ""

        for i in range(len(values)):
            while number >= values[i]:
                result += symbols[i]
                number -= values[i]

        return result

'''
number_input = int(input("Enter a number: "))
result = Solution().number_to_roman(number_input)
print(f"roman number: {result}")
'''