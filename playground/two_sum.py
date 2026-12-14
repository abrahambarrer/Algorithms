
nums = [1, 5, 0, 11, 10, 3]

target = int(input())

complements = {}

num1, num2 = None, None

for i in range(len(nums)):
    current_number = nums[i]
    complement = target - current_number

    if current_number in complements:
        num1 = i
        num2 = complements[complement]
        break

    complements[complement] = i

print(num1, num2)