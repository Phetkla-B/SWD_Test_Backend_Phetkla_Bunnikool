"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"

        if number == 0:
            return "ศูนย์"

        if number > 10_000_000:
            return "number out of range"

        digit_text = [
            "ศูนย์",
            "หนึ่ง",
            "สอง",
            "สาม",
            "สี่",
            "ห้า",
            "หก",
            "เจ็ด",
            "แปด",
            "เก้า",
        ]

        result = ""

        million = number // 1_000_000
        if million > 0:
            if million == 10:
                result += "สิบล้าน"
            else:
                result += digit_text[million] + "ล้าน"
            number %= 1_000_000

        hundred_thousand = number // 100_000
        if hundred_thousand > 0:
            result += digit_text[hundred_thousand] + "แสน"
            number %= 100_000

        ten_thousand = number // 10_000
        if ten_thousand > 0:
            result += digit_text[ten_thousand] + "หมื่น"
            number %= 10_000

        thousand = number // 1_000
        if thousand > 0:
            result += digit_text[thousand] + "พัน"
            number %= 1_000

        hundred = number // 100
        if hundred > 0:
            result += digit_text[hundred] + "ร้อย"
            number %= 100

        ten = number // 10
        if ten > 0:
            if ten == 1:
                result += "สิบ"
            elif ten == 2:
                result += "ยี่สิบ"
            else:
                result += digit_text[ten] + "สิบ"
            number %= 10

        one = number
        if one > 0:
            if one == 1 and result != "":
                result += "เอ็ด"
            else:
                result += digit_text[one]

        return result


'''
numbers_input = input("Enter positive number rang from 0 to 10_000_000: ")
result = Solution().number_to_thai(int(numbers_input))
print(f"string of thai number call: {result}")
'''