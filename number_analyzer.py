even_count = 0
odd_count = 0
total = 0
even_total = 0
odd_total = 0

for i in range(5):
    number = int(input("Enter a number: "))
    total = total + number

    if number % 2 == 0:
        print(number, "is Even")
        even_count = even_count + 1
        even_total = even_total + number
    else:
        print(number, "is Odd")
        odd_count = odd_count + 1
        odd_total = odd_total + number

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)
print("Total:", total)
print("Even total:", even_total)
print("Odd total:", odd_total)
