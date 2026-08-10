"""
เขียบนโปรแกรมหา index ของตัวเลขที่มีค่ามากที่สุดใน list

[Input]
numbers: list of numbers

[Output]
index: index of maximum number in list

[Example 1]
input = [1,2,1,3,5,6,4]
output = 5

[Example 2]
input = []
output = list can not blank
"""

class Solution:

    def find_max_index(self, numbers: list) -> int | str:
        if not numbers:
            return "list can not blank"

        max_number = numbers[0]
        max_index = 0

        for index, number in enumerate(numbers):
            if number > max_number:
                max_number = number
                max_index = index

        return max_index

'''
numbers_input = input("Enter a number separated by comma: ")

if numbers_input.strip():
    numbers = [int(numbers.strip()) for numbers in numbers_input.split(',')]
else:
    numbers = []

result = Solution().find_max_index(numbers)
print(f"index of maximum number in list: {result}")
'''