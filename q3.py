user_input = input("Enter integers separated by spaces: ")
numbers = [int(x) for x in user_input.split()]


print("Total number of items:", len(numbers))


print("Last item:", numbers[-1])


print("Reversed list:", numbers[::-1])

print("Yes" if 5 in numbers else "No")


print("Number of fives:", numbers.count(5))


remaining = numbers[1:-1]
remaining.sort()
print("Remaining items sorted:", remaining)


less_than_5 = sum(1 for n in numbers if n < 5)
print("Count of integers less than 5:", less_than_5)
