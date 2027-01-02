# a = 126
# b = 130
# print(a < b)


# a = int(input("Enter a number: "))
# b = int(input("Enter another number: "))

# if(a == b):
#   print("Numbers need to be different. Both numbers are equal")
# else:
#     if(a > b):
#       print(a)
#     else:
#       print(b)


# gen = input("please tell your gender as M or F: ")

# if gen == "M" or gen == "m":
#   print("Good morning Sir")
# elif gen == "F" or gen == "f":
#   print("Good morning Mam")
# else:
#   print("Invalid input. Please enter M or F.")


# num = int(input("Enter a number: "))

# if (num % 2 == 0):
#     print(f"The {num} number is even.")
# else:
#     print(f"The {num} number is odd.")

# n = int(input("Enter a number: "))

# fact = 1
# for i in range (1 , n+1) :
#   fact = fact * i
# print(f"The factorial of {n} is {fact}.")


# n = int(input("Enter a number: "))
# evenSum = 0
# oddSum = 0

# for i in range (1, n+1):
#   if(i % 2) == 0:
#     evenSum += i
#     print(f"{i} is even.")
#   else:
#     oddSum += i
#     print(f"{i} is odd.")

# print(f"The sum of even numbers from 1 to {n} is {evenSum}.")
# print(f"The sum of odd numbers from 1 to {n} is {oddSum}.")


# n = int(input("for what number you want factor: "))
# factors = []

# for i in range (1, n+1):
#   if( n % i == 0):
#     factors.append(i)
#     print(f"{i} is a factor of {n}.")
# print(f"The factor of {n} is {len(factors)} factors are: {factors}")

# n = int(input("Enter your perfect number: "))
# sum = 0
# for i in range(1, n):
#   if(n % i == 0):
#     sum += i
#     print(f"{i} is a factor of {n}.")
# print(f"The sum of factors of {n} is {sum}.")
# if (sum == n):
#   print(f"{n} is a perfect number.")
# else:
#   print(f"{n} is not a perfect number.")

# n = int(input("check if number is prime or not: "))

# count = 0

# for i in range (1, n + 1) :
#   if n % i == 0:
#     count += 1

# if count > 2:
#       print(f"{n} is not a prime number.")
# else:
#       print(f"{n} is a prime number.")

# a = "sheriyans"
# b = ""

# # print(a[::-1])

# for i in range(len(a)-1,-1,-1):
#   b = b + a[i]
#   print(a[i], )

# print(b)


# a = input("Enter a string to check if it is a palindrome or not: ")
# b = ""


# for i in range(len(a)-1,-1,-1):
#   b = b + a[i]


# if(b.lower() == a.lower()):
#   print(f"{a} is a palindrome.")
# else:
#   print(f"{a} is not a palindrome.")


# a = 'skjdfh2jner@lasdfjhg343'

# char = 0
# digit = 0
# special = 0

# for i in a:

#   if i.isalpha():
#     char += 1
#   if i.isdigit():
#     digit += 1
#   if(not i.isalpha() and not i.isdigit()):
#     special += 1

# print(f"Characters: {char}")
# print(f"Digits: {digit}")
# print(f"Special characters: {special}")

# import random
# num = random.randint(1, 10)
# print(num)

# guess = int(input("Guess a number between 1 and 10: "))

# if guess == num:
#     print("Congratulations! You guessed the correct number.")
# else:
#     print(f"Sorry, the correct number was {num}. Better luck next time!")

# name = input("Enter your name: ")

# def hello(name):
#     print(f"Hello, {name}!")

# hello(name)


# def sum (a, b):
#     print (f"The sum of the numbers is {a} , {b} : {a + b} " )

# sum(10, 20)

# nums = [12, 34, 56, 78, 90]

# for i in range(len(nums)):
#     print(nums[i])


# for i in nums:
#     print(i)

# nums = [12, 34, 56, 78, 90]

# nums.append(100)
# nums.insert(2, 200)
# print(nums)


# positive and negative numbers in a list
# nums = [12, -34, 56, 0, -78, 90, 592, -385, -100]

# positive_nums = []
# positive_sum = 0

# negative_nums = []
# negative_sum = 0


# for i in nums:
#     if i >= 0:
#         positive_nums.append(i)
#         positive_sum += i
#     else:
#         negative_nums.append(i)
#         negative_sum += i


# total_sum = positive_sum + negative_sum
# total_count = len(nums)

# print(f"Positive numbers: {positive_nums} and sum of positive numbers: {positive_sum}")
# print(f"Negative numbers: {negative_nums} and sum of negative numbers: {negative_sum}")
# print(f"Total sum: {total_sum} and the mean is: {int(total_sum / total_count)}")

nums = [12, -34, 56, 0, -78, 90, 592, -385, -100]

highest = 0
placement = 0

for i in range(len(nums)):
    if (nums[i] > highest):
        highest = nums[i]
        placement = i

print(f"The highest number in the list is: {highest}, and its index is: {placement}")
