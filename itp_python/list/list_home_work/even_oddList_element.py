list =[2,4,56,7,4,3,5]
even_numbers = []
odd_numbers = []

for num in list:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
