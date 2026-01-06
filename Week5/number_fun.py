# Brandon Arroyo
# 10/02/2025


nums = []
while True:
  num = int(input("Enter a number please: "))
  if num != 0:
    nums.append(num)
  else:
    break

print(f"Your list of numbers: {nums}")


# Compute the sum of the numbers in the list
sum = 0
for num in nums:
  sum += num

print(f"Sum: {sum}")


# Compute the average of the numbers in the list
count = len(nums)
average = sum / count
print(f"Average: {average}")


# Find the maximum number in the list
largest = nums[0]
for num in nums:
  if num > largest:
    largest = num

print(f"Largest number: {largest}")


# Enhancement: Find the smallest number
smallest = 10000000
for num in nums:
  if smallest > num > 0:
    smallest = num

print(f"Smallest Number: {smallest}")


