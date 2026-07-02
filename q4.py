import random

numbers = [random.randint(1, 100) for _ in range(20)]
print("List:", numbers)

average = sum(numbers) / len(numbers)
print("Average:", average)

largest = max(numbers)
smallest = min(numbers)
print("Largest:", largest)
print("Smallest:", smallest)

sorted_numbers = sorted(numbers)
second_smallest = sorted_numbers[1]
second_largest = sorted_numbers[-2]
print("Second smallest:", second_smallest)
print("Second largest:", second_largest)

even_count = sum(1 for n in numbers if n % 2 == 0)
print("Number of even numbers:", even_count)
