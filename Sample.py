# Sum of a Digits
num = int(input("Enter a number: "))
sum = 0
while num > 0:
    sum += num % 10
    num //= 10
print("The sum of the digits is:", sum)