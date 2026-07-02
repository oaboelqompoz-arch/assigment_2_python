user_input = input("Enter numbers between 1 and 12 separated by spaces: ")
numbers = [int(x) for x in user_input.split()]

numbers = [10 if n > 10 else n for n in numbers]

print("Updated list:", numbers)
